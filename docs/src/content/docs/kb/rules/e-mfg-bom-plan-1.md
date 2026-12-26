---
title: "E-MFG-BOM-PLAN: rules 001 to 120"
description: "Rule catalogue for Bills of material, production planning and scheduling, part 1 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 6 for [Bills of material, production planning and scheduling](/kb/manufacturing/e-mfg-bom-plan/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-mfg-bom-plan-001"></a>

### E-MFG-BOM-PLAN-001 · BOM document properties

`naming` · trigger `validate` · applies to BOM · confidence high

A BOM is a submittable document whose changes are tracked. It is searched by item and item name, appears in global search and lists newest created first. Records of this type may be imported (`allow_import`), and the `image` field serves as the record picture. The type definition declares no naming expression, so record names are assigned by server code.

**Evidence** [bom.json L783–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L783-L783) `<module>`; [bom.json L847–847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L847-L847) `<module>`; [bom.json L848–848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L848-L848) `<module>`; [bom.json L849–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L849-L849) `<module>`; [bom.json L850–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L850-L850) `<module>`; [bom.json L852–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L852-L852) `<module>`; [bom.py L109–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L109-L180) `<module>`; [bom.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L3-L3) `<module>`; [bom.json L782–782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L782-L782) `<module>`

---

<a id="e-mfg-bom-plan-002"></a>

### E-MFG-BOM-PLAN-002 · BOM permissions by role

`permission` · trigger `validate` · applies to BOM · confidence high

Manufacturing Manager and Manufacturing User may create, read, write, delete, submit, cancel, share, print, email and report. Purchase Manager, Purchase User, Stock Manager and Stock User may only read. Maintenance User, Sales Manager and Sales User have only the select permission. No role in this table is given the amend or export right.

**Evidence** [bom.json L790–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L790-L845) `<module>`; [bom.py L109–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L109-L180) `<module>`

---

<a id="e-mfg-bom-plan-003"></a>

### E-MFG-BOM-PLAN-003 · BOM header: finished item and quantity

`data-model` · trigger `validate` · applies to BOM · confidence high

A BOM must name the finished item (`item`) and a non negative quantity it makes (`quantity`, default 1, shown once an item is chosen). Item name, image and unit (`uom`, the item's stock unit) are copied from the item and are read only; the image is hidden.

**Evidence** [bom.json L109–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L109-L163) `<module>`; [bom.py L109–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L109-L180) `<module>`

---

<a id="e-mfg-bom-plan-004"></a>

### E-MFG-BOM-PLAN-004 · BOM flags editable after submission

`data-model` · trigger `validate` · applies to BOM · confidence high

A BOM is active (`is_active`) and default (`is_default`) unless unticked. Both flags may be changed after submission and are not carried to a copy.

**Evidence** [bom.json L168–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L168-L191) `<module>`; [bom.py L109–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L109-L180) `<module>`

---

<a id="e-mfg-bom-plan-005"></a>

### E-MFG-BOM-PLAN-005 · BOM option flags

`data-model` · trigger `validate` · applies to BOM · confidence high

Operations costing (`with_operations`), inspection requirement and alternative items are off by default. Using the sub assembly BOM cost as item rate is on by default and may be changed after submission. The quality inspection template is shown only when inspection is required. The section holding the inspection fields is hidden on phantom BOMs.

**Evidence** [bom.json L192–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L192-L225) `<module>`; [bom.py L109–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L109-L180) `<module>`; [bom.json L582–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L582-L587) `<module>`

---

<a id="e-mfg-bom-plan-006"></a>

### E-MFG-BOM-PLAN-006 · BOM company, currency and costing basis

`data-model` · trigger `validate` · applies to BOM · confidence high

Company, currency and conversion rate (default 1, 9 decimals) are mandatory. The raw material costing basis is Valuation Rate (default), Last Purchase Rate or Price List and can be changed after submission. The price list, its conversion rate and its read only currency are shown only for the Price List basis. The whole costing basis and currency section, including these fields, is hidden on phantom BOMs.

**Evidence** [bom.json L233–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L233-L240) `<module>`; [bom.json L249–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L249-L279) `<module>`; [bom.json L517–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L517-L533) `<module>`; [bom.py L109–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L109-L180) `<module>`; [bom.json L226–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L226-L232) `<module>`

---

<a id="e-mfg-bom-plan-007"></a>

### E-MFG-BOM-PLAN-007 · BOM operations and transfer basis

`data-model` · trigger `validate` · applies to BOM · confidence high

Routing and the operations table are shown only when operations are enabled. The material transfer basis (blank, Work Order by default, or Job Card) is shown when operations are enabled and semi finished goods are not tracked. Tracking semi finished goods (off by default) is offered only with operations and then shows a stage summary. The section holding the operations switch, semi finished goods tracking, transfer basis and routing is hidden on phantom BOMs.

**Evidence** [bom.json L241–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L241-L248) `<module>`; [bom.json L280–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L280-L316) `<module>`; [bom.json L643–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L643-L650) `<module>`; [bom.py L109–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L109-L180) `<module>`; [bom.json L552–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L552-L559) `<module>`

---

<a id="e-mfg-bom-plan-008"></a>

### E-MFG-BOM-PLAN-008 · BOM component and secondary item tables

`data-model` · trigger `validate` · applies to BOM · confidence high

At least one component row (`items`) is mandatory. A secondary items table records further outputs. The exploded items table is read only, not copied, and its tab appears only after the document is saved.

**Evidence** [bom.json L322–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L322-L331) `<module>`; [bom.json L424–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L424-L440) `<module>`; [bom.json L691–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L691-L696) `<module>`; [bom.py L109–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L109-L180) `<module>`

---

<a id="e-mfg-bom-plan-009"></a>

### E-MFG-BOM-PLAN-009 · BOM read only cost totals

`data-model` · trigger `validate` · applies to BOM · confidence high

Operating, raw material, secondary item and total costs are read only, each in BOM currency and company currency. The cost allocation amount is read only and the allocation percentage (`cost_allocation_per`) is non negative with default 100. Operating and secondary item costs are hidden on phantom BOMs.

**Evidence** [bom.json L338–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L338-L393) `<module>`; [bom.json L697–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L697-L729) `<module>`; [bom.py L109–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L109-L180) `<module>`

---

<a id="e-mfg-bom-plan-010"></a>

### E-MFG-BOM-PLAN-010 · BOM process loss fields

`data-model` · trigger `validate` · applies to BOM · confidence high

Process loss on a BOM is entered as a non negative percentage (`process_loss_percentage`); the loss quantity (`process_loss_qty`) is non negative and read only. Neither field carries a display condition of its own, and the section they sit in is not hidden on phantom BOMs.

**Evidence** [bom.json L552–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L552-L572) `<module>`; [bom.py L109–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L109-L180) `<module>`; [bom.json L743–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L743-L748) `<module>`

---

<a id="e-mfg-bom-plan-011"></a>

### E-MFG-BOM-PLAN-011 · BOM operating cost from quantity

`data-model` · trigger `validate` · applies to BOM · confidence high

When a BOM has no operations and is not phantom, the user may choose finished goods based operating cost (off by default) and then enter an operating cost per BOM quantity.

**Evidence** [bom.json L597–614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L597-L614) `<module>`; [bom.py L109–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L109-L180) `<module>`

---

<a id="e-mfg-bom-plan-012"></a>

### E-MFG-BOM-PLAN-012 · BOM project, amendment and description

`data-model` · trigger `validate` · applies to BOM · confidence high

A BOM may carry a project (hidden on phantom BOMs), records the BOM it amends (read only, not copied) and shows the item description read only.

**Evidence** [bom.json L394–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L394-L419) `<module>`; [bom.py L109–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L109-L180) `<module>`

---

<a id="e-mfg-bom-plan-013"></a>

### E-MFG-BOM-PLAN-013 · BOM defaults and origin fields

`data-model` · trigger `validate` · applies to BOM · confidence high

A BOM may set default source and target warehouses and be marked phantom (off by default). The originating BOM Creator and its row are stored read only and not copied. The template flag (`has_variants`) is hidden and read only from the item. The backflush basis is blank, BOM or Material Transferred for Manufacture.

**Evidence** [bom.json L534–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L534-L545) `<module>`; [bom.json L620–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L620-L638) `<module>`; [bom.json L651–668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L651-L668) `<module>`; [bom.json L771–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L771-L778) `<module>`; [bom.py L109–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L109-L180) `<module>`

---

<a id="e-mfg-bom-plan-014"></a>

### E-MFG-BOM-PLAN-014 · BOM website fields

`data-model` · trigger `validate` · applies to BOM · confidence high

Website display fields (show in website, route, image, thumbnail, long description, show items, show operations) can change after submission; their tab is hidden. Route and thumbnail are read only, the other details appear only when the BOM is shown on the website, and showing operations also needs operations enabled.

**Evidence** [bom.json L441–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L441-L508) `<module>`; [bom.py L109–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L109-L180) `<module>`

---

<a id="e-mfg-bom-plan-015"></a>

### E-MFG-BOM-PLAN-015 · BOM component row properties

`data-model` · trigger `validate` · applies to BOM Item · confidence high

Component rows are a child table with inline editing and bulk edit.

**Evidence** [bom_item.json L341–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_item/bom_item.json#L341-L341) `<module>`; [bom_item.json L7–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_item/bom_item.json#L7-L7) `<module>`; [bom_item.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_item/bom_item.json#L3-L3) `<module>`; [bom_item.py L8–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_item/bom_item.py#L8-L47) `<module>`

---

<a id="e-mfg-bom-plan-016"></a>

### E-MFG-BOM-PLAN-016 · Component row identity and sub BOM

`data-model` · trigger `validate` · applies to BOM Item · confidence high

A component row requires an item and may record an operation (offered when the parent BOM has operations) and a source warehouse. The row image is copied from the item and hidden; the description is an ordinary field with no fetch rule in the type definition. The sub BOM (`bom_no`) is shown unless the row is set not to explode (`do_not_explode`) and is mandatory for phantom items (`is_phantom_item`).

**Evidence** [bom_item.json L50–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_item/bom_item.json#L50-L132) `<module>`; [bom_item.py L8–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_item/bom_item.py#L8-L47) `<module>`

---

<a id="e-mfg-bom-plan-017"></a>

### E-MFG-BOM-PLAN-017 · Component row quantities and units

`data-model` · trigger `validate` · applies to BOM Item · confidence high

Quantity and unit are mandatory. Stock quantity, stock unit and the hidden consumed per unit figure are read only, and the conversion factor keeps 9 decimals.

**Evidence** [bom_item.json L138–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_item/bom_item.json#L138-L185) `<module>`; [bom_item.json L236–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_item/bom_item.json#L236-L245) `<module>`; [bom_item.py L8–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_item/bom_item.py#L8-L47) `<module>`

---

<a id="e-mfg-bom-plan-018"></a>

### E-MFG-BOM-PLAN-018 · Component row rate and amount

`data-model` · trigger `validate` · applies to BOM Item · confidence high

The rate is mandatory, in BOM currency, and read only for stock items. Amount and the company currency rate and amount are read only.

**Evidence** [bom_item.json L191–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_item/bom_item.json#L191-L231) `<module>`; [bom_item.py L8–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_item/bom_item.py#L8-L47) `<module>`

---

<a id="e-mfg-bom-plan-019"></a>

### E-MFG-BOM-PLAN-019 · Component row flags

`data-model` · trigger `validate` · applies to BOM Item · confidence high

A row records alternative allowed, include in manufacturing (from the item), a hidden original item, template and stock item flags from the item, supplier sourced (hidden for phantom items), do not explode (locked for phantom items), the operation row when the parent tracks semi finished goods, and read only sub assembly and phantom flags.

**Evidence** [bom_item.json L250–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_item/bom_item.json#L250-L337) `<module>`; [bom_item.py L8–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_item/bom_item.py#L8-L47) `<module>`

---

<a id="e-mfg-bom-plan-020"></a>

### E-MFG-BOM-PLAN-020 · Operation row work and time

`data-model` · trigger `validate` · applies to BOM Operation · confidence high

An operation row requires an operation and a non negative time in minutes, fetched from the operation's total time when empty. Batch size defaults to 1 and is fetched from the operation when empty. Fixed time means the time does not depend on quantity. The sequence number is shown for routings or BOMs without a routing; equal numbers run in parallel. The row may also name a workstation (`workstation`) and a workstation type (`workstation_type`), neither mandatory.

**Evidence** [bom_operation.json L47–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_operation/bom_operation.json#L47-L74) `<module>`; [bom_operation.json L89–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_operation/bom_operation.json#L89-L109) `<module>`; [bom_operation.json L142–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_operation/bom_operation.json#L142-L158) `<module>`; [bom_operation.json L201–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_operation/bom_operation.json#L201-L208) `<module>`; [bom_operation.py L8–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_operation/bom_operation.py#L8-L47) `<module>`

---

<a id="e-mfg-bom-plan-021"></a>

### E-MFG-BOM-PLAN-021 · Operation row rates and costs

`data-model` · trigger `validate` · applies to BOM Operation · confidence high

The hour rate is non negative with 2 decimals. Operating cost and company currency rate and cost are read only, the latter shown on BOMs. A row may cost by BOM quantity (off by default); cost per unit is read only and shown when batch size is positive and that option is on.

**Evidence** [bom_operation.json L79–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_operation/bom_operation.json#L79-L88) `<module>`; [bom_operation.json L110–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_operation/bom_operation.json#L110-L136) `<module>`; [bom_operation.json L159–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_operation/bom_operation.json#L159-L176) `<module>`; [bom_operation.json L195–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_operation/bom_operation.json#L195-L200) `<module>`; [bom_operation.py L8–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_operation/bom_operation.py#L8-L47) `<module>`

---

<a id="e-mfg-bom-plan-022"></a>

### E-MFG-BOM-PLAN-022 · Operation row semi finished goods fields

`data-model` · trigger `validate` · applies to BOM Operation · confidence high

When the parent tracks semi finished goods, a row requires the item it produces (`finished_good`), may pick a BOM for its materials, and has a produced quantity (default 1) and a final product tick. Without a BOM a button adds raw materials by hand.

**Evidence** [bom_operation.json L209–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_operation/bom_operation.json#L209-L244) `<module>`; [bom_operation.json L282–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_operation/bom_operation.json#L282-L287) `<module>`; [bom_operation.py L8–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_operation/bom_operation.py#L8-L47) `<module>`

---

<a id="e-mfg-bom-plan-023"></a>

### E-MFG-BOM-PLAN-023 · Operation row warehouses and flags

`data-model` · trigger `validate` · applies to BOM Operation · confidence high

A row may be subcontracted or skip material transfer. The work in progress warehouse shows unless transfer is skipped without WIP backflush; the source warehouse shows only when transfer is skipped and not backflushed from WIP. The WIP backflush choice needs skipped transfer, and quality inspection shows when the parent requires inspection. An output warehouse (`fg_warehouse`) is always offered and is not mandatory.

**Evidence** [bom_operation.json L137–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_operation/bom_operation.json#L137-L141) `<module>`; [bom_operation.json L250–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_operation/bom_operation.json#L250-L307) `<module>`; [bom_operation.py L8–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_operation/bom_operation.py#L8-L47) `<module>`

---

<a id="e-mfg-bom-plan-024"></a>

### E-MFG-BOM-PLAN-024 · Secondary output item fields

`data-model` · trigger `validate` · applies to BOM Secondary Item · confidence high

A secondary output row requires a type (Co-Product, By-Product, Scrap or Additional Finished Good), an item, a unit and a non negative conversion factor (default 1, 9 decimals). Quantity is non negative and stock quantity read only; item name, stock unit and image come from the item.

**Evidence** [bom_secondary_item.json L34–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_secondary_item/bom_secondary_item.json#L34-L57) `<module>`; [bom_secondary_item.json L72–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_secondary_item/bom_secondary_item.json#L72-L100) `<module>`; [bom_secondary_item.json L113–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_secondary_item/bom_secondary_item.json#L113-L138) `<module>`; [bom_secondary_item.json L156–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_secondary_item/bom_secondary_item.json#L156-L167) `<module>`; [bom_secondary_item.py L8–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_secondary_item/bom_secondary_item.py#L8-L36) `<module>`

---

<a id="e-mfg-bom-plan-025"></a>

### E-MFG-BOM-PLAN-025 · Secondary output valuation fields

`data-model` · trigger `validate` · applies to BOM Secondary Item · confidence high

Valuation type is mandatory: Valuation Rate (default), % of Component Cost or Manual. The cost is mandatory, non negative and editable only for Manual. A non negative allocation percentage (default 0) shows only for the percentage type. Process loss percentage is mandatory and non negative; loss quantity is read only; the company currency cost is hidden and read only. The allocation percentage is also flagged mandatory.

**Evidence** [bom_secondary_item.json L58–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_secondary_item/bom_secondary_item.json#L58-L67) `<module>`; [bom_secondary_item.json L139–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_secondary_item/bom_secondary_item.json#L139-L155) `<module>`; [bom_secondary_item.json L168–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_secondary_item/bom_secondary_item.json#L168-L198) `<module>`; [bom_secondary_item.py L8–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_secondary_item/bom_secondary_item.py#L8-L36) `<module>`

---

<a id="e-mfg-bom-plan-026"></a>

### E-MFG-BOM-PLAN-026 · Exploded material row properties

`naming` · trigger `validate` · applies to BOM Explosion Item · confidence high

Exploded material rows are child records named by a random hash with changes tracked.

**Evidence** [bom_explosion_item.json L179–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_explosion_item/bom_explosion_item.json#L179-L179) `<module>`; [bom_explosion_item.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_explosion_item/bom_explosion_item.json#L3-L3) `<module>`; [bom_explosion_item.json L192–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_explosion_item/bom_explosion_item.json#L192-L192) `<module>`; [bom_explosion_item.py L8–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_explosion_item/bom_explosion_item.py#L8-L34) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-027"></a>

### E-MFG-BOM-PLAN-027 · Exploded material row fields

`data-model` · trigger `validate` · applies to BOM Explosion Item · confidence high

Each exploded row holds item, name, source warehouse, operation, description, stock quantity and unit, company currency rate and amount, quantity consumed per finished unit, and flags for include in manufacturing, supplier sourced and sub assembly; the values are read only and the image is hidden.

**Evidence** [bom_explosion_item.json L32–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_explosion_item/bom_explosion_item.json#L32-L94) `<module>`; [bom_explosion_item.json L105–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_explosion_item/bom_explosion_item.json#L105-L175) `<module>`; [bom_explosion_item.py L8–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_explosion_item/bom_explosion_item.py#L8-L34) `<module>`

---

<a id="e-mfg-bom-plan-028"></a>

### E-MFG-BOM-PLAN-028 · BOM Creator naming and properties

`naming` · trigger `validate` · applies to BOM Creator · confidence high

A BOM Creator is a submittable, change tracked document named by its naming series, titled by design name and searched by design name and item code. Its title field is the design name, the record may be imported, the list view is the default view, and the record links to the BOMs made from it (through `bom_creator`) and to its revisions (through `previous_revision`).

**Evidence** [bom_creator.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L4-L4) `<module>`; [bom_creator.json L392–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L392-L392) `<module>`; [bom_creator.json L445–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L445-L445) `<module>`; [bom_creator.json L447–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L447-L447) `<module>`; [bom_creator.json L444–444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L444-L444) `<module>`; [bom_creator.py L36–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L36-L85) `<module>`; [bom_creator.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L3-L3) `<module>`; [bom_creator.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L6-L6) `<module>`; [bom_creator.json L64–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L64-L69) `<module>`; [bom_creator.json L393–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L393-L404) `<module>`

---

<a id="e-mfg-bom-plan-029"></a>

### E-MFG-BOM-PLAN-029 · BOM Creator naming series

`data-model` · trigger `validate` · applies to BOM Creator · confidence high

The series is `BOM-CRE-.YYYY.-`, hidden and set once. Status is read only: Draft, Submitted, In Progress, Completed, Failed, Superseded or Cancelled. The revision number (default 1) and previous revision are read only and not copied, as is the amendment link.

**Evidence** [bom_creator.json L245–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L245-L256) `<module>`; [bom_creator.json L300–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L300-L316) `<module>`; [bom_creator.json L343–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L343-L353) `<module>`; [bom_creator.json L371–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L371-L379) `<module>`; [bom_creator.py L36–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L36-L85) `<module>`

---

<a id="e-mfg-bom-plan-030"></a>

### E-MFG-BOM-PLAN-030 · BOM Creator permissions by role

`permission` · trigger `validate` · applies to BOM Creator · confidence high

Only Manufacturing Manager and Manufacturing User have access, with create, read, write, delete, submit, cancel, share, print, email and report rights.

**Evidence** [bom_creator.json L411–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L411-L438) `<module>`; [bom_creator.py L36–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L36-L85) `<module>`

---

<a id="e-mfg-bom-plan-031"></a>

### E-MFG-BOM-PLAN-031 · BOM Creator source design and item

`data-model` · trigger `validate` · applies to BOM Creator · confidence high

The finished item and company are mandatory; the item may be changed after submission. A STEP or CSV design file may be attached, with the top assembly part number shown when a file exists and an item group for items created from parts. Item name and unit are hidden, read only copies from the item. A project (`project`) may be recorded and is not mandatory.

**Evidence** [bom_creator.json L64–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L64-L98) `<module>`; [bom_creator.json L257–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L257-L279) `<module>`; [bom_creator.json L317–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L317-L335) `<module>`; [bom_creator.py L36–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L36-L85) `<module>`; [bom_creator.json L274–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L274-L279) `<module>`

---

<a id="e-mfg-bom-plan-032"></a>

### E-MFG-BOM-PLAN-032 · BOM Creator production options

`data-model` · trigger `validate` · applies to BOM Creator · confidence high

Semi finished goods tracking (off) is hidden for phantom products, and the phantom flag hidden when tracking is on. The finished quantity (default 1, non negative, shown with tracking) is the quantity the finished BOM makes, while part quantities are per one finished good. A routing supplies the finished BOM's operations and is hidden for phantom or tracked designs. The finished quantity (`qty`) is also mandatory. Semi finished goods tracking and the finished quantity may be changed after submission.

**Evidence** [bom_creator.json L99–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L99-L120) `<module>`; [bom_creator.json L280–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L280-L295) `<module>`; [bom_creator.py L36–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L36-L85) `<module>`

---

<a id="e-mfg-bom-plan-033"></a>

### E-MFG-BOM-PLAN-033 · BOM Creator hidden working tables

`data-model` · trigger `validate` · applies to BOM Creator · confidence high

The design tree view works on three hidden tables, items, operations and materials, all editable after submission.

**Evidence** [bom_creator.json L125–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L125-L153) `<module>`; [bom_creator.py L36–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L36-L85) `<module>`

---

<a id="e-mfg-bom-plan-034"></a>

### E-MFG-BOM-PLAN-034 · BOM Creator costing settings

`data-model` · trigger `validate` · applies to BOM Creator · confidence high

The raw material costing basis (mandatory, default Valuation Rate, or Last Purchase Rate or Price List) may change after submission. Price list fields show only for Price List; warehouse based rating and the default warehouse show only for Valuation Rate. Currency is mandatory, conversion rate defaults to 1 with 9 decimals, and total raw material cost is read only. These fields sit on a costing tab that appears only after the record has been saved, and the total raw material cost is not carried to a copy.

**Evidence** [bom_creator.json L160–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L160-L238) `<module>`; [bom_creator.py L36–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L36-L85) `<module>`; [bom_creator.json L154–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L154-L159) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-035"></a>

### E-MFG-BOM-PLAN-035 · BOM Creator notes and error log

`data-model` · trigger `validate` · applies to BOM Creator · confidence high

A creator keeps free remarks and a read only error log, shown only when it has content.

**Evidence** [bom_creator.json L354–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L354-L370) `<module>`; [bom_creator.py L36–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L36-L85) `<module>`

---

<a id="e-mfg-bom-plan-036"></a>

### E-MFG-BOM-PLAN-036 · Design part row identity

`data-model` · trigger `validate` · applies to BOM Creator Item · confidence high

A design tree row keeps part number, part name, item with copied name, group and description, a read only node number and the parent node (0 means the finished good), its source (CAD File or Manual, default Manual) and a change marker (blank, Added or Quantity Changed).

**Evidence** [bom_creator_item.json L51–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator_item/bom_creator_item.json#L51-L64) `<module>`; [bom_creator_item.json L87–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator_item/bom_creator_item.json#L87-L99) `<module>`; [bom_creator_item.json L108–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator_item/bom_creator_item.json#L108-L126) `<module>`; [bom_creator_item.json L140–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator_item/bom_creator_item.json#L140-L176) `<module>`; [bom_creator_item.py L8–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator_item/bom_creator_item.py#L8-L51) `<module>`

---

<a id="e-mfg-bom-plan-037"></a>

### E-MFG-BOM-PLAN-037 · Design part row quantities and costs

`data-model` · trigger `validate` · applies to BOM Creator Item · confidence high

Quantity defaults to 1 and is non negative; the design quantity is read only. Unit and conversion factor (9 decimals) convert to read only stock quantity. Rate, amount and their hidden company currency versions are read only.

**Evidence** [bom_creator_item.json L65–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator_item/bom_creator_item.json#L65-L82) `<module>`; [bom_creator_item.json L205–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator_item/bom_creator_item.json#L205-L278) `<module>`; [bom_creator_item.py L8–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator_item/bom_creator_item.py#L8-L51) `<module>`

---

<a id="e-mfg-bom-plan-038"></a>

### E-MFG-BOM-PLAN-038 · Design part row structure flags

`data-model` · trigger `validate` · applies to BOM Creator Item · confidence high

A part may be an assembly, excluded from the BOM, phantom (assemblies only) or supplier sourced. Do not explode is on by default; the BOM picker shows only when it is off. A routing operation is offered for non phantom parts. A hidden created flag, instruction, a 3D model file and hidden placement data are also stored.

**Evidence** [bom_creator_item.json L100–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator_item/bom_creator_item.json#L100-L107) `<module>`; [bom_creator_item.json L127–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator_item/bom_creator_item.json#L127-L133) `<module>`; [bom_creator_item.json L177–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator_item/bom_creator_item.json#L177-L200) `<module>`; [bom_creator_item.json L284–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator_item/bom_creator_item.json#L284-L340) `<module>`; [bom_creator_item.py L8–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator_item/bom_creator_item.py#L8-L51) `<module>`

---

<a id="e-mfg-bom-plan-039"></a>

### E-MFG-BOM-PLAN-039 · Design operation row fields

`data-model` · trigger `validate` · applies to BOM Creator Operation · confidence high

A planned operation requires an operation and belongs to a design node (0 meaning the finished good), with optional workstation type, non negative minutes, output node and item, and a non negative output quantity (default 1). Its operation number is read only.

**Evidence** [bom_creator_operation.json L19–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator_operation/bom_creator_operation.json#L19-L89) `<module>`; [bom_creator_operation.py L7–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator_operation/bom_creator_operation.py#L7-L27) `<module>`

---

<a id="e-mfg-bom-plan-040"></a>

### E-MFG-BOM-PLAN-040 · Design material row fields

`data-model` · trigger `validate` · applies to BOM Creator Material · confidence high

A material assignment ties a design node (default 0, the finished good) to an operation, a source operation or a part node, with an item, a mandatory non negative quantity and a unit.

**Evidence** [bom_creator_material.json L18–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator_material/bom_creator_material.json#L18-L78) `<module>`; [bom_creator_material.py L7–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator_material/bom_creator_material.py#L7-L26) `<module>`

---

<a id="e-mfg-bom-plan-041"></a>

### E-MFG-BOM-PLAN-041 · BOM Update Log naming and properties

`naming` · trigger `validate` · applies to BOM Update Log · confidence high

A BOM Update Log is a submittable, change tracked record named `BOM-UPDT-LOG-.#####`; users do not create it from the list view.

**Evidence** [bom_update_log.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.json#L3-L3) `<module>`; [bom_update_log.json L98–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.json#L98-L98) `<module>`; [bom_update_log.json L100–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.json#L100-L100) `<module>`; [bom_update_log.json L139–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.json#L139-L139) `<module>`; [bom_update_log.py L25–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L25-L45) `<module>`

---

<a id="e-mfg-bom-plan-042"></a>

### E-MFG-BOM-PLAN-042 · BOM Update Log fields

`data-model` · trigger `validate` · applies to BOM Update Log · confidence high

A log holds current and new BOM, the update type (Replace BOM or Update Cost), a status (Queued, In Progress, Completed, Failed or Cancelled), an error log link, and for cost updates the hidden processed list, batch rows and the current level (hidden once Completed). The current BOM, new BOM and error log share a column shown only for the Replace BOM type. The log also records the log it amends (`amended_from`, read only, not copied).

**Evidence** [bom_update_log.json L23–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.json#L23-L95) `<module>`; [bom_update_log.py L25–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L25-L45) `<module>`; [bom_update_log.json L39–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.json#L39-L43) `<module>`

---

<a id="e-mfg-bom-plan-043"></a>

### E-MFG-BOM-PLAN-043 · BOM Update Log permissions by role

`permission` · trigger `validate` · applies to BOM Update Log · confidence high

System Manager may create, read, write, delete, submit, share, export, print, email and report. Manufacturing Manager has the same except delete. No role has a cancel right.

**Evidence** [bom_update_log.json L108–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.json#L108-L134) `<module>`; [bom_update_log.py L25–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L25-L45) `<module>`

---

<a id="e-mfg-bom-plan-044"></a>

### E-MFG-BOM-PLAN-044 · Cost update batch row

`data-model` · trigger `validate` · applies to BOM Update Batch · confidence high

Each batch row records its level, batch number, the hidden list of BOMs updated and a read only status of Pending or Completed.

**Evidence** [bom_update_batch.json L14–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_batch/bom_update_batch.json#L14-L40) `<module>`; [bom_update_batch.py L8–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_batch/bom_update_batch.py#L8-L24) `<module>`

---

<a id="e-mfg-bom-plan-045"></a>

### E-MFG-BOM-PLAN-045 · BOM Update Tool is a single settings style page

`data-model` · trigger `validate` · applies to BOM Update Tool · confidence high

The BOM Update Tool is a single record page that is read only as a document, hides the toolbar and cannot be created from a list.

**Evidence** [bom_update_tool.json L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.json#L62-L62) `<module>`; [bom_update_tool.json L78–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.json#L78-L78) `<module>`; [bom_update_tool.json L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.json#L61-L61) `<module>`; [bom_update_tool.json L58–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.json#L58-L58) `<module>`; [bom_update_tool.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.json#L3-L3) `<module>`; [bom_update_tool.py L18–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.py#L18-L29) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-046"></a>

### E-MFG-BOM-PLAN-046 · BOM Update Tool inputs

`data-model` · trigger `validate` · applies to BOM Update Tool · confidence high

The tool takes the BOM to replace and its replacement (both marked mandatory) with a Replace button, and a button to update the latest price in all BOMs.

**Evidence** [bom_update_tool.json L24–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.json#L24-L56) `<module>`; [bom_update_tool.py L18–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.py#L18-L29) `<module>`

---

<a id="e-mfg-bom-plan-047"></a>

### E-MFG-BOM-PLAN-047 · BOM Update Tool permissions by role

`permission` · trigger `validate` · applies to BOM Update Tool · confidence high

Only Manufacturing Manager has access, with read, write, create and share rights.

**Evidence** [bom_update_tool.json L69–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.json#L69-L77) `<module>`; [bom_update_tool.py L18–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.py#L18-L29) `<module>`

---

<a id="e-mfg-bom-plan-048"></a>

### E-MFG-BOM-PLAN-048 · Website item child rows

`data-model` · trigger `validate` · applies to BOM Website Item · confidence high

Website component rows (BOM Website Item) form a child table of their parent document, and changes to them are tracked.

**Evidence** [bom_website_item.json L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_website_item/bom_website_item.json#L48-L48) `<module>`; [bom_website_item.json L60–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_website_item/bom_website_item.json#L60-L60) `<module>`; [bom_website_item.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_website_item/bom_website_item.py#L8-L25) `<module>`

---

<a id="e-mfg-bom-plan-049"></a>

### E-MFG-BOM-PLAN-049 · Website item fields

`data-model` · trigger `validate` · applies to BOM Website Item · confidence high

A website component row lists item, name, description, quantity and image, none of them mandatory.

**Evidence** [bom_website_item.json L15–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_website_item/bom_website_item.json#L15-L46) `<module>`; [bom_website_item.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_website_item/bom_website_item.py#L8-L25) `<module>`

---

<a id="e-mfg-bom-plan-050"></a>

### E-MFG-BOM-PLAN-050 · Website operation fields

`data-model` · trigger `validate` · applies to BOM Website Operation · confidence high

A website operation row requires an operation and time in minutes and may carry a workstation, image and thumbnail.

**Evidence** [bom_website_operation.json L15–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_website_operation/bom_website_operation.json#L15-L45) `<module>`; [bom_website_operation.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_website_operation/bom_website_operation.py#L8-L25) `<module>`

---

<a id="e-mfg-bom-plan-051"></a>

### E-MFG-BOM-PLAN-051 · Master Production Schedule naming

`naming` · trigger `validate` · applies to Master Production Schedule · confidence high

A Master Production Schedule is named by its naming series and may be renamed; it is not submittable.

**Evidence** [master_production_schedule.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.json#L4-L4) `<module>`; [master_production_schedule.json L197–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.json#L197-L197) `<module>`; [master_production_schedule.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.json#L3-L3) `<module>`; [master_production_schedule.py L20–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L20-L51) `<module>`

---

<a id="e-mfg-bom-plan-052"></a>

### E-MFG-BOM-PLAN-052 · MPS header fields

`data-model` · trigger `validate` · applies to Master Production Schedule · confidence high

Company, posting date (default today), series `MPS.YY.-.######` and from date are mandatory; the to date is optional. A parent warehouse makes projected and forecast quantities include all its child warehouses.

**Evidence** [master_production_schedule.json L39–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.json#L39-L46) `<module>`; [master_production_schedule.json L69–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.json#L69-L106) `<module>`; [master_production_schedule.json L142–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.json#L142-L151) `<module>`; [master_production_schedule.py L20–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L20-L51) `<module>`

---

<a id="e-mfg-bom-plan-053"></a>

### E-MFG-BOM-PLAN-053 · MPS demand sources and tables

`data-model` · trigger `validate` · applies to Master Production Schedule · confidence high

A Master Production Schedule may draw on sales orders (`sales_orders`), material requests (`material_requests`) and a sales forecast (`sales_forecast`), and can be restricted to selected items (`select_items`). Its buttons fill the sales order table (`get_sales_orders`), the material request table (`get_material_requests`) and, from the actual demand (`get_actual_demand`), the item rows. The record also keeps an `amended_from` link, read only and not copied, although the document type is not submittable.

**Evidence** [master_production_schedule.json L63–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.json#L63-L68) `<module>`; [master_production_schedule.json L112–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.json#L112-L128) `<module>`; [master_production_schedule.json L152–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.json#L152-L182) `<module>`; [master_production_schedule.py L20–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L20-L51) `<module>`; [master_production_schedule.json L142–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.json#L142-L151) `<module>`

---

<a id="e-mfg-bom-plan-054"></a>

### E-MFG-BOM-PLAN-054 · Master Production Schedule permissions by role

`permission` · trigger `validate` · applies to Master Production Schedule · confidence high

System Manager, Manufacturing User, Manufacturing Manager, Stock User and Stock Manager may create, read, write, delete, share, export, print, email and report.

**Evidence** [master_production_schedule.json L199–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.json#L199-L260) `<module>`; [master_production_schedule.py L20–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L20-L51) `<module>`

---

<a id="e-mfg-bom-plan-055"></a>

### E-MFG-BOM-PLAN-055 · MPS item row

`data-model` · trigger `validate` · applies to Master Production Schedule Item · confidence high

A schedule row shows the item, item name, warehouse, delivery date and cumulative lead time read only, and lets the planned quantity (`planned_qty`), order release date, BOM and unit be edited.

**Evidence** [master_production_schedule_item.json L20–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule_item/master_production_schedule_item.json#L20-L85) `<module>`; [master_production_schedule_item.py L8–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule_item/master_production_schedule_item.py#L8-L29) `<module>`

---

<a id="e-mfg-bom-plan-056"></a>

### E-MFG-BOM-PLAN-056 · Production Plan naming and properties

`naming` · trigger `validate` · applies to Production Plan · confidence high

A Production Plan is a submittable document named by its naming series and listed oldest first.

**Evidence** [production_plan.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L3-L3) `<module>`; [production_plan.json L464–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L464-L464) `<module>`; [production_plan.json L489–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L489-L489) `<module>`; [production_plan.py L53–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L53-L129) `<module>`

---

<a id="e-mfg-bom-plan-057"></a>

### E-MFG-BOM-PLAN-057 · Production Plan permissions by role

`permission` · trigger `validate` · applies to Production Plan · confidence high

Only Manufacturing User is granted rights: create, read, write, delete, submit, cancel, amend, share, print and email. No Manufacturing Manager entry exists, and the Manufacturing User entry grants neither the report nor the export right.

**Evidence** [production_plan.json L472–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L472-L486) `<module>`; [production_plan.py L53–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L53-L129) `<module>`

---

<a id="e-mfg-bom-plan-058"></a>

### E-MFG-BOM-PLAN-058 · Production Plan header and source choice

`data-model` · trigger `validate` · applies to Production Plan · confidence high

Series `MFG-PP-.YYYY.-`, company and posting date (default today) are mandatory. Items may be fetched from Sales Order or Material Request. The read only status is Draft by default, or Submitted, Not Started, In Process, Completed, Closed, Cancelled or Material Requested.

**Evidence** [production_plan.json L73–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L73-L106) `<module>`; [production_plan.json L299–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L299-L318) `<module>`; [production_plan.py L53–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L53-L129) `<module>`

---

<a id="e-mfg-bom-plan-059"></a>

### E-MFG-BOM-PLAN-059 · Production Plan selection filters

`data-model` · trigger `validate` · applies to Production Plan · confidence high

Once a source is chosen, orders or requests can be filtered by item and date range; customer, project, sales order status (To Deliver and Bill, To Bill, To Deliver) and delivery date range apply to sales orders, and warehouse to material requests.

**Evidence** [production_plan.json L107–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L107-L158) `<module>`; [production_plan.json L340–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L340-L346) `<module>`; [production_plan.json L389–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L389-L400) `<module>`; [production_plan.py L53–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L53-L129) `<module>`

---

<a id="e-mfg-bom-plan-060"></a>

### E-MFG-BOM-PLAN-060 · Production Plan source tables and buttons

`data-model` · trigger `validate` · applies to Production Plan · confidence high

Source sales order or material request rows are not copied. The finished goods table (`po_items`) is mandatory and not copied; the fetch button shows on drafts with a source. Combining items applies to sales orders, with hidden reference rows.

**Evidence** [production_plan.json L159–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L159-L218) `<module>`; [production_plan.json L353–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L353-L370) `<module>`; [production_plan.py L53–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L53-L129) `<module>`

---

<a id="e-mfg-bom-plan-061"></a>

### E-MFG-BOM-PLAN-061 · Production Plan sub assembly options

`data-model` · trigger `validate` · applies to Production Plan · confidence high

Sub assemblies can be fetched on drafts with finished goods, optionally combined (off). Skipping available sub assemblies is on by default: quantity to order is BOM requirement less projected quantity, and a parent sub assembly warehouse includes its children. Considering process loss (off) enlarges work orders to cover BOM loss.

**Evidence** [production_plan.json L377–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L377-L388) `<module>`; [production_plan.json L401–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L401-L406) `<module>`; [production_plan.json L419–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L419-L425) `<module>`; [production_plan.json L434–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L434-L440) `<module>`; [production_plan.json L453–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L453-L459) `<module>`; [production_plan.py L53–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L53-L129) `<module>`

---

<a id="e-mfg-bom-plan-062"></a>

### E-MFG-BOM-PLAN-062 · Production Plan raw material options

`data-model` · trigger `validate` · applies to Production Plan · confidence high

On a Production Plan, including non stock items (`include_non_stock_items`), including subcontracted items (`include_subcontracted_items`) and `ignore_existing_ordered_qty` are all on by default. Despite its name, `ignore_existing_ordered_qty` when on means the projected quantity is deducted from the BOM requirement. Safety stock (`include_safety_stock`), minimum order quantity (`consider_minimum_order_qty`) and stock reservation (`reserve_stock`) are off as field defaults. Validation can switch `reserve_stock` on for a new plan, or clear it, according to Stock Settings ([E-MFG-BOM-PLAN-637](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-637)). Raw material is received into the target warehouse (`for_warehouse`), while availability can be checked across an optional group warehouse (`raw_material_group_warehouse`). A hidden, read only list of warehouses (`warehouses`) is also kept.

**Evidence** [production_plan.json L225–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L225-L243) `<module>`; [production_plan.json L319–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L319-L352) `<module>`; [production_plan.json L441–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L441-L452) `<module>`; [production_plan.py L53–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L53-L129) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-mfg-bom-plan-063"></a>

### E-MFG-BOM-PLAN-063 · Production Plan material requirement tables

`data-model` · trigger `validate` · applies to Production Plan · confidence high

A saved plan can download required materials; required material rows are fetched into a table that is not copied, and a button proposes transfer or purchase when items are in stock.

**Evidence** [production_plan.json L248–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L248-L270) `<module>`; [production_plan.json L407–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L407-L412) `<module>`; [production_plan.py L53–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L53-L129) `<module>`

---

<a id="e-mfg-bom-plan-064"></a>

### E-MFG-BOM-PLAN-064 · Production Plan totals

`data-model` · trigger `validate` · applies to Production Plan · confidence high

Total planned and total produced quantities are read only, default 0 and not copied.

**Evidence** [production_plan.json L277–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L277-L294) `<module>`; [production_plan.py L53–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L53-L129) `<module>`

---

<a id="e-mfg-bom-plan-065"></a>

### E-MFG-BOM-PLAN-065 · Sales Forecast naming and properties

`naming` · trigger `validate` · applies to Sales Forecast · confidence high

A Sales Forecast is a submittable document named by its naming series that may be renamed.

**Evidence** [sales_forecast.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.json#L4-L4) `<module>`; [sales_forecast.json L162–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.json#L162-L162) `<module>`; [sales_forecast.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.json#L3-L3) `<module>`; [sales_forecast.py L11–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L11-L33) `<module>`

---

<a id="e-mfg-bom-plan-066"></a>

### E-MFG-BOM-PLAN-066 · Sales Forecast header

`data-model` · trigger `validate` · applies to Sales Forecast · confidence high

Series `SF.YY.-.######`, company, the selected items, a parent warehouse (whose children are included), from date (default today), number of periods (`demand_number`, default 6) and frequency (Weekly or Monthly, default Monthly) are mandatory. A posting date (`posting_date`, default today) is kept and is not mandatory.

**Evidence** [sales_forecast.json L32–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.json#L32-L58) `<module>`; [sales_forecast.json L69–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.json#L69-L87) `<module>`; [sales_forecast.json L98–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.json#L98-L104) `<module>`; [sales_forecast.json L121–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.json#L121-L127) `<module>`; [sales_forecast.json L150–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.json#L150-L157) `<module>`; [sales_forecast.py L11–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L11-L33) `<module>`

---

<a id="e-mfg-bom-plan-067"></a>

### E-MFG-BOM-PLAN-067 · Sales Forecast demand rows and status

`data-model` · trigger `validate` · applies to Sales Forecast · confidence high

Demand rows are generated by a button shown on drafts. Status is read only: Planned, MPS Generated or Cancelled; the amendment link is read only and not copied.

**Evidence** [sales_forecast.json L92–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.json#L92-L120) `<module>`; [sales_forecast.json L142–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.json#L142-L149) `<module>`; [sales_forecast.py L11–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L11-L33) `<module>`

---

<a id="e-mfg-bom-plan-068"></a>

### E-MFG-BOM-PLAN-068 · Sales Forecast permissions by role

`permission` · trigger `validate` · applies to Sales Forecast · confidence high

System Manager, Sales User, Sales Manager, Manufacturing User and Manufacturing Manager may create, read, write, delete, submit, cancel, share, export, print, email and report. Stock Manager may only select.

**Evidence** [sales_forecast.json L170–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.json#L170-L245) `<module>`; [sales_forecast.py L11–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L11-L33) `<module>`

---

<a id="e-mfg-bom-plan-069"></a>

### E-MFG-BOM-PLAN-069 · Sales Forecast item row

`data-model` · trigger `validate` · applies to Sales Forecast Item · confidence high

A Sales Forecast row requires an item (`item_code`), which is read only. The item name, the sales unit (`uom`, taken from the item sales unit when empty), the delivery date and the warehouse are read only, and the demand quantity (`demand_qty`) is non negative and editable.

**Evidence** [sales_forecast_item.json L17–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast_item/sales_forecast_item.json#L17-L72) `<module>`; [sales_forecast_item.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast_item/sales_forecast_item.py#L8-L26) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-070"></a>

### E-MFG-BOM-PLAN-070 · BOM form pickers for components and operations

`defaulting` · trigger `client` · applies to BOM · confidence high

The component sub BOM picker is limited to active submitted BOMs of the row's item; this later filter replaces an earlier one on currency and company. The operation BOM picker asks for active submitted BOMs of the row's finished good in the same currency and company. Workstations must be enabled and, if the row has a workstation type, of that type.

**Evidence** [bom.js L13–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L13-L35) `<module>`; [bom.js L51–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L51-L63) `<module>`; [bom.js L99–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L99-L108) `<module>`

---

<a id="e-mfg-bom-plan-071"></a>

### E-MFG-BOM-PLAN-071 · Component operation can only be one of the BOM operations

`validation` · trigger `client` · applies to BOM · confidence high

Choosing an operation on a component row offers only the operations listed in the operations table. If that table is empty, the picker refuses and asks to add operations first.

**Refused when**

- No operations exist when a component operation is picked

**Evidence** [bom.js L37–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L37-L49) `<module>`

---

<a id="e-mfg-bom-plan-072"></a>

### E-MFG-BOM-PLAN-072 · BOM item, warehouse and project pickers

`defaulting` · trigger `client` · applies to BOM · confidence high

On the BOM form the finished item picker offers stock items, or for a phantom BOM non stock items that are also not fixed assets; the fixed asset condition is applied or removed each time the form is refreshed. The component item picker requires items included in manufacturing that are not fixed assets. The project, default source warehouse, default target warehouse and component source warehouse pickers are limited to the BOM company. A filter that hides Completed and Cancelled projects is declared first but is replaced by the company filter set afterwards for the same field, so it has no effect.

**Evidence** [bom.js L65–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L65-L97) `<module>`; [bom.js L110–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L110-L112) `<module>`; [bom.js L147–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L147-L155) `<module>`; [bom.js L433–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L433-L438) `<module>`

---

<a id="e-mfg-bom-plan-073"></a>

### E-MFG-BOM-PLAN-073 · Finished goods costing and operations are exclusive in the form

`validation` · trigger `client` · applies to BOM · confidence high

Saving is refused when both operations and finished goods based operating cost are ticked. Ticking one hides the other.

**Refused when**

- Both costing options are selected

**Evidence** [bom.js L117–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L117-L123) `<module>`; [bom.js L261–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L261-L271) `<module>`

---

<a id="e-mfg-bom-plan-074"></a>

### E-MFG-BOM-PLAN-074 · Default final operation of a semi finished goods BOM

`defaulting` · trigger `client` · applies to BOM · confidence high

On save, when semi finished goods are tracked and no operation is marked final, the single operation producing the BOM item is marked; if none produces it and the last operation has no finished good, the last one is marked. Final operations without a finished good get the BOM item.

**Evidence** [bom.js L128–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L128-L145) `<module>`

---

<a id="e-mfg-bom-plan-075"></a>

### E-MFG-BOM-PLAN-075 · Picking the finished good of an operation marks the final step

`defaulting` · trigger `client` · applies to BOM · confidence high

Changing an operation's finished good sets its final step flag to whether that item equals the BOM item.

**Evidence** [bom.js L749–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L749-L757) `<module>`

---

<a id="e-mfg-bom-plan-076"></a>

### E-MFG-BOM-PLAN-076 · Semi finished goods operation columns

`defaulting` · trigger `client` · applies to BOM · confidence high

The finished good, quantity, sub BOM, material transfer, warehouse, subcontracting and final step columns of operations are editable, listed and visible only when semi finished goods are tracked.

**Evidence** [bom.js L161–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L161-L195) `<module>`

---

<a id="e-mfg-bom-plan-077"></a>

### E-MFG-BOM-PLAN-077 · Operations require the manufacturing setting

`permission` · trigger `client` · applies to BOM, BOM Creator · confidence high

When operations and job cards are not enabled in Manufacturing Settings, a BOM without operations cannot turn them on, and a BOM Creator cannot turn on semi finished goods tracking; each shows a hint linking to the setting. Records that already have the option keep it editable.

**Settings**

- `enable_operations_and_job_cards` from Manufacturing Settings

**Edge cases**

- On the design form the tracking box is disabled only while it is unticked.

**Evidence** [bom.js L273–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L273-L292) `<module>`; [bom_creator.js L45–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L45-L68) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-078"></a>

### E-MFG-BOM-PLAN-078 · Stage summary of a semi finished goods BOM

`report` · trigger `client` · applies to BOM · confidence high

For each operation the summary shows the output item, a last step mark and its raw material count (components whose operation row equals the operation position), or that materials come from its BOM, or that there are none. On saved drafts, stages with neither offer to add raw materials.

**Evidence** [bom.js L197–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L197-L216) `<module>`; [bom.js L218–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L218-L246) `<module>`

---

<a id="e-mfg-bom-plan-079"></a>

### E-MFG-BOM-PLAN-079 · Default warehouses copied to operations

`defaulting` · trigger `client` · applies to BOM · confidence high

Choosing a default source warehouse on a BOM writes it to every operation row as `source_warehouse`; clearing the field changes nothing. Changing the default target warehouse, including clearing it, writes the value to every operation row output warehouse (`fg_warehouse`) and refetches the cost of each secondary item whose valuation type is Valuation Rate, because those are valued in that warehouse.

**Evidence** [bom.js L298–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L298-L321) `<module>`

---

<a id="e-mfg-bom-plan-080"></a>

### E-MFG-BOM-PLAN-080 · BOM form action buttons

`automation` · trigger `client` · applies to BOM · confidence high

The finished item can be changed only before first save. Saved, non cancelled BOMs offer Update Cost and Browse BOM; submitted or cancelled ones offer New Version, which opens a copy. Submitted non phantom BOMs offer Work Order, plus Variant BOM for templates and Quality Inspection when inspection is required. New Version makes a browser side copy of the document (`copy_doc`) and opens it unsaved; no server method is called.

**Evidence** [bom.js L323–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L323-L395) `<module>`

---

<a id="e-mfg-bom-plan-081"></a>

### E-MFG-BOM-PLAN-081 · Alternative items and template notice on a BOM

`automation` · trigger `client` · applies to BOM · confidence high

A draft BOM that allows alternatives and has an alternative enabled row offers to pick alternate items, keeping the original item. Rows whose item differs from the original are highlighted. A template BOM shows a notice that it is used to make orders for variants.

**Evidence** [bom.js L329–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L329-L334) `<module>`; [bom.js L397–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L397-L431) `<module>`

---

<a id="e-mfg-bom-plan-082"></a>

### E-MFG-BOM-PLAN-082 · Work order and variant BOM prompt

`automation` · trigger `client` · applies to BOM, Work Order · confidence high

The Work Order and Variant BOM buttons open a prompt. It asks for a variant item when the BOM is a template (mandatory, limited to variants of the BOM item). For a Work Order it also asks for the quantity to manufacture (default 1) and, unless semi finished goods are tracked, whether to use multi level BOMs (default taken from the BOM load data `use_multi_level_bom`); the Variant BOM prompt asks for neither. The Work Order call passes the BOM, item, quantity (0 when empty), company, project, the variant rows and the multi level flag, which is forced to 0 when semi finished goods are tracked. The returned document is opened.

**Evidence** [bom.js L441–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L441-L493) `<module>`; [bom.js L495–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L495-L553) `<module>`

---

<a id="e-mfg-bom-plan-083"></a>

### E-MFG-BOM-PLAN-083 · Template raw materials in the variant prompt

`validation` · trigger `client` · applies to BOM, Work Order · confidence high

When any component of the BOM is a template item (`has_variants`), the work order or variant BOM prompt shows a table asking for the variant of each, prefilled with the component quantity divided by the BOM quantity times the quantity to make (1 for the variant BOM prompt, which has no quantity field), with unit, source warehouse and operation. Variants offered are those of the row template item. The table is hidden when multi level use is ticked; otherwise every row needs a variant item or the prompt refuses. Picking a variant sets an empty quantity to 1, and opening the variant picker before a template item is chosen is refused.

**Refused when**

- A template row has no variant in single level mode
- The variant picker is opened without a template item

**Formula**

row quantity = row qty / BOM quantity * quantity to make

**Evidence** [bom.js L555–639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L555-L639) `<module>`; [bom.js L643–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L643-L675) `<module>`; [bom.js L469–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L469-L492) `<module>`

---

<a id="e-mfg-bom-plan-084"></a>

### E-MFG-BOM-PLAN-084 · Recalculating template quantities as the order quantity changes

`calculation` · trigger `client` · applies to BOM · confidence high

Changing the quantity in the prompt sets each template row quantity to the BOM component quantity times the new quantity divided by the BOM quantity. The component quantities are looked up by item code, so when the BOM lists the same template item more than once every such row takes the quantity of the last one. No rounding is applied.

**Evidence** [bom.js L523–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L523-L542) `<module>`

---

<a id="e-mfg-bom-plan-085"></a>

### E-MFG-BOM-PLAN-085 · Update cost from the form

`automation` · trigger `client` · applies to BOM · confidence high

Update Cost calls the server costing with parent updating on, saving when asked, not as a child BOM. Choosing Valuation Rate or Last Purchase Rate resets the price list conversion rate to 1.

**Evidence** [bom.js L685–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L685-L706) `<module>`

---

<a id="e-mfg-bom-plan-086"></a>

### E-MFG-BOM-PLAN-086 · Price list handling on a BOM

`defaulting` · trigger `client` · applies to BOM · confidence high

A price list chosen while the costing basis is not Price List is cleared. Otherwise selecting it, or changing its conversion rate under that basis, applies the price list. A currency equal to the company currency forces the conversion rate to 1; any other rate change recalculates costs.

**Evidence** [bom.js L799–805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L799-L805) `<module>`; [bom.js L830–847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L830-L847) `<module>`

---

<a id="e-mfg-bom-plan-087"></a>

### E-MFG-BOM-PLAN-087 · Fetching routing and computing process loss

`calculation` · trigger `client` · applies to BOM · confidence high

Selecting a routing on a BOM with operations replaces the operations with the routing's and recalculates costs; enabling operations with a routing and no rows does the same. Process loss quantity is BOM quantity times loss percentage divided by 100, else zero. Toggling phantom clears the item, unit and components and sets quantity 1. The loss quantity is recomputed only when the percentage is changed in the form, not when the BOM quantity is changed.

**Formula**

process_loss_qty = quantity * process_loss_percentage / 100

**Evidence** [bom.js L264–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L264-L266) `<module>`; [bom.js L708–745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L708-L745) `<module>`

---

<a id="e-mfg-bom-plan-088"></a>

### E-MFG-BOM-PLAN-088 · Loading component details when an item changes

`automation` · trigger `client` · applies to BOM · confidence high

Changing a row item clears its sub BOM, unit, conversion factor and stock quantity, sets do not explode when it is the BOM item itself, and fetches details from the server using company, sub BOM, quantity, unit, supplier flag and source warehouse (else the default). A company must be chosen first. Rates are not fetched for secondary rows. The same handler serves secondary item rows: for them the rate is not requested, and a row whose valuation type is Valuation Rate then has its cost fetched.

**Refused when**

- No company is selected

**Evidence** [bom.js L807–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L807-L828) `<module>`; [bom.js L881–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L881-L923) `<module>`

---

<a id="e-mfg-bom-plan-089"></a>

### E-MFG-BOM-PLAN-089 · Component changes that refetch details

`automation` · trigger `client` · applies to BOM · confidence high

Changing sub BOM, do not explode or source warehouse refetches the row details. The alternative allowed flag is copied from the item. Ticking supplier sourced forces the rate to 0, and unticking refetches. Typing a rate into a supplier sourced row also resets it to 0.

**Evidence** [bom.js L873–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L873-L875) `<module>`; [bom.js L1131–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L1131-L1170) `<module>`; [bom.js L1164–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L1164-L1170) `<module>`

---

<a id="e-mfg-bom-plan-090"></a>

### E-MFG-BOM-PLAN-090 · Rate cannot be edited for a sub assembly row

`validation` · trigger `client` · applies to BOM · confidence high

Editing the rate of a row that has a sub BOM shows a message and refetches the details, restoring the computed rate. Otherwise material and total costs are recalculated.

**Evidence** [bom.js L930–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L930-L940) `<module>`

---

<a id="e-mfg-bom-plan-091"></a>

### E-MFG-BOM-PLAN-091 · Stock quantity of a component row

`calculation` · trigger `client` · applies to BOM · confidence high

Changing quantity sets stock quantity to quantity times conversion factor without rounding. Changing conversion factor rounds both inputs and the result to their precisions and updates costs. Changing quantity also recalculates material and total costs. After a conversion factor change the form calls the server cost update with saving off, and applies the standard rule that toggles whether the conversion factor can be edited according to whether the unit differs from the stock unit.

**Formula**

stock_qty = qty * conversion_factor

**Evidence** [bom.js L849–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L849-L858) `<module>`; [bom.js L925–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L925-L928) `<module>`; [bom.js L1140–1144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L1140-L1144) `<module>`; [bom.js L685–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L685-L700) `<module>`; [transaction.js L1896–1907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1896-L1907) `<module>`

---

<a id="e-mfg-bom-plan-092"></a>

### E-MFG-BOM-PLAN-092 · Default flag forces the active flag

`defaulting` · trigger `client` · applies to BOM · confidence high

Ticking default also ticks active. This is applied by the form when the box is ticked, and nothing is done when it is cleared.

**Evidence** [bom.js L877–879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L877-L879) `<module>`

---

<a id="e-mfg-bom-plan-093"></a>

### E-MFG-BOM-PLAN-093 · Operation defaults from operation, workstation and type

`defaulting` · trigger `client` · applies to BOM · confidence high

Choosing an operation copies its description and workstation. Choosing a workstation or workstation type stores its hour rate as company currency rate and its rate divided by the BOM conversion rate as hour rate, then recalculates costs. Choosing a type clears the workstation.

**Open questions**

- A precision of 2 is passed to the field update call rather than to the number conversion, so rounding is left to the field.

**Formula**

hour_rate = workstation rate / conversion_rate

**Evidence** [bom.js L1054–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L1054-L1074) `<module>`; [bom.js L1076–1129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L1076-L1129) `<module>`

---

<a id="e-mfg-bom-plan-094"></a>

### E-MFG-BOM-PLAN-094 · Operating cost shown in the form

`calculation` · trigger `client` · applies to BOM · confidence high

With operations each row costs hour rate times minutes divided by 60, converted by the conversion rate, and cost per unit divides by batch size (1 if none). Rows that are not fixed time and are costed by BOM quantity or batch based operation count per unit cost times BOM quantity in the total. Without operations but finished goods based, the cost is quantity times cost per BOM quantity, company value rounded to 2 decimals. The form first resets both totals to zero, so a BOM with neither option shows no operating cost. Row operating cost and company cost are rounded to their field precision while cost per unit is not. The recalculation runs when hour rate, time, batch size, the BOM quantity costing tick or fixed time changes.

**Formula**

row = hour_rate * time_in_mins / 60; batch row total = row / batch_size * quantity

**Evidence** [bom.js L948–980](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L948-L980) `<module>`; [bom.js L863–871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L863-L871) `<module>`

---

<a id="e-mfg-bom-plan-095"></a>

### E-MFG-BOM-PLAN-095 · Raw material cost shown in the form

`calculation` · trigger `client` · applies to BOM · confidence high

Each component amount is rate times quantity and the company amount multiplies by the conversion rate, with no rounding. Consumed per unit is stock quantity divided by BOM quantity. Totals are sums of the amounts. The company currency rate (`base_rate`) is set to rate times conversion rate.

**Evidence** [bom.js L983–1011](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L983-L1011) `<module>`

---

<a id="e-mfg-bom-plan-096"></a>

### E-MFG-BOM-PLAN-096 · Secondary item cost allocation in the form

`calculation` · trigger `client` · applies to BOM · confidence high

Valuation Rate and Manual rows keep their own cost. Other rows get their allocation percentage of raw material cost less those own costs. Costs and company costs are rounded to the raw material cost precision and totalled.

**Formula**

cost = (raw_material_cost - own costs) * cost_allocation_per / 100

**Evidence** [bom.js L1014–1037](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L1014-L1037) `<module>`

---

<a id="e-mfg-bom-plan-097"></a>

### E-MFG-BOM-PLAN-097 · BOM total cost shown in the form

`calculation` · trigger `client` · applies to BOM · confidence high

The BOM form total cost is operating cost plus raw material cost less secondary items cost, computed the same way in both currencies. All costs are recalculated on save. Removing an operation row recalculates operating and total cost, removing a component row recalculates raw material and total cost, and changing the BOM quantity recalculates operating and total cost only. The client script has no handler for removing a secondary item row.

**Formula**

total = operating + raw material - secondary

**Evidence** [bom.js L1040–1052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L1040-L1052) `<module>`; [bom.js L1172–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L1172-L1175) `<module>`; [bom.js L1191–1193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L1191-L1193) `<module>`; [bom.js L256–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L256-L259) `<module>`; [bom.js L1224–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L1224-L1241) `<module>`

---

<a id="e-mfg-bom-plan-098"></a>

### E-MFG-BOM-PLAN-098 · Secondary item valuation type change

`automation` · trigger `client` · applies to BOM · confidence high

Types other than % of Component Cost clear the allocation percentage. Valuation Rate fetches the cost, also when its process loss percentage changes; the percentage type clears cost so it is allocated; Manual keeps the typed cost.

**Evidence** [bom.js L1224–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L1224-L1241) `<module>`

---

<a id="e-mfg-bom-plan-099"></a>

### E-MFG-BOM-PLAN-099 · Valuation rate cost of a secondary item

`calculation` · trigger `client` · applies to BOM · confidence high

The server rate for item, company and default target warehouse is divided by the conversion rate and multiplied by the stock quantity less loss, where loss is the percentage of stock quantity rounded and capped at the stock quantity. A stale reply is discarded or refetched when item, company, warehouse or type changed. The fetch is triggered by the item, valuation type, loss percentage or default target warehouse changing; the client script does not refetch it when the secondary row quantity alone changes.

**Formula**

cost = rate / conversion_rate * (stock_qty - min(round(stock_qty * process_loss_per / 100), stock_qty))

**Evidence** [bom.js L1243–1290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L1243-L1290) `<module>`

---

<a id="e-mfg-bom-plan-100"></a>

### E-MFG-BOM-PLAN-100 · Adding materials to a stage

`automation` · trigger `client` · applies to BOM · confidence high

Choosing a BOM on an operation fills its finished good from that BOM if empty and replaces the stage materials from it. Add Raw Materials opens a table prefilled with the stage rows; the finished good cannot be picked, new quantities default to 1, and the rows are sent to the server.

**Evidence** [bom.js L771–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L771-L795) `<module>`; [bom.js L1314–1410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L1314-L1410) `<module>`

---

<a id="e-mfg-bom-plan-101"></a>

### E-MFG-BOM-PLAN-101 · BOM list status indicator

`report` · trigger `client` · applies to BOM · confidence high

The list shows Template for active template BOMs, else Default, else Active, else Not active.

**Evidence** [bom_list.js L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom_list.js#L1-L14) `<module>`

---

<a id="e-mfg-bom-plan-102"></a>

### E-MFG-BOM-PLAN-102 · BOM tree browser

`report` · trigger `client` · applies to BOM · confidence high

The tree view loads children from the server, labels nodes with item code, name and quantity with its unit, allows editing expandable nodes and creating a new BOM when the user may, and offers no adding of nodes. The root node is labelled with the BOM name and other nodes with the item code, the item name is appended when it differs, the unit is the row unit or else the stock unit, and a node without a quantity shows only the item code or value.

**Evidence** [bom_tree.js L1–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom_tree.js#L1-L30) `<module>`; [bom_tree.js L48–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom_tree.js#L48-L69) `<module>`; [bom_tree.js L83–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom_tree.js#L83-L102) `<module>`

---

<a id="e-mfg-bom-plan-103"></a>

### E-MFG-BOM-PLAN-103 · Production plan temporary row names and reservation toggle

`defaulting` · trigger `client` · applies to Production Plan · confidence high

Before save each finished goods row stores its name as a temporary name so sub assembly rows can be relinked. The reserve stock option is shown only when reservation is enabled. Sub assembly and material rows cannot be added by hand.

**Evidence** [production_plan.js L5–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L5-L17) `<module>`; [production_plan.js L27–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L27-L28) `<module>`

---

<a id="e-mfg-bom-plan-104"></a>

### E-MFG-BOM-PLAN-104 · Production plan pickers

`defaulting` · trigger `client` · applies to Production Plan · confidence high

On a Production Plan form, sales orders are offered by a server query on company and item. The target warehouse (`for_warehouse`) must be a non group warehouse of the company, inside the raw material group when one is set, and the raw material group must be a group warehouse. The sub assembly warehouse and the warehouses of finished good and material rows are limited to the company. Material requests must be submitted, not Stopped and of type Manufacture. Finished items must be stock items, and their BOM picker offers submitted, active BOMs of the row item, asking for the item first when none is chosen.

**Evidence** [production_plan.js L31–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L31-L51) `<module>`; [production_plan.js L53–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L53-L97) `<module>`; [production_plan.js L99–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L99-L113) `<module>`; [queries.py L399–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L399-L406) `bom`

---

<a id="e-mfg-bom-plan-105"></a>

### E-MFG-BOM-PLAN-105 · Changing the raw material group clears the target warehouse

`defaulting` · trigger `client` · applies to Production Plan · confidence high

Changing the raw material group warehouse while a target warehouse is set clears the target warehouse.

**Evidence** [production_plan.js L116–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L116-L121) `<module>`

---

<a id="e-mfg-bom-plan-106"></a>

### E-MFG-BOM-PLAN-106 · Production plan buttons after submission

`automation` · trigger `client` · applies to Production Plan · confidence high

A submitted Production Plan shows a progress bar and a link to the Production Plan Summary report. While its status is not Completed, a Closed plan offers Re-open and any other offers Close; if it is also not Closed it offers Work Order or Subcontract PO when some row is still pending, and Material Request when some material row quantity exceeds its requested quantity. A Completed plan offers none of these actions.

**Evidence** [production_plan.js L123–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L123-L190) `<module>`

---

<a id="e-mfg-bom-plan-107"></a>

### E-MFG-BOM-PLAN-107 · Which plan rows still need work orders

`calculation` · trigger `client` · applies to Production Plan · confidence high

Finished goods and sub assembly rows are pending when the server supplied pending quantity is positive. Without it, a row with a planned quantity is pending while that exceeds ordered quantity, else while quantity exceeds received or ordered quantity.

**Evidence** [production_plan.js L243–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L243-L267) `<module>`

---

<a id="e-mfg-bom-plan-108"></a>

### E-MFG-BOM-PLAN-108 · Stock reservation buttons on a plan

`automation` · trigger `client` · applies to Production Plan, Stock Reservation Entry · confidence high

On a submitted Production Plan with `reserve_stock` on, the sub assembly section offers reserving when a row has `required_qty` greater than `stock_reserved_qty`, and the raw material section when `required_bom_qty` is greater than the reserved quantity. Each section offers unreserving and viewing reserved stock when any of its rows has a reserved quantity above zero.

**Evidence** [production_plan.js L269–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L269-L333) `<module>`

---

<a id="e-mfg-bom-plan-109"></a>

### E-MFG-BOM-PLAN-109 · Plan actions calling the server

`automation` · trigger `client` · applies to Production Plan, Material Request · confidence high

Closing and reopening set the status with stock balance updates. Creating work orders reloads the plan. Creating material requests first asks whether to submit them and passes the answer.

**Evidence** [production_plan.js L335–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L335-L381) `<module>`

---

<a id="e-mfg-bom-plan-110"></a>

### E-MFG-BOM-PLAN-110 · Fetching demand into a plan

`automation` · trigger `client` · applies to Production Plan · confidence high

Sales orders, material requests, finished goods and sub assemblies are fetched by server methods. Fetching items or toggling combine items clears the item references; combining regroups sales order items and refetches existing sub assemblies; toggling combine sub items refetches existing sub assemblies after clearing them.

**Evidence** [production_plan.js L383–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L383-L453) `<module>`

---

<a id="e-mfg-bom-plan-111"></a>

### E-MFG-BOM-PLAN-111 · Fetching raw material requirements from the form

`validation` · trigger `client` · applies to Production Plan · confidence high

Both material actions on the plan form refuse without a target warehouse (`for_warehouse`) and mark it mandatory. Fetching raw materials calls the server with the target warehouse as the only source warehouse and replaces the material rows with the result. The transfer action calls the server with no source warehouses when `ignore_existing_ordered_qty` is off; when it is on it asks for source warehouses of the company, preset to the raw material group, and calls the server with them.

**Refused when**

- No target warehouse is selected

**Evidence** [production_plan.js L455–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L455-L544) `<module>`

---

<a id="e-mfg-bom-plan-112"></a>

### E-MFG-BOM-PLAN-112 · Downloading required materials

`integration` · trigger `client` · applies to Production Plan · confidence high

The download asks for at least one warehouse of the company, preset to the raw material group or else target warehouse, and posts the plan to the server export.

**Evidence** [production_plan.js L546–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L546-L586) `<module>`

---

<a id="e-mfg-bom-plan-113"></a>

### E-MFG-BOM-PLAN-113 · Production plan progress bar

`report` · trigger `client` · applies to Production Plan · confidence high

The bar shows total produced over total planned as a percentage, at least 0.5 percent when zero, with produced quantity per item summed over finished goods rows.

**Formula**

width = total_produced_qty / total_planned_qty * 100

**Evidence** [production_plan.js L588–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L588-L619) `<module>`

---

<a id="e-mfg-bom-plan-114"></a>

### E-MFG-BOM-PLAN-114 · Row lookups on plan tables

`defaulting` · trigger `client` · applies to Production Plan · confidence high

Choosing a finished item on a plan copies every field returned by the server item lookup onto the row. Changing a material row warehouse, when the row has an item and the plan a company, refreshes its projected and actual quantity from the pooled stock lookup. Changing a material row request type to anything other than Material Transfer clears its source warehouse (`from_warehouse`).

**Evidence** [production_plan.js L622–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L622-L673) `<module>`; [production_plan.py L2445–2448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2445-L2448) `get_pooled_bin_details`

---

<a id="e-mfg-bom-plan-115"></a>

### E-MFG-BOM-PLAN-115 · Sales order rows on a plan

`validation` · trigger `client` · applies to Production Plan, Sales Order · confidence high

Choosing a sales order first has the server validate it, then fills the order date, customer and grand total.

**Evidence** [production_plan.js L675–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L675-L706) `<module>`

---

<a id="e-mfg-bom-plan-116"></a>

### E-MFG-BOM-PLAN-116 · Sub assembly warehouse copied to all rows

`defaulting` · trigger `client` · applies to Production Plan · confidence high

Changing the finished goods warehouse (`fg_warehouse`) of a sub assembly row to a non empty value copies it only into the other sub assembly rows that have no warehouse yet; rows with a warehouse keep it. When the edited row has an item and a warehouse, its actual and projected quantity are then refreshed; other rows are not refreshed.

**Evidence** [production_plan.js L708–734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L708-L734) `<module>`; [utils.js L298–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L298-L307) `<module>`; [production_plan.py L2445–2448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2445-L2448) `get_pooled_bin_details`

---

<a id="e-mfg-bom-plan-117"></a>

### E-MFG-BOM-PLAN-117 · Production plan list

`report` · trigger `client` · applies to Production Plan · confidence high

The list hides Closed plans by default and displays status Submitted as Not Started. Indicator colours are red for Draft, orange for Not Started and In Process, green for Completed, yellow for Material Requested and gray or grey for Cancelled and Closed.

**Evidence** [production_plan_list.js L1–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan_list.js#L1-L23) `<module>`

---

<a id="e-mfg-bom-plan-118"></a>

### E-MFG-BOM-PLAN-118 · BOM Creator pickers and design file types

`defaulting` · trigger `client` · applies to BOM Creator · confidence high

The finished item is a stock item, or a non stock item for phantom designs; row items must be enabled; row BOMs must be submitted BOMs of the row item; the default warehouse must be a non group warehouse of the company. Design files are limited to .step, .stp and .csv.

**Evidence** [bom_creator.js L5–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L5-L18) `<module>`

---

<a id="e-mfg-bom-plan-119"></a>

### E-MFG-BOM-PLAN-119 · BOM Creator company, currency and design name

`defaulting` · trigger `client` · applies to BOM Creator · confidence high

A new record takes the user's default company, and the company's currency follows the company. The design name follows the item name while it is empty or still equal to the previous item name.

**Evidence** [bom_creator.js L20–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L20-L24) `<module>`; [bom_creator.js L70–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L70-L74) `<module>`; [bom_creator.js L89–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L89-L96) `<module>`

---

<a id="e-mfg-bom-plan-120"></a>

### E-MFG-BOM-PLAN-120 · Reading a design file automatically

`automation` · trigger `client` · applies to BOM Creator · confidence high

A draft with a design file, company and item is saved as soon as the file is attached, or when the item is chosen on a new record, so the server reads the file.

**Evidence** [bom_creator.js L84–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L84-L87) `<module>`; [bom_creator.js L102–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L102-L110) `<module>`

**Audit** round 3 (after the re-read): faithful

---
