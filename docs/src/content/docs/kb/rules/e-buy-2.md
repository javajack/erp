---
title: "E-BUY: rules 122 to 241"
description: "Rule catalogue for Buying, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Buying](/kb/trade/e-buy/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-buy-122"></a>

### E-BUY-122 · Purchase Order fields from letter_head to represents_company

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Order · confidence high

The Purchase Order definition declares these fields. `letter_head` is a link to Letter Head; it is editable after submission. `select_print_heading` is a link to Print Heading; it is editable after submission, left out of copies. `group_same_items` is a yes/no flag; it is defaulted to off, editable after submission. `language` is a short text. `from_date` is a date; it is editable after submission, left out of copies. `to_date` is a date; it is editable after submission, left out of copies. `auto_repeat` is a link to Auto Repeat; it is read-only, left out of copies. `update_auto_repeat_reference` is an action button; it is editable after submission; it is shown only when `auto_repeat` has a value. `tax_category` is a link to Tax Category. `set_reserve_warehouse` is a link to Warehouse; it is shown only when `supplied_items` has a value. `billing_address` is a link to Address. `billing_address_display` is a formatted text; it is read-only. `is_internal_supplier` is a yes/no flag; it is read-only, defaulted to off, filled from field `is_internal_supplier` of the record linked in `supplier`. `represents_company` is a link to Company; it is read-only, filled from field `represents_company` of the record linked in `supplier`, not restricted by user permissions.

**Evidence** [purchase_order.json L988–1124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.json#L988-L1124) `<module>`; [purchase_order.py L41–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L41-L177) `<module>`

---

<a id="e-buy-123"></a>

### E-BUY-123 · Purchase Order fields from cost_center to title

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Order · confidence high

The Purchase Order definition declares these fields. `cost_center` is a link to Cost Center. `project` is a link to Project. `is_old_subcontracting_flow` is a yes/no flag; it is read-only, hidden, defaulted to off. `set_from_warehouse` is a link to Warehouse; it is not restricted by user permissions; it is shown only when `is_internal_supplier` is on. `incoterm` is a link to Incoterm. `named_place` is a short text; it is shown only when `incoterm` has a value. `advance_payment_status` is a selection among Not Initiated, Initiated, Partially Paid, Fully Paid; it is hidden, left out of copies. `has_unit_price_items` is a yes/no flag; it is hidden, defaulted to off, left out of copies. `dispatch_address` is a link to Address. `dispatch_address_display` is a formatted text; it is read-only. `supplier_group` is a link to Supplier Group; it is hidden. `last_scanned_warehouse` is a short text; it is computed and not stored; it is shown only when `last_scanned_warehouse` has a value. `mps` is a link to Master Production Schedule; it is read-only. `item_wise_tax_details` is a child table of Item Wise Tax Detail rows; it is hidden, left out of copies. `transaction_time` is a time; it is defaulted to Now; it is shown only when `is_internal_supplier` is on; it becomes mandatory when `is_internal_supplier` is on. `title` is a short text; it is editable after submission, left out of copies.

**Evidence** [purchase_order.json L1131–1280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.json#L1131-L1280) `<module>`; [purchase_order.json L1281–1332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.json#L1281-L1332) `<module>`; [purchase_order.py L41–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L41-L177) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-124"></a>

### E-BUY-124 · Purchase Order document behaviour and naming

`naming` · trigger `called-by:frappe.new_doc` · applies to Purchase Order · confidence high

Purchase Order is a standalone document type. It is submittable, so records move from draft to submitted and can then be cancelled. Record names are generated from the series chosen in `naming_series`, unless the controller overrides naming. Its title is taken from `supplier_name`. Link searches also use `status`, `transaction_date`, `supplier`, `grand_total`. Its activity is also linked to the record in `supplier`. Changes are tracked as versions. Records may be bulk imported. It can be set to repeat automatically. Lists are sorted by `creation` descending by default.

**Evidence** [purchase_order.json L1–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.json#L1-L12) `<module>`; [purchase_order.json L1333–1395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.json#L1333-L1395) `<module>`; [purchase_order.py L41–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L41-L177) `<module>`

---

<a id="e-buy-125"></a>

### E-BUY-125 · Purchase Order role permissions

`permission` · trigger `called-by:check_permission` · applies to Purchase Order · confidence high

The Purchase Order definition grants these rights. At document level, Stock User has read, report; Purchase Manager, Purchase User each have read, write, create, delete, submit, cancel, amend, report, print, email, share. At field permission level 1, Purchase Manager has read, write. Roles not listed get no rights from the definition. The level-restricted fields are `ignore_pricing_rule`.

**Evidence** [purchase_order.json L1345–1385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.json#L1345-L1385) `<module>`; [purchase_order.json L446–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.json#L446-L453) `<module>`; [purchase_order.py L41–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L41-L177) `<module>`

---

<a id="e-buy-126"></a>

### E-BUY-126 · Purchase Order Item fields from item_code to conversion_factor

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Order Item · confidence high

The Purchase Order Item definition declares these fields. `item_code` is a link to Item; it is mandatory. `supplier_part_no` is a short text; it is read-only, hidden. `item_name` is a short text; it is mandatory. `schedule_date` is a date; it is mandatory, editable after submission. `expected_delivery_date` is a date; it is editable after submission. `description` is a formatted text. `image` is a file attachment; it is hidden, filled from field `image` of the record linked in `item_code`. `image_view` is an image display of the file in `image`. `qty` is a decimal number; it is mandatory, not allowed to be negative. `stock_uom` is a link to UOM; it is mandatory, read-only; it is shown only when the row `uom` differs from `stock_uom`. `uom` is a link to UOM; it is mandatory. `conversion_factor` is a decimal number; it is mandatory, kept to 9 decimal places; it is shown only when the row `uom` differs from `stock_uom`.

**Evidence** [purchase_order_item.json L121–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.json#L121-L269) `<module>`; [purchase_order_item.py L9–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.py#L9-L98) `<module>`

---

<a id="e-buy-127"></a>

### E-BUY-127 · Purchase Order Item fields from price_list_rate to base_net_amount

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Order Item · confidence high

The Purchase Order Item definition declares these fields. `price_list_rate` is a money amount in the document currency. `discount_percentage` is a percentage; it is shown only when `price_list_rate` is non-zero. `discount_amount` is a money amount in the document currency; it is shown only when `price_list_rate` is non-zero. `last_purchase_rate` is a money amount in the document currency; it is read-only. `base_price_list_rate` is a money amount in the currency named by `default_currency`; it is read-only. `rate` is a money amount in the document currency. `amount` is a money amount in the document currency; it is read-only. `base_rate` is a money amount in the currency named by `default_currency`; it is mandatory, read-only. `base_amount` is a money amount in the currency named by `default_currency`; it is mandatory, read-only. `pricing_rules` is a long text; it is read-only, hidden. `is_free_item` is a yes/no flag; it is read-only, defaulted to off; it is shown only when `is_free_item` is on. `net_rate` is a money amount in the document currency; it is read-only. `net_amount` is a money amount in the document currency; it is read-only. `base_net_rate` is a money amount in the currency named by `default_currency`; it is read-only. `base_net_amount` is a money amount in the currency named by `default_currency`; it is read-only.

**Evidence** [purchase_order_item.json L274–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.json#L274-L423) `<module>`; [purchase_order_item.json L424–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.json#L424-L425) `<module>`; [purchase_order_item.py L9–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.py#L9-L98) `<module>`

---

<a id="e-buy-128"></a>

### E-BUY-128 · Purchase Order Item fields from weight_per_unit to weight_uom

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Order Item · confidence high

The Purchase Order Item definition declares these fields. `weight_per_unit` is a decimal number; it is read-only. `total_weight` is a decimal number; it is read-only. `weight_uom` is a link to UOM; it is read-only.

**Evidence** [purchase_order_item.json L432–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.json#L432-L456) `<module>`; [purchase_order_item.py L9–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.py#L9-L98) `<module>`

---

<a id="e-buy-129"></a>

### E-BUY-129 · Purchase Order Item fields from warehouse to include_exploded_items

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Order Item · confidence high

The Purchase Order Item definition declares these fields. `warehouse` is a link to Warehouse. `project` is a link to Project. `material_request` is a link to Material Request; it is read-only, left out of copies; it becomes mandatory when `material_request_item` has a value. `material_request_item` is a short text; it is read-only, hidden, left out of copies; it becomes mandatory when `material_request` has a value. `sales_order` is a link to Sales Order; it is left out of copies. `sales_order_item` is a short text; it is read-only, hidden, left out of copies. `supplier_quotation` is a link to Supplier Quotation; it is read-only, left out of copies. `supplier_quotation_item` is a link to Supplier Quotation Item; it is read-only, hidden, left out of copies. `delivered_by_supplier` is a yes/no flag; it is read-only, defaulted to off; it is shown only when `delivered_by_supplier` is on. `blanket_order` is a link to Blanket Order; it is shown only when `against_blanket_order` is on. `blanket_order_rate` is a money amount in the document currency; it is read-only; it is shown only when `against_blanket_order` is on. `item_group` is a link to Item Group; it is read-only, hidden. `brand` is a link to Brand; it is read-only, hidden. `bom` is a link to BOM; it is read-only; it is shown only when the parent document has `is_old_subcontracting_flow` on; it becomes read-only when the parent document has `is_old_subcontracting_flow` off. `include_exploded_items` is a yes/no flag; it is defaulted to off; it is shown only when the parent document has `is_old_subcontracting_flow` on.

**Evidence** [purchase_order_item.json L462–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.json#L462-L611) `<module>`; [purchase_order_item.json L611–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.json#L611-L612) `<module>`; [purchase_order_item.py L9–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.py#L9-L98) `<module>`

---

<a id="e-buy-130"></a>

### E-BUY-130 · Purchase Order Item fields from stock_qty to company_total_stock

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Order Item · confidence high

The Purchase Order Item definition declares these fields. `stock_qty` is a decimal number; it is read-only, left out of copies; it is shown only when the row `uom` differs from `stock_uom`. `received_qty` is a decimal number; it is read-only, left out of copies, not allowed to be negative; it is shown only when `received_qty` is non-zero. `returned_qty` is a decimal number; it is read-only, left out of copies; it is shown only when `returned_qty` is non-zero. `billed_amt` is a money amount in the document currency; it is read-only, left out of copies; it is shown only when `billed_amt` is non-zero. `item_tax_rate` is a code text; it is read-only, hidden. `expense_account` is a link to Account. `cost_center` is a link to Cost Center. `page_break` is a yes/no flag; it is defaulted to off, editable after submission, left out of copies. `item_tax_template` is a link to Item Tax Template. `manufacturer` is a link to Manufacturer. `manufacturer_part_no` is a short text. `against_blanket_order` is a yes/no flag; it is defaulted to off. `is_fixed_asset` is a yes/no flag; it is read-only, defaulted to off, filled from field `is_fixed_asset` of the record linked in `item_code`; it is shown only when `is_fixed_asset` is on. `stock_uom_rate` is a money amount in the document currency; it is read-only, left out of copies; it is shown only when the row `uom` differs from `stock_uom`. `actual_qty` is a decimal number; it is read-only, editable after submission. `company_total_stock` is a decimal number; it is read-only, editable after submission, left out of copies.

**Evidence** [purchase_order_item.json L618–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.json#L618-L767) `<module>`; [purchase_order_item.json L768–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.json#L768-L794) `<module>`; [purchase_order_item.py L9–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.py#L9-L98) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-131"></a>

### E-BUY-131 · Purchase Order Item fields from margin_type to from_warehouse

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Order Item · confidence high

The Purchase Order Item definition declares these fields. `margin_type` is a selection among Percentage, Amount, or blank; it is shown only when `price_list_rate` is non-zero. `margin_rate_or_amount` is a decimal number; it is shown only when `margin_type` and `price_list_rate` both have values. `rate_with_margin` is a money amount in the document currency; it is read-only; it is shown only when `margin_type`, `price_list_rate` and `margin_rate_or_amount` all have values. `base_rate_with_margin` is a money amount in the currency named by `default_currency`; it is read-only; it is shown only when `margin_type`, `price_list_rate` and `margin_rate_or_amount` all have values. `production_plan` is a link to Production Plan; it is read-only, left out of copies. `production_plan_item` is a short text; it is read-only, hidden, left out of copies. `production_plan_sub_assembly_item` is a short text; it is read-only, hidden, left out of copies. `product_bundle` is a link to Product Bundle; it is read-only. `sales_order_packed_item` is a short text; it is left out of copies. `fg_item` is a link to Item; it is shown only when the parent has `is_subcontracted` on and `is_old_subcontracting_flow` off; it becomes mandatory when the parent has `is_subcontracted` on and `is_old_subcontracting_flow` off. `fg_item_qty` is a decimal number; it is defaulted to 1; it is shown only when the parent has `is_subcontracted` on and `is_old_subcontracting_flow` off; it becomes mandatory when the parent has `is_subcontracted` on and `is_old_subcontracting_flow` off. `from_warehouse` is a link to Warehouse; it is not restricted by user permissions; it is shown only when the parent has `is_internal_supplier` on.

**Evidence** [purchase_order_item.json L802–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.json#L802-L902) `<module>`; [purchase_order_item.py L9–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.py#L9-L98) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-132"></a>

### E-BUY-132 · Purchase Order Item fields from wip_composite_asset to subcontracted_qty

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Order Item · confidence high

The Purchase Order Item definition declares these fields. `wip_composite_asset` is a link to Asset. `job_card` is a link to Job Card; it is read-only, left out of copies. `distributed_discount_amount` is a money amount in the document currency. `mapped_additional_discount_amount` is a money amount in the document currency; it is read-only, defaulted to 0, kept to 9 decimal places. `subcontracted_qty` is a decimal number; it is read-only, defaulted to 0, editable after submission, left out of copies, not allowed to be negative; it is shown only when the parent has `is_subcontracted` on and `is_old_subcontracting_flow` off.

**Evidence** [purchase_order_item.json L913–966](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.json#L913-L966) `<module>`; [purchase_order_item.py L9–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.py#L9-L98) `<module>`

---

<a id="e-buy-133"></a>

### E-BUY-133 · Purchase Order Item document behaviour and naming

`naming` · trigger `called-by:frappe.new_doc` · applies to Purchase Order Item · confidence high

Purchase Order Item is a child table that exists only as rows of a parent document. Row names are random hashes. Link searches also use `item_name`. Changes are tracked as versions. It offers a quick entry form. It is editable directly in a grid. Bulk editing is allowed.

**Evidence** [purchase_order_item.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.json#L1-L10) `<module>`; [purchase_order_item.json L967–987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.json#L967-L987) `<module>`; [purchase_order_item.py L9–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.py#L9-L98) `<module>`

---

<a id="e-buy-134"></a>

### E-BUY-134 · Purchase Order Item Supplied fields from main_item_code to total_supplied_qty

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Order Item Supplied · confidence high

The Purchase Order Item Supplied definition declares these fields. `main_item_code` is a link to Item; it is read-only. `rm_item_code` is a link to Item; it is read-only. `required_qty` is a decimal number; it is read-only. `rate` is a money amount in the currency named by `default_currency`. `amount` is a money amount in the currency named by `default_currency`; it is read-only. `bom_detail_no` is a short text; it is read-only. `reference_name` is a short text; it is read-only. `conversion_factor` is a decimal number; it is read-only, hidden. `stock_uom` is a link to UOM; it is read-only. `reserve_warehouse` is a link to Warehouse. `supplied_qty` is a decimal number; it is read-only, left out of copies. `consumed_qty` is a decimal number; it is read-only, left out of copies. `returned_qty` is a decimal number; it is read-only, left out of copies. `total_supplied_qty` is a decimal number; it is read-only, hidden, left out of copies.

**Evidence** [purchase_order_item_supplied.json L30–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item_supplied/purchase_order_item_supplied.json#L30-L176) `<module>`; [purchase_order_item_supplied.py L8–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item_supplied/purchase_order_item_supplied.py#L8-L34) `<module>`

---

<a id="e-buy-135"></a>

### E-BUY-135 · Purchase Order Item Supplied document behaviour and naming

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Order Item Supplied · confidence high

Purchase Order Item Supplied is a child table that exists only as rows of a parent document. The definition sets no naming rule of its own. It is editable directly in a grid. The form toolbar is hidden.

**Evidence** [purchase_order_item_supplied.json L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item_supplied/purchase_order_item_supplied.json#L1-L7) `<module>`; [purchase_order_item_supplied.json L181–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item_supplied/purchase_order_item_supplied.json#L181-L195) `<module>`; [purchase_order_item_supplied.py L8–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item_supplied/purchase_order_item_supplied.py#L8-L34) `<module>`

---

<a id="e-buy-136"></a>

### E-BUY-136 · Purchase Receipt Item Supplied fields from main_item_code to purchase_order

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Receipt Item Supplied · confidence high

The Purchase Receipt Item Supplied definition declares these fields. `main_item_code` is a link to Item; it is read-only. `rm_item_code` is a link to Item; it is read-only. `description` is a formatted text; it is read-only. `batch_no` is a link to Batch; it is left out of copies. `serial_no` is a long text; it is left out of copies. `required_qty` is a decimal number; it is read-only. `consumed_qty` is a decimal number; it is mandatory. `stock_uom` is a link to UOM; it is read-only. `rate` is a money amount in the currency named by `default_currency`; it is read-only. `amount` is a money amount in the currency named by `default_currency`; it is read-only. `conversion_factor` is a decimal number; it is read-only, hidden, kept to 9 decimal places. `current_stock` is a decimal number; it is read-only. `reference_name` is a short text; it is read-only, hidden. `bom_detail_no` is a short text; it is read-only, hidden. `item_name` is a short text; it is read-only. `purchase_order` is a link to Purchase Order; it is read-only, hidden, left out of copies.

**Evidence** [purchase_receipt_item_supplied.json L33–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_receipt_item_supplied/purchase_receipt_item_supplied.json#L33-L182) `<module>`; [purchase_receipt_item_supplied.json L183–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_receipt_item_supplied/purchase_receipt_item_supplied.json#L183-L205) `<module>`; [purchase_receipt_item_supplied.py L8–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_receipt_item_supplied/purchase_receipt_item_supplied.py#L8-L36) `<module>`

---

<a id="e-buy-137"></a>

### E-BUY-137 · Purchase Receipt Item Supplied document behaviour and naming

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Receipt Item Supplied · confidence high

Purchase Receipt Item Supplied is a child table that exists only as rows of a parent document. The definition sets no naming rule of its own. Changes are tracked as versions. It is editable directly in a grid.

**Evidence** [purchase_receipt_item_supplied.json L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_receipt_item_supplied/purchase_receipt_item_supplied.json#L1-L7) `<module>`; [purchase_receipt_item_supplied.json L206–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_receipt_item_supplied/purchase_receipt_item_supplied.json#L206-L220) `<module>`; [purchase_receipt_item_supplied.py L8–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_receipt_item_supplied/purchase_receipt_item_supplied.py#L8-L36) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-138"></a>

### E-BUY-138 · Request for Quotation fields from naming_series to preview

`data-model` · trigger `called-by:frappe.new_doc` · applies to Request for Quotation · confidence high

The Request for Quotation definition declares these fields. `naming_series` is a selection among PUR-RFQ-.YYYY.-; it is mandatory, settable only once, left out of copies. `company` is a link to Company; it is mandatory, prefilled with the last selected value. `vendor` is a link to Supplier; it is read-only, hidden, left out of copies. `transaction_date` is a date; it is mandatory, defaulted to Today. `suppliers` is a child table of Request for Quotation Supplier rows; it is mandatory. `items` is a child table of Request for Quotation Item rows; it is mandatory. Which of the email fields are shown only when a supplier is marked for email is stated in [E-BUY-433](/kb/rules/e-buy-4/#e-buy-433). `email_template` is a link to Email Template. `message_for_supplier` is a formatted text; it is defaulted to Please supply the specified items at the best possible rates, editable after submission; it is shown only when `use_html` is off; it becomes mandatory when `use_html` is off. `tc_name` is a link to Terms and Conditions. `terms` is a formatted text. `select_print_heading` is a link to Print Heading; it is editable after submission, left out of copies. `letter_head` is a link to Letter Head; it is editable after submission. `opportunity` is a link to Opportunity; it is read-only. `status` is a selection among Draft, Submitted, Cancelled, or blank; it is mandatory, read-only, left out of copies. `amended_from` is a link to Request for Quotation; it is read-only, left out of copies. `preview` is an action button; it is shown only while the document is a draft (hidden once submitted or cancelled).

**Evidence** [request_for_quotation.json L56–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.json#L56-L205) `<module>`; [request_for_quotation.json L206–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.json#L206-L265) `<module>`; [request_for_quotation.py L33–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L33-L78) `<module>`

---

<a id="e-buy-139"></a>

### E-BUY-139 · Request for Quotation fields from schedule_date to title

`data-model` · trigger `called-by:frappe.new_doc` · applies to Request for Quotation · confidence high

The Request for Quotation definition declares these fields. Section visibility of these fields is stated in [E-BUY-433](/kb/rules/e-buy-4/#e-buy-433). `schedule_date` is a date. `incoterm` is a link to Incoterm. `named_place` is a short text; it is shown only when `incoterm` has a value. `html_llwp` is a display-only area; it is read-only. `send_attached_files` is a yes/no flag; it is defaulted to on. `send_document_print` is a yes/no flag; it is defaulted to off. `billing_address` is a link to Address. `billing_address_display` is a formatted text; it is read-only. `has_unit_price_items` is a yes/no flag; it is hidden, defaulted to off, left out of copies. `subject` is a short text; it is mandatory, defaulted to Request for Quotation, never null. `mfs_html` is a code text; it is editable after submission; it is shown only when `use_html` is on; it becomes mandatory when `use_html` is on. `use_html` is a yes/no flag; it is hidden, defaulted to off. `shipping_address` is a link to Address. `shipping_address_display` is a formatted text; it is read-only. `title` is a short text; it is editable after submission, left out of copies.

**Evidence** [request_for_quotation.json L266–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.json#L266-L385) `<module>`; [request_for_quotation.py L33–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L33-L78) `<module>`

---

<a id="e-buy-140"></a>

### E-BUY-140 · Request for Quotation document behaviour and naming

`naming` · trigger `called-by:frappe.new_doc` · applies to Request for Quotation · confidence high

Request for Quotation is a standalone document type. It is submittable, so records move from draft to submitted and can then be cancelled. Record names are generated from the series chosen in `naming_series`, unless the controller overrides naming. Its title is taken from `company`. Link searches also use `status`, `transaction_date`. Records may be bulk imported. Lists are sorted by `creation` descending by default.

**Evidence** [request_for_quotation.json L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.json#L1-L11) `<module>`; [request_for_quotation.json L386–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.json#L386-L464) `<module>`; [request_for_quotation.py L33–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L33-L78) `<module>`

---

<a id="e-buy-141"></a>

### E-BUY-141 · Request for Quotation role permissions

`permission` · trigger `called-by:check_permission` · applies to Request for Quotation · confidence high

The Request for Quotation definition grants these rights. At document level, Manufacturing Manager, Purchase Manager each have read, write, create, delete, submit, cancel, amend, report, print, email, share; Purchase User has read, write, create, amend, report, print, email, share; Stock User has read, report, print, email. At field permission level 1, Purchase Manager has read, write; All has read. Roles not listed get no rights from the definition.

**Evidence** [request_for_quotation.json L398–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.json#L398-L456) `<module>`; [request_for_quotation.py L33–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L33-L78) `<module>`

---

<a id="e-buy-142"></a>

### E-BUY-142 · Request for Quotation Item fields from item_code to page_break

`data-model` · trigger `called-by:frappe.new_doc` · applies to Request for Quotation Item · confidence high

The Request for Quotation Item definition declares these fields. `item_code` is a link to Item; it is mandatory. `supplier_part_no` is a short text; it is read-only, hidden, left out of copies. `item_name` is a short text. `description` is a formatted text. `image` is a file attachment; it is hidden, filled from field `image` of the record linked in `item_code`. `image_view` is an image display of the file in `image`. `qty` is a decimal number; it is mandatory. `schedule_date` is a date; it is mandatory, defaulted to Today. `uom` is a link to UOM; it is mandatory. `warehouse` is a link to Warehouse. `project_name` is a link to Project. `material_request` is a link to Material Request; it is read-only. `material_request_item` is a short text; it is hidden. `brand` is a link to Brand; it is read-only. `item_group` is a link to Item Group; it is read-only. `page_break` is a yes/no flag; it is defaulted to off, editable after submission, left out of copies.

**Evidence** [request_for_quotation_item.json L42–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation_item/request_for_quotation_item.json#L42-L191) `<module>`; [request_for_quotation_item.json L192–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation_item/request_for_quotation_item.json#L192-L221) `<module>`; [request_for_quotation_item.py L8–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation_item/request_for_quotation_item.py#L8-L38) `<module>`

---

<a id="e-buy-143"></a>

### E-BUY-143 · Request for Quotation Item fields from stock_uom to cost_center

`data-model` · trigger `called-by:frappe.new_doc` · applies to Request for Quotation Item · confidence high

The Request for Quotation Item definition declares these fields. `stock_uom` is a link to UOM; it is mandatory, read-only. `conversion_factor` is a decimal number; it is mandatory, read-only, kept to 9 decimal places. `stock_qty` is a decimal number; it is read-only, left out of copies. `cost_center` is a link to Cost Center.

**Evidence** [request_for_quotation_item.json L232–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation_item/request_for_quotation_item.json#L232-L270) `<module>`; [request_for_quotation_item.py L8–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation_item/request_for_quotation_item.py#L8-L38) `<module>`

---

<a id="e-buy-144"></a>

### E-BUY-144 · Request for Quotation Item document behaviour and naming

`naming` · trigger `called-by:frappe.new_doc` · applies to Request for Quotation Item · confidence high

Request for Quotation Item is a child table that exists only as rows of a parent document. Row names are random hashes. Changes are tracked as versions. It is editable directly in a grid. Bulk editing is allowed.

**Evidence** [request_for_quotation_item.json L1–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation_item/request_for_quotation_item.json#L1-L9) `<module>`; [request_for_quotation_item.json L275–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation_item/request_for_quotation_item.json#L275-L291) `<module>`; [request_for_quotation_item.py L8–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation_item/request_for_quotation_item.py#L8-L38) `<module>`

---

<a id="e-buy-145"></a>

### E-BUY-145 · Request for Quotation Supplier fields from send_email to email_id

`data-model` · trigger `called-by:frappe.new_doc` · applies to Request for Quotation Supplier · confidence high

The Request for Quotation Supplier definition declares these fields. `send_email` is a yes/no flag; it is defaulted to on, editable after submission. `email_sent` is a yes/no flag; it is read-only, defaulted to off, editable after submission, left out of copies; it is shown only when the parent is submitted or cancelled (`docstatus` of 1 or more). `supplier` is a link to Supplier; it is mandatory; only Supplier records that are not disabled can be picked. `contact` is a link to Contact; it is editable after submission, left out of copies. `quote_status` is a selection among Pending, Received; it is read-only, editable after submission; it is shown only when the parent is submitted or cancelled (`docstatus` of 1 or more). `supplier_name` is a display-only value; it is filled from field `supplier_name` of the record linked in `supplier`. `email_id` is a short text; it is filled from field `email_id` of the record linked in `contact`, left out of copies.

**Evidence** [request_for_quotation_supplier.json L18–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation_supplier/request_for_quotation_supplier.json#L18-L86) `<module>`; [request_for_quotation_supplier.py L8–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation_supplier/request_for_quotation_supplier.py#L8-L27) `<module>`

---

<a id="e-buy-146"></a>

### E-BUY-146 · Request for Quotation Supplier document behaviour and naming

`data-model` · trigger `called-by:frappe.new_doc` · applies to Request for Quotation Supplier · confidence high

Request for Quotation Supplier is a child table that exists only as rows of a parent document. The definition sets no naming rule of its own. Changes are tracked as versions. It is editable directly in a grid.

**Evidence** [request_for_quotation_supplier.json L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation_supplier/request_for_quotation_supplier.json#L1-L7) `<module>`; [request_for_quotation_supplier.json L87–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation_supplier/request_for_quotation_supplier.json#L87-L102) `<module>`; [request_for_quotation_supplier.py L8–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation_supplier/request_for_quotation_supplier.py#L8-L27) `<module>`

---

<a id="e-buy-147"></a>

### E-BUY-147 · Supplier fields from overview_html to overview_html

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier · confidence high

The Supplier definition declares these fields. When the field is visible is stated in [E-BUY-432](/kb/rules/e-buy-4/#e-buy-432). `overview_html` is a display-only area.

**Evidence** [supplier.json L98–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L98-L108) `<module>`; [supplier.py L29–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L29-L92) `<module>`

---

<a id="e-buy-148"></a>

### E-BUY-148 · Supplier fields from naming_series to prevent_pos

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier · confidence high

The Supplier definition declares these fields. `naming_series` is a selection among SUP-.YYYY.-; it is settable only once, left out of copies. `supplier_name` is a short text; it is mandatory, left out of copies. `alias` is a short text; it is unique across records, left out of copies. `country` is a link to Country. `default_bank_account` is a link to Bank Account. `tax_id` is a short text. `tax_category` is a link to Tax Category. `tax_withholding_category` is a link to Tax Withholding Category. `is_transporter` is a yes/no flag; it is defaulted to off. `is_internal_supplier` is a yes/no flag; it is defaulted to off. `represents_company` is a link to Company; it is not restricted by user permissions; it is shown only when `is_internal_supplier` is on. `image` is an image attachment; it is hidden, left out of copies. `supplier_group` is a link to Supplier Group; only Supplier Group records that are not groups can be picked. `supplier_type` is a selection among Company, Individual, Partnership; it is mandatory, defaulted to Company. `language` is a link to Language. `disabled` is a yes/no flag; it is defaulted to off. `warn_rfqs` is a yes/no flag; it is read-only, hidden, defaulted to off. `warn_pos` is a yes/no flag; it is read-only, hidden, defaulted to off. `prevent_rfqs` is a yes/no flag; it is read-only, hidden, defaulted to off. `prevent_pos` is a yes/no flag; it is read-only, hidden, defaulted to off.

**Evidence** [supplier.json L114–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L114-L263) `<module>`; [supplier.json L264–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L264-L282) `<module>`; [supplier.py L29–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L29-L92) `<module>`

---

<a id="e-buy-149"></a>

### E-BUY-149 · Supplier fields from companies to release_date

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier · confidence high

The Supplier definition declares these fields. `companies` is a child table of Allowed To Transact With rows; it is shown only when `represents_company` has a value. `default_currency` is a link to Currency; it is left out of copies, not restricted by user permissions. `default_price_list` is a link to Price List; it is not restricted by user permissions. `payment_terms` is a link to Payment Terms Template. `on_hold` is a yes/no flag; it is defaulted to off. `hold_type` is a selection among All, Invoices, Payments; it is defaulted to All; it is shown only when `on_hold` is on. `release_date` is a date; it is shown only when `on_hold` is on.

**Evidence** [supplier.json L283–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L283-L341) `<module>`; [supplier.py L29–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L29-L92) `<module>`

---

<a id="e-buy-150"></a>

### E-BUY-150 · Supplier fields from address_html to party_specific_items_html

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier · confidence high

The Supplier definition declares these fields. Which of these fields are hidden or shown only after saving is stated in [E-BUY-432](/kb/rules/e-buy-4/#e-buy-432). `address_html` is a display-only area; it is read-only. `contact_html` is a display-only area; it is read-only. `accounts` is a child table of Party Account rows. `website` is a short text. `supplier_details` is a long text. `is_frozen` is a yes/no flag; it is defaulted to off. `allow_purchase_invoice_creation_without_purchase_order` is a yes/no flag; it is defaulted to off. `allow_purchase_invoice_creation_without_purchase_receipt` is a yes/no flag; it is defaulted to off. `supplier_primary_contact` is a link to Contact; it is left out of copies. `mobile_no` is a display-only value; it is hidden, filled from field `mobile_no` of the record linked in `supplier_primary_contact`, left out of copies. `email_id` is a display-only value; it is hidden, filled from field `email_id` of the record linked in `supplier_primary_contact`, left out of copies. `primary_address` is a formatted text; it is read-only, hidden, left out of copies. `supplier_primary_address` is a link to Address; it is left out of copies. `frequently_bought_html` is a display-only area. `party_specific_items_html` is a display-only area.

**Evidence** [supplier.json L342–491](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L342-L491) `<module>`; [supplier.json L491–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L491-L492) `<module>`; [supplier.py L29–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L29-L92) `<module>`

---

<a id="e-buy-151"></a>

### E-BUY-151 · Supplier fields from restrict_to_companies to gender

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier · confidence high

The Supplier definition declares these fields. `restrict_to_companies` is a yes/no flag; it is defaulted to off, at permission level 1. `allowed_companies` is a multiple selection stored as Company Restriction rows; it is at permission level 1; it is shown only when `restrict_to_companies` is on; it becomes mandatory when `restrict_to_companies` is on. `portal_users` is a child table of Portal User rows. `customer_numbers` is a child table of Customer Number At Supplier rows. `tax_withholding_group` is a link to Tax Withholding Group. `gender` is a link to Gender; it is shown only when `supplier_type` is Individual.

**Evidence** [supplier.json L504–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L504-L605) `<module>`; [supplier.py L29–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L29-L92) `<module>`

---

<a id="e-buy-152"></a>

### E-BUY-152 · Supplier document behaviour and naming

`naming` · trigger `called-by:frappe.new_doc` · applies to Supplier · confidence high

Supplier is a standalone document type. It is not submittable. Record names are generated from the series chosen in `naming_series`, unless the controller overrides naming. Its title is taken from `supplier_name`. Link searches also use `supplier_group`, `alias`. Its image comes from `image`. Changes are tracked as versions. Records may be renamed. Records may be bulk imported. It offers a quick entry form. Calendar events appear in its timeline. The record page links Party Specific Item records whose `party` points to it, grouped under Allowed Items. Lists are sorted by `creation` ascending by default.

**Evidence** [supplier.json L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L1-L13) `<module>`; [supplier.json L638–747](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L638-L747) `<module>`; [supplier.py L29–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L29-L92) `<module>`

---

<a id="e-buy-153"></a>

### E-BUY-153 · Supplier role permissions

`permission` · trigger `called-by:check_permission` · applies to Supplier · confidence high

The Supplier definition grants these rights. At document level, Purchase User, Stock Manager, Accounts Manager each have read, report, print, email; Purchase Manager has read, write, report, print, email; Purchase Master Manager has read, write, create, delete, report, import, export, print, email, share; Stock User, Accounts User each have read; Delivery Manager, Delivery User, Maintenance User, Quality Manager, Sales Master Manager, Website Manager each have select. At field permission level 1, Purchase Master Manager has read, write. Roles not listed get no rights from the definition. The level-restricted fields are `company_restrictions_section`, `restrict_to_companies`, `allowed_companies`.

**Evidence** [supplier.json L656–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L656-L737) `<module>`; [supplier.json L498–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L498-L503) `<module>`; [supplier.json L504–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L504-L511) `<module>`; [supplier.json L512–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L512-L520) `<module>`; [supplier.py L29–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L29-L92) `<module>`

---

<a id="e-buy-154"></a>

### E-BUY-154 · Supplier Quotation fields from title to contact_email

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Quotation · confidence high

The Supplier Quotation definition declares these fields. `title` is a short text; it is editable after submission, left out of copies. `naming_series` is a selection among PUR-SQTN-.YYYY.-; it is mandatory, settable only once, left out of copies. `supplier` is a link to Supplier; it is mandatory. `supplier_name` is a short text; it is read-only, filled from field `supplier_name` of the record linked in `supplier`. `transaction_date` is a date; it is mandatory, defaulted to Today. `amended_from` is a link to Supplier Quotation; it is read-only, hidden, left out of copies, not restricted by user permissions. `company` is a link to Company; it is mandatory, prefilled with the last selected value. `supplier_address` is a link to Address. `contact_person` is a link to Contact. `address_display` is a formatted text; it is read-only. `contact_display` is a long text; it is read-only. `contact_mobile` is a long text; it is read-only. `contact_email` is a short text in Email format; it is read-only.

**Evidence** [supplier_quotation.json L132–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.json#L132-L259) `<module>`; [supplier_quotation.py L22–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L22-L115) `<module>`

---

<a id="e-buy-155"></a>

### E-BUY-155 · Supplier Quotation fields from currency to shipping_rule

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Quotation · confidence high

The Supplier Quotation definition declares these fields. `currency` is a link to Currency; it is mandatory. `conversion_rate` is a decimal number; it is mandatory, kept to 9 decimal places. `buying_price_list` is a link to Price List. `price_list_currency` is a link to Currency; it is read-only; it is shown only when `buying_price_list` has a value. `plc_conversion_rate` is a decimal number; it is kept to 9 decimal places; it is shown only when `buying_price_list` has a value. `ignore_pricing_rule` is a yes/no flag; it is defaulted to off, left out of copies, at permission level 1. `items` is a child table of Supplier Quotation Item rows; it is mandatory. `pricing_rules` is a child table of Pricing Rule Detail rows; it is read-only. `total_qty` is a decimal number; it is read-only. `base_total` is a money amount in the currency named by `default_currency`; it is read-only. `base_net_total` is a money amount in the currency named by `default_currency`; it is read-only, left out of copies. `total` is a money amount in the document currency; it is read-only. `net_total` is a money amount in the document currency; it is read-only. `total_net_weight` is a decimal number; it is read-only. `tax_category` is a link to Tax Category. `shipping_rule` is a link to Shipping Rule.

**Evidence** [supplier_quotation.json L268–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.json#L268-L417) `<module>`; [supplier_quotation.json L418–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.json#L418-L437) `<module>`; [supplier_quotation.py L22–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L22-L115) `<module>`

---

<a id="e-buy-156"></a>

### E-BUY-156 · Supplier Quotation fields from taxes_and_charges to discount_amount

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Quotation · confidence high

The Supplier Quotation definition declares these fields. `taxes_and_charges` is a link to Purchase Taxes and Charges Template; it is left out of copies. `taxes` is a child table of Purchase Taxes and Charges rows. `other_charges_calculation` is a formatted text; it is read-only, left out of copies. `base_taxes_and_charges_added` is a money amount in the currency named by `default_currency`; it is read-only. `base_taxes_and_charges_deducted` is a money amount in the currency named by `default_currency`; it is read-only. `base_total_taxes_and_charges` is a money amount in the currency named by `default_currency`; it is read-only, left out of copies. `taxes_and_charges_added` is a money amount in the document currency; it is read-only. `taxes_and_charges_deducted` is a money amount in the document currency; it is read-only. `total_taxes_and_charges` is a money amount in the document currency; it is read-only. `apply_discount_on` is a selection among Grand Total, Net Total, or blank; it is defaulted to Grand Total. `base_discount_amount` is a money amount in the currency named by `default_currency`; it is read-only. `additional_discount_percentage` is a decimal number. `discount_amount` is a money amount in the document currency.

**Evidence** [supplier_quotation.json L443–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.json#L443-L583) `<module>`; [supplier_quotation.py L22–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L22-L115) `<module>`

---

<a id="e-buy-157"></a>

### E-BUY-157 · Supplier Quotation fields from base_grand_total to terms

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Quotation · confidence high

The Supplier Quotation definition declares these fields. `base_grand_total` is a money amount in the currency named by `default_currency`; it is read-only, left out of copies. `base_rounding_adjustment` is a money amount in the currency named by `default_currency`; it is read-only, left out of copies; it is shown only when `disable_rounded_total` is off. `base_in_words` is a short text; it is read-only, limited to 240 characters. `base_rounded_total` is a money amount in the currency named by `default_currency`; it is read-only. `grand_total` is a money amount in the document currency; it is read-only. `rounding_adjustment` is a money amount in the document currency; it is read-only, left out of copies; it is shown only when `disable_rounded_total` is off. `rounded_total` is a money amount in the document currency; it is read-only. `in_words` is a short text; it is read-only, limited to 240 characters. `disable_rounded_total` is a yes/no flag; it is defaulted to off. `tc_name` is a link to Terms and Conditions. `terms` is a formatted text.

**Evidence** [supplier_quotation.json L589–693](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.json#L589-L693) `<module>`; [supplier_quotation.py L22–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L22-L115) `<module>`

---

<a id="e-buy-158"></a>

### E-BUY-158 · Supplier Quotation fields from select_print_heading to shipping_address_display

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Quotation · confidence high

The Supplier Quotation definition declares these fields. `select_print_heading` is a link to Print Heading; it is editable after submission, left out of copies. `group_same_items` is a yes/no flag; it is defaulted to off, editable after submission. `letter_head` is a link to Letter Head; it is editable after submission. `language` is a short text; it is read-only. `auto_repeat` is a link to Auto Repeat; it is read-only, left out of copies. `update_auto_repeat_reference` is an action button; it is editable after submission; it is shown only when `auto_repeat` has a value. `status` is a selection among Draft, Submitted, Partially Ordered, Ordered, Stopped, Cancelled, Expired, or blank; it is mandatory, read-only, left out of copies. `is_subcontracted` is a yes/no flag; it is defaulted to off. `opportunity` is a link to Opportunity; it is read-only, left out of copies. `valid_till` is a date. `quotation_number` is a short text. `incoterm` is a link to Incoterm. `named_place` is a short text; it is shown only when `incoterm` has a value. `shipping_address` is a link to Address. `shipping_address_display` is a formatted text; it is read-only.

**Evidence** [supplier_quotation.json L700–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.json#L700-L849) `<module>`; [supplier_quotation.json L850–871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.json#L850-L871) `<module>`; [supplier_quotation.py L22–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L22-L115) `<module>`

---

<a id="e-buy-159"></a>

### E-BUY-159 · Supplier Quotation fields from billing_address to item_wise_tax_details

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Quotation · confidence high

The Supplier Quotation definition declares these fields. `billing_address` is a link to Address. `billing_address_display` is a formatted text; it is read-only. `cost_center` is a link to Cost Center. `project` is a link to Project. `has_unit_price_items` is a yes/no flag; it is hidden, defaulted to off, left out of copies. `item_wise_tax_details` is a child table of Item Wise Tax Detail rows; it is hidden, left out of copies.

**Evidence** [supplier_quotation.json L887–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.json#L887-L940) `<module>`; [supplier_quotation.py L22–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L22-L115) `<module>`

---

<a id="e-buy-160"></a>

### E-BUY-160 · Supplier Quotation document behaviour and naming

`naming` · trigger `called-by:frappe.new_doc` · applies to Supplier Quotation · confidence high

Supplier Quotation is a standalone document type. It is submittable, so records move from draft to submitted and can then be cancelled. Record names are generated from the series chosen in `naming_series`, unless the controller overrides naming. Its title is taken from `supplier_name`. Link searches also use `status`, `transaction_date`, `supplier`, `grand_total`. Its activity is also linked to the record in `supplier`. Records may be bulk imported. It can be set to repeat automatically. An upload-first entry flow is enabled. Lists are sorted by `creation` descending by default.

**Evidence** [supplier_quotation.json L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.json#L1-L13) `<module>`; [supplier_quotation.json L946–1030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.json#L946-L1030) `<module>`; [supplier_quotation.py L22–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L22-L115) `<module>`

---

<a id="e-buy-161"></a>

### E-BUY-161 · Supplier Quotation role permissions

`permission` · trigger `called-by:check_permission` · applies to Supplier Quotation · confidence high

The Supplier Quotation definition grants these rights. At document level, Manufacturing Manager, Purchase Manager each have read, write, create, delete, submit, cancel, amend, report, print, email, share; Purchase User has read, write, create, submit, amend, report, print, email, share; Stock User has read, report, print, email; Maintenance Manager, Maintenance User each have select. At field permission level 1, Purchase Manager has read, write. Roles not listed get no rights from the definition. The level-restricted fields are `ignore_pricing_rule`.

**Evidence** [supplier_quotation.json L959–1021](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.json#L959-L1021) `<module>`; [supplier_quotation.json L318–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.json#L318-L326) `<module>`; [supplier_quotation.py L22–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L22-L115) `<module>`

---

<a id="e-buy-162"></a>

### E-BUY-162 · Supplier Quotation Item fields from item_code to image_view

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Quotation Item · confidence high

The Supplier Quotation Item definition declares these fields. `item_code` is a link to Item; it is mandatory. `supplier_part_no` is a short text; it is read-only, hidden. `item_name` is a short text. `lead_time_days` is a whole number. `description` is a formatted text. `image` is a file attachment; it is hidden. `image_view` is an image display of the file in `image`.

**Evidence** [supplier_quotation_item.json L85–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation_item/supplier_quotation_item.json#L85-L155) `<module>`; [supplier_quotation_item.py L8–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation_item/supplier_quotation_item.py#L8-L71) `<module>`

---

<a id="e-buy-163"></a>

### E-BUY-163 · Supplier Quotation Item fields from qty to pricing_rules

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Quotation Item · confidence high

The Supplier Quotation Item definition declares these fields. `qty` is a decimal number; it is mandatory. `stock_uom` is a link to UOM; it is mandatory, read-only. `price_list_rate` is a money amount in the document currency. `discount_percentage` is a percentage; it is shown only when `price_list_rate` is non-zero. `discount_amount` is a money amount in the document currency; it is shown only when `price_list_rate` is non-zero. `uom` is a link to UOM; it is mandatory. `conversion_factor` is a decimal number; it is mandatory, read-only, kept to 9 decimal places. `stock_qty` is a decimal number; it is read-only, left out of copies. `ordered_qty` is a decimal number; it is mandatory, read-only, hidden, defaulted to 0, left out of copies, not allowed to be negative. `base_price_list_rate` is a money amount in the currency named by `default_currency`; it is read-only. `rate` is a money amount in the document currency. `amount` is a money amount in the document currency; it is read-only. `base_rate` is a money amount in the currency named by `default_currency`; it is mandatory, read-only. `base_amount` is a money amount in the currency named by `default_currency`; it is mandatory, read-only. `pricing_rules` is a long text; it is read-only, hidden.

**Evidence** [supplier_quotation_item.json L161–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation_item/supplier_quotation_item.json#L161-L310) `<module>`; [supplier_quotation_item.json L311–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation_item/supplier_quotation_item.json#L311-L314) `<module>`; [supplier_quotation_item.py L8–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation_item/supplier_quotation_item.py#L8-L71) `<module>`

---

<a id="e-buy-164"></a>

### E-BUY-164 · Supplier Quotation Item fields from net_rate to weight_uom

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Quotation Item · confidence high

The Supplier Quotation Item definition declares these fields. `net_rate` is a money amount in the document currency; it is read-only. `net_amount` is a money amount in the document currency; it is read-only. `base_net_rate` is a money amount in the currency named by `default_currency`; it is read-only. `base_net_amount` is a money amount in the currency named by `default_currency`; it is read-only. `weight_per_unit` is a decimal number; it is read-only. `total_weight` is a decimal number; it is read-only. `weight_uom` is a link to UOM; it is read-only.

**Evidence** [supplier_quotation_item.json L319–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation_item/supplier_quotation_item.json#L319-L384) `<module>`; [supplier_quotation_item.py L8–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation_item/supplier_quotation_item.py#L8-L71) `<module>`

---

<a id="e-buy-165"></a>

### E-BUY-165 · Supplier Quotation Item fields from warehouse to manufacturer_part_no

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Quotation Item · confidence high

The Supplier Quotation Item definition declares these fields. `warehouse` is a link to Warehouse. `project` is a link to Project. `prevdoc_doctype` is a short text; it is read-only, hidden, left out of copies. `material_request` is a link to Material Request; it is read-only. `sales_order` is a link to Sales Order; it is read-only. `request_for_quotation` is a link to Request for Quotation; it is read-only, left out of copies. `item_tax_template` is a link to Item Tax Template. `material_request_item` is a short text; it is read-only, hidden. `request_for_quotation_item` is a short text; it is read-only, hidden, left out of copies. `brand` is a link to Brand; it is read-only. `item_group` is a link to Item Group; it is read-only. `item_tax_rate` is a code text; it is read-only, hidden. `page_break` is a yes/no flag; it is defaulted to off, editable after submission, left out of copies. `manufacturer` is a link to Manufacturer. `manufacturer_part_no` is a short text.

**Evidence** [supplier_quotation_item.json L390–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation_item/supplier_quotation_item.json#L390-L539) `<module>`; [supplier_quotation_item.json L540–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation_item/supplier_quotation_item.json#L540-L543) `<module>`; [supplier_quotation_item.py L8–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation_item/supplier_quotation_item.py#L8-L71) `<module>`

---

<a id="e-buy-166"></a>

### E-BUY-166 · Supplier Quotation Item fields from is_free_item to rate_with_margin

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Quotation Item · confidence high

The Supplier Quotation Item definition declares these fields. `is_free_item` is a yes/no flag; it is read-only, defaulted to off; it is shown only when `is_free_item` is on. `expected_delivery_date` is a date; it is editable after submission. `cost_center` is a link to Cost Center. `distributed_discount_amount` is a money amount in the document currency. `mapped_additional_discount_amount` is a money amount in the document currency; it is read-only, defaulted to 0, kept to 9 decimal places. `margin_type` is a selection among Percentage, Amount, or blank; it is shown only when `price_list_rate` is non-zero. `margin_rate_or_amount` is a decimal number; it is shown only when `margin_type` and `price_list_rate` both have values. `rate_with_margin` is a money amount in the document currency; it is read-only; it is shown only when `margin_type`, `price_list_rate` and `margin_rate_or_amount` all have values.

**Evidence** [supplier_quotation_item.json L558–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation_item/supplier_quotation_item.json#L558-L631) `<module>`; [supplier_quotation_item.py L8–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation_item/supplier_quotation_item.py#L8-L71) `<module>`

---

<a id="e-buy-167"></a>

### E-BUY-167 · Supplier Quotation Item document behaviour and naming

`naming` · trigger `called-by:frappe.new_doc` · applies to Supplier Quotation Item · confidence high

Supplier Quotation Item is a child table that exists only as rows of a parent document. Row names are random hashes. Changes are tracked as versions. It is editable directly in a grid. Bulk editing is allowed.

**Evidence** [supplier_quotation_item.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation_item/supplier_quotation_item.json#L1-L10) `<module>`; [supplier_quotation_item.json L636–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation_item/supplier_quotation_item.json#L636-L653) `<module>`; [supplier_quotation_item.py L8–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation_item/supplier_quotation_item.py#L8-L71) `<module>`

---

<a id="e-buy-168"></a>

### E-BUY-168 · Supplier Scorecard fields from supplier to employee

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Scorecard · confidence high

The Supplier Scorecard definition declares these fields. `supplier` is a link to Supplier; it is unique across records. `supplier_score` is a short text; it is read-only. `indicator_color` is a short text; it is hidden. `status` is a short text; it is hidden. `period` is a selection among Per Week, Per Month, Per Year; it is mandatory, defaulted to Per Month. `weighting_function` is a long text; it is mandatory, defaulted to &#123;total_score&#125; * max( 0, min ( 1 , (12 - &#123;period_number&#125;) / 12) ). `standings` is a child table of Supplier Scorecard Scoring Standing rows; it is mandatory. `load_criteria` is an action button. `criteria` is a child table of Supplier Scorecard Scoring Criteria rows; it is mandatory. `warn_rfqs` is a yes/no flag; it is read-only, defaulted to off. `warn_pos` is a yes/no flag; it is read-only, defaulted to off. `prevent_rfqs` is a yes/no flag; it is read-only, defaulted to off. `prevent_pos` is a yes/no flag; it is read-only, defaulted to off. `notify_supplier` is a yes/no flag; it is read-only, hidden, defaulted to off. `notify_employee` is a yes/no flag; it is read-only, hidden, defaulted to off. `employee` is a link to Employee; it is read-only, hidden.

**Evidence** [supplier_scorecard.json L34–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.json#L34-L174) `<module>`; [supplier_scorecard.py L23–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L23-L54) `<module>`

---

<a id="e-buy-169"></a>

### E-BUY-169 · Supplier Scorecard document behaviour and naming

`naming` · trigger `called-by:frappe.new_doc` · applies to Supplier Scorecard · confidence high

Supplier Scorecard is a standalone document type. It is not submittable. A record is named after the value of its `supplier` field, unless the controller overrides naming. It is editable directly in a grid. Lists are sorted by `creation` descending by default.

**Evidence** [supplier_scorecard.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.json#L1-L10) `<module>`; [supplier_scorecard.json L175–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.json#L175-L200) `<module>`; [supplier_scorecard.py L23–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L23-L54) `<module>`

---

<a id="e-buy-170"></a>

### E-BUY-170 · Supplier Scorecard role permissions

`permission` · trigger `called-by:check_permission` · applies to Supplier Scorecard · confidence high

The Supplier Scorecard definition grants these rights. At document level, System Manager has read, write, create, delete, report, export, print, email, share. Roles not listed get no rights from the definition.

**Evidence** [supplier_scorecard.json L183–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.json#L183-L196) `<module>`; [supplier_scorecard.py L23–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L23-L54) `<module>`

---

<a id="e-buy-171"></a>

### E-BUY-171 · Supplier Scorecard Criteria fields from criteria_name to weight

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Scorecard Criteria · confidence high

The Supplier Scorecard Criteria definition declares these fields. `criteria_name` is a short text; it is mandatory, unique across records. `max_score` is a decimal number; it is mandatory, defaulted to 100. `formula` is a long text; it is mandatory. `weight` is a percentage.

**Evidence** [supplier_scorecard_criteria.json L17–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_criteria/supplier_scorecard_criteria.json#L17-L44) `<module>`; [supplier_scorecard_criteria.py L12–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_criteria/supplier_scorecard_criteria.py#L12-L29) `<module>`

---

<a id="e-buy-172"></a>

### E-BUY-172 · Supplier Scorecard Criteria document behaviour and naming

`naming` · trigger `called-by:frappe.new_doc` · applies to Supplier Scorecard Criteria · confidence high

Supplier Scorecard Criteria is a standalone document type. It is not submittable. A record is named after the value of its `criteria_name` field, unless the controller overrides naming. Changes are tracked as versions. Records may be renamed. It offers a quick entry form. It is editable directly in a grid. Lists are sorted by `creation` descending by default.

**Evidence** [supplier_scorecard_criteria.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_criteria/supplier_scorecard_criteria.json#L1-L10) `<module>`; [supplier_scorecard_criteria.json L45–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_criteria/supplier_scorecard_criteria.json#L45-L73) `<module>`; [supplier_scorecard_criteria.py L12–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_criteria/supplier_scorecard_criteria.py#L12-L29) `<module>`

---

<a id="e-buy-173"></a>

### E-BUY-173 · Supplier Scorecard Criteria role permissions

`permission` · trigger `called-by:check_permission` · applies to Supplier Scorecard Criteria · confidence high

The Supplier Scorecard Criteria definition grants these rights. At document level, System Manager has read, write, create, delete, report, export, print, email, share. Roles not listed get no rights from the definition.

**Evidence** [supplier_scorecard_criteria.json L54–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_criteria/supplier_scorecard_criteria.json#L54-L67) `<module>`; [supplier_scorecard_criteria.py L12–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_criteria/supplier_scorecard_criteria.py#L12-L29) `<module>`

---

<a id="e-buy-174"></a>

### E-BUY-174 · Supplier Scorecard Period fields from supplier to amended_from

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Scorecard Period · confidence high

The Supplier Scorecard Period definition declares these fields. `supplier` is a link to Supplier; it is mandatory, read-only, filled from field `supplier` of the record linked in `scorecard`. `naming_series` is a selection among PU-SSP-.YYYY.-; it is mandatory. `total_score` is a percentage; it is read-only. `start_date` is a date; it is mandatory. `end_date` is a date; it is mandatory. `criteria` is a child table of Supplier Scorecard Scoring Criteria rows; it is mandatory. `variables` is a child table of Supplier Scorecard Scoring Variable rows. `scorecard` is a link to Supplier Scorecard; it is mandatory. `amended_from` is a link to Supplier Scorecard Period; it is read-only, left out of copies.

**Evidence** [supplier_scorecard_period.json L23–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.json#L23-L104) `<module>`; [supplier_scorecard_period.py L17–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L17-L42) `<module>`

---

<a id="e-buy-175"></a>

### E-BUY-175 · Supplier Scorecard Period document behaviour and naming

`naming` · trigger `called-by:frappe.new_doc` · applies to Supplier Scorecard Period · confidence high

Supplier Scorecard Period is a standalone document type. It is submittable, so records move from draft to submitted and can then be cancelled. Record names are generated from the series chosen in `naming_series`, unless the controller overrides naming. Users are not offered a manual create action for it. It is editable directly in a grid. Lists are sorted by `creation` descending by default.

**Evidence** [supplier_scorecard_period.json L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.json#L1-L8) `<module>`; [supplier_scorecard_period.json L105–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.json#L105-L134) `<module>`; [supplier_scorecard_period.py L17–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L17-L42) `<module>`

---

<a id="e-buy-176"></a>

### E-BUY-176 · Supplier Scorecard Period role permissions

`permission` · trigger `called-by:check_permission` · applies to Supplier Scorecard Period · confidence high

The Supplier Scorecard Period definition grants these rights. At document level, System Manager has read, write, create, delete, submit, cancel, report, export, print, email, share. Roles not listed get no rights from the definition.

**Evidence** [supplier_scorecard_period.json L115–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.json#L115-L130) `<module>`; [supplier_scorecard_period.py L17–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L17-L42) `<module>`

---

<a id="e-buy-177"></a>

### E-BUY-177 · Supplier Scorecard Scoring Criteria fields from criteria_name to formula

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Scorecard Scoring Criteria · confidence high

The Supplier Scorecard Scoring Criteria definition declares these fields. `criteria_name` is a link to Supplier Scorecard Criteria; it is mandatory. `score` is a percentage; it is read-only, hidden. `weight` is a percentage; it is mandatory. `max_score` is a decimal number; it is read-only, hidden, defaulted to 100. `formula` is a long text; it is read-only, hidden.

**Evidence** [supplier_scorecard_scoring_criteria.json L17–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_scoring_criteria/supplier_scorecard_scoring_criteria.json#L17-L66) `<module>`; [supplier_scorecard_scoring_criteria.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_scoring_criteria/supplier_scorecard_scoring_criteria.py#L8-L25) `<module>`

---

<a id="e-buy-178"></a>

### E-BUY-178 · Supplier Scorecard Scoring Criteria document behaviour and naming

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Scorecard Scoring Criteria · confidence high

Supplier Scorecard Scoring Criteria is a child table that exists only as rows of a parent document. The definition sets no naming rule of its own. Changes are tracked as versions. It offers a quick entry form. It is editable directly in a grid.

**Evidence** [supplier_scorecard_scoring_criteria.json L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_scoring_criteria/supplier_scorecard_scoring_criteria.json#L1-L7) `<module>`; [supplier_scorecard_scoring_criteria.json L67–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_scoring_criteria/supplier_scorecard_scoring_criteria.json#L67-L81) `<module>`; [supplier_scorecard_scoring_criteria.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_scoring_criteria/supplier_scorecard_scoring_criteria.py#L8-L25) `<module>`

---

<a id="e-buy-179"></a>

### E-BUY-179 · Supplier Scorecard Scoring Standing fields from standing_name to employee_link

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Scorecard Scoring Standing · confidence high

The Supplier Scorecard Scoring Standing definition declares these fields. `standing_name` is a link to Supplier Scorecard Standing. `standing_color` is a selection among Blue, Purple, Green, Yellow, Orange, Red. `min_grade` is a percentage. `max_grade` is a percentage. `warn_rfqs` is a yes/no flag; it is defaulted to off. `warn_pos` is a yes/no flag; it is defaulted to off. `prevent_rfqs` is a yes/no flag; it is defaulted to off. `prevent_pos` is a yes/no flag; it is defaulted to off. `notify_supplier` is a yes/no flag; it is hidden, defaulted to off. `notify_employee` is a yes/no flag; it is hidden, defaulted to off. `employee_link` is a link to Employee; it is hidden.

**Evidence** [supplier_scorecard_scoring_standing.json L25–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_scoring_standing/supplier_scorecard_scoring_standing.json#L25-L114) `<module>`; [supplier_scorecard_scoring_standing.py L8–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_scoring_standing/supplier_scorecard_scoring_standing.py#L8-L31) `<module>`

---

<a id="e-buy-180"></a>

### E-BUY-180 · Supplier Scorecard Scoring Standing document behaviour and naming

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Scorecard Scoring Standing · confidence high

Supplier Scorecard Scoring Standing is a child table that exists only as rows of a parent document. The definition sets no naming rule of its own. Changes are tracked as versions. It offers a quick entry form. It is editable directly in a grid.

**Evidence** [supplier_scorecard_scoring_standing.json L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_scoring_standing/supplier_scorecard_scoring_standing.json#L1-L7) `<module>`; [supplier_scorecard_scoring_standing.json L115–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_scoring_standing/supplier_scorecard_scoring_standing.json#L115-L129) `<module>`; [supplier_scorecard_scoring_standing.py L8–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_scoring_standing/supplier_scorecard_scoring_standing.py#L8-L31) `<module>`

---

<a id="e-buy-181"></a>

### E-BUY-181 · Supplier Scorecard Scoring Variable fields from variable_label to path

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Scorecard Scoring Variable · confidence high

The Supplier Scorecard Scoring Variable definition declares these fields. `variable_label` is a link to Supplier Scorecard Variable; it is mandatory, read-only. `description` is a long text; it is read-only. `value` is a decimal number; it is read-only. `param_name` is a short text; it is read-only, hidden. `path` is a short text; it is read-only, hidden.

**Evidence** [supplier_scorecard_scoring_variable.json L15–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_scoring_variable/supplier_scorecard_scoring_variable.json#L15-L52) `<module>`; [supplier_scorecard_scoring_variable.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_scoring_variable/supplier_scorecard_scoring_variable.py#L8-L25) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-182"></a>

### E-BUY-182 · Supplier Scorecard Scoring Variable document behaviour and naming

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Scorecard Scoring Variable · confidence high

Supplier Scorecard Scoring Variable is a child table that exists only as rows of a parent document. The definition sets no naming rule of its own. Changes are tracked as versions. It offers a quick entry form. It is editable directly in a grid.

**Evidence** [supplier_scorecard_scoring_variable.json L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_scoring_variable/supplier_scorecard_scoring_variable.json#L1-L7) `<module>`; [supplier_scorecard_scoring_variable.json L53–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_scoring_variable/supplier_scorecard_scoring_variable.json#L53-L67) `<module>`; [supplier_scorecard_scoring_variable.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_scoring_variable/supplier_scorecard_scoring_variable.py#L8-L25) `<module>`

---

<a id="e-buy-183"></a>

### E-BUY-183 · Supplier Scorecard Standing fields from standing_name to employee_link

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Scorecard Standing · confidence high

The Supplier Scorecard Standing definition declares these fields. `standing_name` is a short text; it is unique across records. `standing_color` is a selection among Blue, Purple, Green, Yellow, Orange, Red. `min_grade` is a percentage. `max_grade` is a percentage. `warn_rfqs` is a yes/no flag; it is defaulted to off. `warn_pos` is a yes/no flag; it is defaulted to off. `prevent_rfqs` is a yes/no flag; it is defaulted to off. `prevent_pos` is a yes/no flag; it is defaulted to off. `notify_supplier` is a yes/no flag; it is hidden, defaulted to off. `notify_employee` is a yes/no flag; it is hidden, defaulted to off. `employee_link` is a link to Employee; it is hidden.

**Evidence** [supplier_scorecard_standing.json L24–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_standing/supplier_scorecard_standing.json#L24-L94) `<module>`; [supplier_scorecard_standing.py L9–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_standing/supplier_scorecard_standing.py#L9-L29) `<module>`

---

<a id="e-buy-184"></a>

### E-BUY-184 · Supplier Scorecard Standing document behaviour and naming

`naming` · trigger `called-by:frappe.new_doc` · applies to Supplier Scorecard Standing · confidence high

Supplier Scorecard Standing is a standalone document type. It is not submittable. A record is named after the value of its `standing_name` field, unless the controller overrides naming. It is editable directly in a grid. Lists are sorted by `creation` descending by default.

**Evidence** [supplier_scorecard_standing.json L1–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_standing/supplier_scorecard_standing.json#L1-L9) `<module>`; [supplier_scorecard_standing.json L95–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_standing/supplier_scorecard_standing.json#L95-L120) `<module>`; [supplier_scorecard_standing.py L9–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_standing/supplier_scorecard_standing.py#L9-L29) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-185"></a>

### E-BUY-185 · Supplier Scorecard Standing role permissions

`permission` · trigger `called-by:check_permission` · applies to Supplier Scorecard Standing · confidence high

The Supplier Scorecard Standing definition grants these rights. At document level, System Manager has read, write, create, delete, report, export, print, email, share. Roles not listed get no rights from the definition.

**Evidence** [supplier_scorecard_standing.json L103–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_standing/supplier_scorecard_standing.json#L103-L116) `<module>`; [supplier_scorecard_standing.py L9–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_standing/supplier_scorecard_standing.py#L9-L29) `<module>`

---

<a id="e-buy-186"></a>

### E-BUY-186 · Supplier Scorecard Variable fields from variable_label to description

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Scorecard Variable · confidence high

The Supplier Scorecard Variable definition declares these fields. `variable_label` is a short text; it is mandatory, unique across records. `is_custom` is a yes/no flag; it is defaulted to off. `param_name` is a short text; it is mandatory, unique across records. `path` is a short text; it is mandatory. `description` is a long text.

**Evidence** [supplier_scorecard_variable.json L18–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.json#L18-L53) `<module>`; [supplier_scorecard_variable.py L19–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L19-L37) `<module>`

---

<a id="e-buy-187"></a>

### E-BUY-187 · Supplier Scorecard Variable document behaviour and naming

`naming` · trigger `called-by:frappe.new_doc` · applies to Supplier Scorecard Variable · confidence high

Supplier Scorecard Variable is a standalone document type. It is not submittable. A record is named after the value of its `variable_label` field, unless the controller overrides naming. Changes are tracked as versions. It offers a quick entry form. It is editable directly in a grid. Lists are sorted by `creation` descending by default.

**Evidence** [supplier_scorecard_variable.json L1–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.json#L1-L9) `<module>`; [supplier_scorecard_variable.json L54–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.json#L54-L81) `<module>`; [supplier_scorecard_variable.py L19–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L19-L37) `<module>`

---

<a id="e-buy-188"></a>

### E-BUY-188 · Supplier Scorecard Variable role permissions

`permission` · trigger `called-by:check_permission` · applies to Supplier Scorecard Variable · confidence high

The Supplier Scorecard Variable definition grants these rights. At document level, System Manager has read, write, create, delete, report, export, print, email, share. Roles not listed get no rights from the definition.

**Evidence** [supplier_scorecard_variable.json L62–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.json#L62-L75) `<module>`; [supplier_scorecard_variable.py L19–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L19-L37) `<module>`

---

<a id="e-buy-189"></a>

### E-BUY-189 · Request for quotation pickers and row markers

`defaulting` · trigger `client` · applies to Request for Quotation · confidence high

On the Request for Quotation form the supplier row `contact` picker lists only contacts linked to the row's supplier. The item `warehouse` picker lists only non-group warehouses of the document company, and the supplier picker uses the common supplier query. An item row is marked yellow when it has no quantity and the document has `has_unit_price_items` on. A contact's `email_id` is fetched when a contact is chosen. A draft request with `has_unit_price_items` on that has already been saved also shows a note that it contains unit price items.

**Evidence** [request_for_quotation.js L4–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.js#L4-L35) `<module>`; [request_for_quotation.js L164–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.js#L164-L166) `<module>`; [transaction.js L3619–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3619-L3634) `<module>`

---

<a id="e-buy-190"></a>

### E-BUY-190 · Request for quotation row defaults from a supplier and a required-by date

`defaulting` · trigger `client` · applies to Request for Quotation · confidence high

Choosing a supplier in a supplier row asks the server for that party's details for the document company and writes the returned contact person to `contact` and contact email to `email_id`. Changing the header `schedule_date` to a value overwrites `schedule_date` on every item row, and clearing it changes no row. A newly added item row receives the header `schedule_date` when one is set.

**Evidence** [request_for_quotation.js L232–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.js#L232-L239) `<module>`; [request_for_quotation.js L328–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.js#L328-L354) `<module>`

---

<a id="e-buy-191"></a>

### E-BUY-191 · Email template fills the request message

`defaulting` · trigger `client` · applies to Request for Quotation · confidence high

When an `email_template` is chosen, the form reads its `use_html`, `response`, `response_html` and `subject`. An HTML template writes `response_html` to `mfs_html` and turns `use_html` on; otherwise `response` is written to `message_for_supplier` and `use_html` is turned off. In both cases the template subject replaces `subject`. Clearing the template changes nothing.

**Evidence** [request_for_quotation.js L241–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.js#L241-L264) `<module>`

---

<a id="e-buy-192"></a>

### E-BUY-192 · Preview the supplier email

`integration` · trigger `client` · applies to Request for Quotation · confidence high

The preview action opens a dialog whose required supplier choice lists the suppliers of the document. Each change of the choice asks the server for that supplier's email preview and shows the returned message and subject, which cannot be edited. A note states that the document PDF will be attached to the real email.

**Evidence** [request_for_quotation.js L266–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.js#L266-L326) `<module>`

---

<a id="e-buy-193"></a>

### E-BUY-193 · Actions on a submitted request for quotation

`integration` · trigger `client` · applies to Request for Quotation · confidence high

A submitted request (`docstatus` 1) offers: creating a Supplier Quotation, sending emails to suppliers through the server method and then reloading the form, downloading a PDF per supplier, and opening the Supplier Quotation Comparison report. The report is opened with the document company, `from_date` set to the transaction date, `to_date` set to today and the request name. None of these actions is offered on a draft or cancelled request.

**Evidence** [request_for_quotation.js L38–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.js#L38-L63) `<module>`; [request_for_quotation.js L153–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.js#L153-L177) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-194"></a>

### E-BUY-194 · Download a supplier copy of the request

`integration` · trigger `client` · applies to Request for Quotation · confidence high

The download action of a submitted request asks for one of the document's suppliers, preselected when there is exactly one, and optional print settings: a print format limited to this document type, a language defaulted to the session language and a letter head defaulted to the document letter head. It opens the server PDF address in a new window with the print format falling back to Standard, the language to the session language and the letter head to the document letter head or empty. If the window is blocked the user is asked to allow pop-ups.

**Evidence** [request_for_quotation.js L65–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.js#L65-L151) `<module>`

---

<a id="e-buy-195"></a>

### E-BUY-195 · Make a supplier quotation from the request

`integration` · trigger `client` · applies to Request for Quotation · confidence high

The action asks for one supplier among those listed on the request, then asks the server to map the request into a Supplier Quotation for that supplier and opens the unsaved result when the call succeeds.

**Evidence** [request_for_quotation.js L179–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.js#L179-L230) `<module>`

---

<a id="e-buy-196"></a>

### E-BUY-196 · Sources of items on a draft request for quotation

`integration` · trigger `client` · applies to Request for Quotation · confidence high

A draft request can pull items from submitted purchase-type Material Requests of the company that are not Stopped and have `per_ordered` below 100, from Opportunities of the company that are neither Closed nor Lost, or from the open Material Requests related to a chosen supplier, again limited to submitted purchase-type requests that are not Stopped and have `per_ordered` below 100, with the company preset. Tools actions link rows to material requests and open the supplier selection dialog. The request form computes no taxes or totals, and choosing terms in `tc_name` loads their text.

**Evidence** [request_for_quotation.js L359–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.js#L359-L407) `<module>`; [request_for_quotation.js L408–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.js#L408-L479) `<module>`

---

<a id="e-buy-197"></a>

### E-BUY-197 · Add suppliers in bulk by group or tag

`automation` · trigger `client` · applies to Request for Quotation · confidence high

The supplier selection dialog asks to search by Supplier Group or Tag, loading the tag choices from the server when Tag is picked. On confirmation, rows without a supplier are removed first. If the search type is Tag and a tag is chosen, suppliers tagged with a value containing it are fetched; otherwise, if a supplier group is given, up to 100 suppliers of that group that are not disabled are fetched ordered by name. Each fetched supplier not already listed is appended and its contact details are filled as for a manual choice.

**Edge cases**

- A tag search with no tag chosen falls back to the group when one is filled, and otherwise does nothing.
- Disabled suppliers are excluded only from the group search.

**Porting notes**

- The blank-row removal walks the row list by position while removing from it, so adjacent blank rows may not all be removed.

**Evidence** [request_for_quotation.js L481–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.js#L481-L588) `<module>`

---

<a id="e-buy-198"></a>

### E-BUY-198 · Supplier form pickers

`defaulting` · trigger `client` · applies to Supplier · confidence high

The supplier form limits `default_price_list` to buying price lists and `default_bank_account` to company accounts. A party account row accepts only a non-group Liability account of type Payable in the row company and the party account currency. An advance account is chosen through the party advance account query using party type, company, row account and `default_currency`. The primary contact and address pickers use a server search for this supplier, the portal user picker ignores user type, and allowed companies use the company restriction query.

**Evidence** [supplier.js L11–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.js#L11-L44) `<module>`; [supplier.js L45–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.js#L45-L80) `<module>`

---

<a id="e-buy-199"></a>

### E-BUY-199 · Supplier form field clean-up and fetches

`defaulting` · trigger `client` · applies to Supplier · confidence high

Turning `restrict_to_companies` off empties `allowed_companies`. A new supplier has `represents_company` cleared. Turning `is_internal_supplier` on makes `represents_company` mandatory; turning it off removes the requirement and clears `represents_company` and `companies`. Choosing a `supplier_group` asks the server to copy the group details and refreshes the form. Choosing a primary address writes its text form to `primary_address` and clearing it empties that field, while clearing the primary contact empties `mobile_no` and `email_id`.

**Evidence** [supplier.js L5–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.js#L5-L18) `<module>`; [supplier.js L112–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.js#L112-L116) `<module>`; [supplier.js L215–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.js#L215-L258) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-200"></a>

### E-BUY-200 · Supplier form actions

`integration` · trigger `client` · applies to Supplier · confidence high

The `naming_series` field is shown only while the Supplier is new and the default `supp_master_name` is Naming Series; on a saved supplier or under another naming default it is hidden. A new supplier hides and clears the address and contact areas. Everything else applies only to a saved supplier: its addresses and contacts are shown, and the form offers the General Ledger and Accounts Payable reports filtered to the supplier; creation of a Purchase Order, Purchase Invoice, Request for Quotation with the supplier preloaded, Supplier Quotation, Bank Account and Pricing Rule (buying, applicable to this supplier); a manual reload of group details when a `supplier_group` is set; an action that links a Customer to the supplier as primary party when the default `enable_common_party_accounting` is on and the user may create a Party Link (see the Party Link rules); party indicators; and a list of supplier specific and frequently ordered items based on purchase orders. The indicators appear only when the server supplied `dashboard_info` with at least one company ([E-BUY-253](/kb/rules/e-buy-3/#e-buy-253)): with one company they show annual billing, the unpaid or advance balance and any loyalty points, and with several companies one indicator set per company.

**Conditions**

- The behaviour runs when the form is refreshed.

**Settings**

- `supp_master_name` decides whether the naming series field is visible.
- `enable_common_party_accounting` decides whether the action that links a Customer is offered.

**Edge cases**

- When the link call fails, the dialog is closed and a failure message is shown.

**Evidence** [supplier.js L81–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.js#L81-L110) `<module>`; [supplier.js L118–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.js#L118-L169) `<module>`; [supplier.js L183–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.js#L183-L213) `<module>`; [supplier.js L302–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.js#L302-L309) `<module>`; [supplier.js L260–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.js#L260-L301) `<module>`; [supplier.js L170–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.js#L170-L181) `<module>`; [utils.js L113–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L113-L121) `<module>`; [utils.js L174–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L174-L212) `<module>`

---

<a id="e-buy-201"></a>

### E-BUY-201 · Supplier list status indicator

`state` · trigger `client` · applies to Supplier · confidence high

The supplier list shows one indicator per record with this precedence: Disabled when `disabled` is set, otherwise On Hold when `on_hold` is set, otherwise Frozen when `is_frozen` is set, otherwise Active.

**Evidence** [supplier_list.js L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_list.js#L1-L14) `<module>`

---

<a id="e-buy-202"></a>

### E-BUY-202 · Supplier quotation form defaults and row markers

`defaulting` · trigger `client` · applies to Supplier Quotation · confidence high

When an unsaved Supplier Quotation without `valid_till` is shown on the form, the browser sets `valid_till` to the transaction date plus one month. The item `warehouse` picker lists only non-group warehouses of the document company. An item row without quantity is marked yellow when the document has `has_unit_price_items` on. A note that the document contains unit price items is shown only on a draft that has `has_unit_price_items` on and has already been saved; a new unsaved quotation shows no note.

**Evidence** [supplier_quotation.js L14–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.js#L14-L36) `<module>`; [supplier_quotation.js L55–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.js#L55-L57) `<module>`; [transaction.js L3619–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3619-L3634) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-buy-203"></a>

### E-BUY-203 · Actions on a submitted supplier quotation

`integration` · trigger `client` · applies to Supplier Quotation · confidence high

A submitted quotation whose status is not Stopped, Ordered or Expired offers mapping to a Purchase Order, mapping to a Quotation, and editing its item rows, including adding rows. In any other status or state these three actions are absent.

**Evidence** [supplier_quotation.js L37–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.js#L37-L54) `<module>`; [supplier_quotation.js L116–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.js#L116-L128) `<module>`

---

<a id="e-buy-204"></a>

### E-BUY-204 · Sources of items on a draft supplier quotation

`integration` · trigger `client` · applies to Supplier Quotation · confidence high

A draft quotation can pull items from submitted purchase-type Material Requests of the company that are not Stopped and have `per_ordered` below 100, can link rows to material requests, and can pull from a Request for Quotation that contains the chosen supplier in the same company. The last action is refused until a supplier is selected.

**Refused when**

- Fetching from a request for quotation without a supplier is refused and the user is told to select one.

**Evidence** [supplier_quotation.js L58–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.js#L58-L114) `<module>`

---

<a id="e-buy-205"></a>

### E-BUY-205 · Supplier quotation list indicator and bulk ordering

`state` · trigger `client` · applies to Supplier Quotation · confidence high

The list colours Submitted blue, Partially Ordered yellow, Ordered green and Expired grey, with no indicator of its own for other statuses. Users who may create a Purchase Order get a bulk action that creates purchase orders from the selected quotations.

**Evidence** [supplier_quotation_list.js L1–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation_list.js#L1-L27) `<module>`

---

<a id="e-buy-206"></a>

### E-BUY-206 · Load standings into an unsaved scorecard and copy standing settings

`defaulting` · trigger `client` · applies to Supplier Scorecard · confidence high

When an unsaved Supplier Scorecard form loads, the browser asks `get_standings_list` for the names of the Supplier Scorecard Standing records the user may list, removes standing rows that have no `standing_name`, appends one row for every returned name and triggers the copy of each standing's settings. Choosing a `standing_name` in a row asks the server for that standing and writes its values onto the row. The status indicator colour is `indicator_color` in lower case.

**Edge cases**

- Existing named rows are kept, so loading the same unsaved form again can append duplicate standings.
- The preload happens only in the browser; a scorecard created by other means gets no standings automatically.

**Evidence** [supplier_scorecard.js L4–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.js#L4-L15) `<module>`; [supplier_scorecard.js L34–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.js#L34-L48) `<module>`; [supplier_scorecard.js L72–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.js#L72-L89) `<module>`; [supplier_scorecard_standing.py L42–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_standing/supplier_scorecard_standing.py#L42-L46) `get_standings_list`

---

<a id="e-buy-207"></a>

### E-BUY-207 · Fill scorecard criteria weight and load all criteria

`defaulting` · trigger `client` · applies to Supplier Scorecard · confidence high

Choosing a `criteria_name` in a criteria row of a Supplier Scorecard reads that Supplier Scorecard Criteria record and writes its `weight` onto the row. The form also has a button field `load_criteria`; pressing it empties the `criteria` table, adds one row for every criterion returned by the server list and triggers the weight copy for each row. Existing rows and any weights typed into them are discarded.

**Evidence** [supplier_scorecard.js L17–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.js#L17-L32) `<module>`; [supplier_scorecard.js L50–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.js#L50-L70) `<module>`; [supplier_scorecard.json L100–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.json#L100-L104) `<module>`

---

<a id="e-buy-208"></a>

### E-BUY-208 · Scorecard list and period form presentation

`state` · trigger `client` · applies to Supplier Scorecard, Supplier Scorecard Period · confidence high

The scorecard list shows the status with the colour named by `indicator_color`, or a grey Unknown indicator when there is no colour. On the period form the criteria grid does not allow editing `criteria_name` or `weight` and displays `max_score`, `formula` and `score`.

**Evidence** [supplier_scorecard_list.js L4–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard_list.js#L4-L17) `<module>`; [supplier_scorecard_period.js L4–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.js#L4-L14) `<module>`

---

<a id="e-buy-209"></a>

### E-BUY-209 · Item-wise Purchase History report filters

`report` · trigger `report:Item-wise Purchase History` · applies to Item-wise Purchase History · confidence high

Filters are a mandatory company (defaulted to the user company), a mandatory date range defaulted from one month before today to today, and optional item group, item and supplier. Positive `received_qty` and `billed_amt` values are shown in green.

**Evidence** [item_wise_purchase_history.js L4–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/item_wise_purchase_history/item_wise_purchase_history.js#L4-L62) `<module>`

---

<a id="e-buy-210"></a>

### E-BUY-210 · Procurement Tracker report filters

`report` · trigger `report:Procurement Tracker` · applies to Procurement Tracker · confidence high

Filters are company (defaulted to the user company), cost center, project, a date range defaulted to the start and end of the current fiscal year, and a flag to include completed orders. No filter is mandatory in the form.

**Evidence** [procurement_tracker.js L4–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.js#L4-L43) `<module>`

---

<a id="e-buy-211"></a>

### E-BUY-211 · Purchase Analytics report filters

`report` · trigger `report:Purchase Analytics` · applies to Purchase Analytics · confidence high

Mandatory filters are the tree type (Supplier Group, Supplier, Item Group or Item, default Supplier), the basis document (Purchase Order, Purchase Receipt or Purchase Invoice, default Purchase Invoice), Value or Quantity (default Value), a date range defaulted to the current fiscal year, the company, the period range (Weekly, Monthly, Quarterly or Yearly, default Monthly) and the curve choice (default select). The optional entity filter lists records of the tree type and is emptied when the tree type changes; a flag adds values from subsidiary companies.

**Evidence** [purchase_analytics.js L4–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_analytics/purchase_analytics.js#L4-L106) `<module>`

---

<a id="e-buy-212"></a>

### E-BUY-212 · Purchase Analytics chart selection report filters

`report` · trigger `report:Purchase Analytics chart selection` · applies to Purchase Analytics chart selection · confidence high

Ticking a row of the report table adds its period values to the chart as a series, and ticking it again removes that series. Only rows of the currently chosen tree type take part. The values are read from the fifth column for Supplier, the sixth for Item and the fourth for other tree types, always leaving out the last column.

**Evidence** [purchase_analytics.js L107–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_analytics/purchase_analytics.js#L107-L168) `<module>`

---

<a id="e-buy-213"></a>

### E-BUY-213 · Purchase Order Analysis report filters

`report` · trigger `report:Purchase Order Analysis` · applies to Purchase Order Analysis · confidence high

Company and a date range (defaulted from one month before today to today) are mandatory. Optional filters are project, a set of submitted purchase orders offered within the date range, and statuses among To Pay, To Bill, To Receive, To Receive and Bill, Completed and Closed. Changing either date clears the chosen orders. Grouping by order and grouping by item are mutually exclusive: turning one on turns the other off. Positive `received_qty` and `billed_amount` values are shown in green.

**Evidence** [purchase_order_analysis.js L4–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.js#L4-L129) `<module>`

---

<a id="e-buy-214"></a>

### E-BUY-214 · Purchase Order Trends report filters

`report` · trigger `report:Purchase Order Trends` · applies to Purchase Order Trends · confidence high

The report takes the shared purchase trend filters: a mandatory company (defaulted to the user company), a period (Monthly, Quarterly, Half-Yearly or Yearly, default Monthly), a fiscal year defaulted to the current one, a basis (Item, Item Group, Supplier, Supplier Group or Project, default Item), an optional grouping by Item or Supplier and an optional set of items. It adds a flag to include closed orders, off by default.

**Evidence** [purchase_order_trends.js L4–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_trends/purchase_order_trends.js#L4-L15) `<module>`; [purchase_trends_filters.js L4–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/purchase_trends_filters.js#L4-L67) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-215"></a>

### E-BUY-215 · Requested Items to Order and Receive report filters

`report` · trigger `report:Requested Items to Order and Receive` · applies to Requested Items to Order and Receive · confidence high

Company and a date range (defaulted from one month before today to today) are mandatory. The material request filter offers submitted purchase-type requests with `per_received` below 100, and there are optional item and group-by-request filters. A positive `ordered_qty` is shown in green.

**Evidence** [requested_items_to_order_and_receive.js L4–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/requested_items_to_order_and_receive/requested_items_to_order_and_receive.js#L4-L75) `<module>`

---

<a id="e-buy-216"></a>

### E-BUY-216 · Subcontract Order Summary report filters

`report` · trigger `report:Subcontract Order Summary` · applies to Subcontract Order Summary · confidence high

Company and a date range (defaulted from one month before today to today) are mandatory. The order type is Purchase Order or Subcontracting Order (default Subcontracting Order), with an optional order name.

**Evidence** [subcontract_order_summary.js L4–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontract_order_summary/subcontract_order_summary.js#L4-L41) `<module>`

---

<a id="e-buy-217"></a>

### E-BUY-217 · Subcontracted Item To Be Received report filters

`report` · trigger `report:Subcontracted Item To Be Received` · applies to Subcontracted Item To Be Received · confidence high

The order type is Purchase Order or Subcontracting Order (default Subcontracting Order). The supplier and a date range, defaulted from one month before today to today, are mandatory.

**Evidence** [subcontracted_item_to_be_received.js L4–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontracted_item_to_be_received/subcontracted_item_to_be_received.js#L4-L35) `<module>`

---

<a id="e-buy-218"></a>

### E-BUY-218 · Subcontracted Raw Materials To Be Transferred report filters

`report` · trigger `report:Subcontracted Raw Materials To Be Transferred` · applies to Subcontracted Raw Materials To Be Transferred · confidence high

The order type is Purchase Order or Subcontracting Order (default Subcontracting Order). The supplier and a date range, defaulted from one month before today to today, are mandatory.

**Evidence** [subcontracted_raw_materials_to_be_transferred.js L4–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontracted_raw_materials_to_be_transferred/subcontracted_raw_materials_to_be_transferred.js#L4-L35) `<module>`

---

<a id="e-buy-219"></a>

### E-BUY-219 · Supplier Quotation Comparison report filters

`report` · trigger `report:Supplier Quotation Comparison` · applies to Supplier Quotation Comparison · confidence high

Company and a date range (defaulted from one month before today to today) are mandatory. Optional filters are item (limited to the items of the chosen quotations when any are chosen), suppliers, quotations that are not cancelled, a request for quotation that is not cancelled, categorisation by Supplier (default) or by Item, status Draft or Submitted (default Submitted) or blank, order status Not Ordered, Partially Ordered or Ordered, and a flag to include expired quotations, off by default.

**Evidence** [supplier_quotation_comparison.js L4–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.js#L4-L116) `<module>`

---

<a id="e-buy-220"></a>

### E-BUY-220 · Highlight expiry and best price in the quotation comparison

`report` · trigger `report:Supplier Quotation Comparison` · applies to Supplier Quotation Comparison · confidence high

In the comparison report a `valid_till` date at most 1 day after today, including past dates, is shown in red, and one more than 1 day but at most 7 days away in dark orange. A `price_per_unit` is shown in green when the row has a truthy `price_per_unit` and its `min` marker equals 1.

**Evidence** [supplier_quotation_comparison.js L118–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.js#L118-L133) `<module>`

---

<a id="e-buy-221"></a>

### E-BUY-221 · Set a default supplier from the comparison

`integration` · trigger `client` · applies to Supplier Quotation Comparison, Item · confidence high

The report offers an action to set a default supplier. Without report data nothing happens. A dialog requires a supplier among the supplier names in the report rows and an item among the report items, then calls the server method with the item, supplier and the company filter and confirms success.

**Evidence** [supplier_quotation_comparison.js L135–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.js#L135-L223) `<module>`

---

<a id="e-buy-222"></a>

### E-BUY-222 · RFQ unit price marker

`defaulting` · trigger `before_validate` · applies to Request for Quotation · confidence high

Before validation, `has_unit_price_items` is zero whenever `allow_zero_qty_in_request_for_quotation` is off. When on, it is true if any row with an item code has a false quantity. The marker is then copied into the flag that permits zero quantities, and email template defaults are applied.

**Settings**

- Buying Settings.`allow_zero_qty_in_request_for_quotation`

**Edge cases**

- Unlike the purchase order, a disabled setting resets the stored marker instead of keeping it.
- Rows without an item code never set the marker.

**Evidence** [request_for_quotation.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L80-L83) `RequestforQuotation.before_validate`; [request_for_quotation.py L107–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L107-L117) `RequestforQuotation.set_has_unit_price_items`

**Tests cited** `TestRequestforQuotation.test_rfq_zero_qty`

---

<a id="e-buy-223"></a>

### E-BUY-223 · RFQ email template defaults

`defaulting` · trigger `before_validate` · applies to Request for Quotation · confidence high

When an `email_template` is chosen, `use_html` is copied from the template every time. With HTML, an empty `mfs_html` is filled from the template HTML response; otherwise an empty `message_for_supplier` is filled from the plain response. An empty `subject` takes the template subject. Existing text is not overwritten.

**Edge cases**

- No template means nothing is changed.

**Evidence** [request_for_quotation.py L119–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L119-L138) `RequestforQuotation.set_data_for_supplier`

---

<a id="e-buy-224"></a>

### E-BUY-224 · RFQ supplier uniqueness and hold

`validation` · trigger `validate` · applies to Request for Quotation · confidence high

The same supplier may appear on only one row. After that, the shared block check runs: each distinct supplier on the request is tested for a hold of type All, and any blocked one stops saving.

**Conditions**

- Returns are exempt from the block check where the document has a return flag.

**Refused when**

- A supplier listed more than once is refused.
- A supplier on an active hold of type All blocks the request.

**Evidence** [request_for_quotation.py L86–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L86-L87) `RequestforQuotation.validate`; [request_for_quotation.py L156–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L156-L159) `RequestforQuotation.validate_duplicate_supplier`; [accounts_controller.py L210–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L210-L220) `AccountsController.ensure_supplier_is_not_blocked`; [accounts_controller.py L228–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L228-L229) `AccountsController.get_supplier_hold_scope`

---

<a id="e-buy-225"></a>

### E-BUY-225 · RFQ supplier eligibility

`validation` · trigger `validate` · applies to Request for Quotation · confidence high

Each supplier row is checked in turn for disabled or frozen status against the request company, then for the scorecard switches on the supplier. `prevent_rfqs` always refuses the request, reporting the scorecard status even if none is found. `warn_rfqs` shows an orange caution with the standing and lets saving continue.

**Conditions**

- A disabled supplier is refused.
- A frozen supplier is refused unless the user holds the company role allowed for frozen entries.
- The disabled and frozen check is skipped entirely when the framework flag `ignore_party_validation` is set.

**Settings**

- Supplier.`prevent_rfqs`, Supplier.`warn_rfqs`, Company.`role_allowed_for_frozen_entries`

**Refused when**

- A supplier flagged to prevent requests is refused with its scorecard standing.
- A disabled or frozen supplier is refused by the shared party check.

**Edge cases**

- The purchase order equivalent blocks only when a standing is found; this request blocks regardless.

**Evidence** [request_for_quotation.py L161–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L161-L182) `RequestforQuotation.validate_supplier_list`; [party.py L953–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L953-L967) `validate_party_frozen_disabled`

**Tests cited** `TestRequestforQuotation.test_rfq_blocked_for_disabled_supplier`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-226"></a>

### E-BUY-226 · RFQ line checks and draft status

`validation` · trigger `validate` · applies to Request for Quotation · confidence high

After supplier checks, validation refuses zero quantities unless the zero quantity flag is set, runs the shared buying item checks, fills a missing item name from the Item master, derives stock quantity, and enforces whole numbers for both purchase and stock units. It then resolves supplier contacts, compares source documents, and while unsubmitted writes status Draft directly so an amended copy no longer shows Cancelled.

**Conditions**

- Status is written only when the document status is below submitted.

**Settings**

- Unit of measure whole-number restriction applies to `qty` and `stock_qty`.

**Refused when**

- A zero quantity is refused unless zero quantities are permitted.
- A disabled unit fails the enabled-unit check and a fractional value in a whole-number unit is refused for either `uom` or `stock_uom`.

**Evidence** [request_for_quotation.py L85–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L85-L100) `RequestforQuotation.validate`; [request_for_quotation.py L102–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L102-L105) `RequestforQuotation.set_missing_item_names`; [accounts_controller.py L1845–1859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1845-L1859) `AccountsController.validate_qty_is_not_zero`

**Tests cited** `TestRequestforQuotation.test_rfq_qty`

---

<a id="e-buy-227"></a>

### E-BUY-227 · RFQ supplier contact and email

`defaulting` · trigger `validate` · applies to Request for Quotation · confidence high

For each supplier row, stale data from a changed supplier is cleared first. A row that still has an email address is left alone. Otherwise a missing contact is taken from the supplier primary or billing contact, preferring primary, and the email is read from that contact.

**Edge cases**

- A supplier with no primary or billing contact leaves the email empty, so no mail is sent to it.

**Evidence** [request_for_quotation.py L184–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L184-L192) `RequestforQuotation.set_contact_and_email_id`; [party.py L1196–1221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1196-L1221) `get_default_contact`

**Tests cited** `TestRequestforQuotation.test_supplier_gets_its_default_contact_and_email`

---

<a id="e-buy-228"></a>

### E-BUY-228 · Clear previous supplier contact

`defaulting` · trigger `validate` · applies to Request for Quotation · confidence high

When the supplier of a row has changed and the row has a `contact` that was not changed with it, both `contact` and `email_id` are cleared, even if the user typed a new email address together with the new supplier. Otherwise, that is when the contact was changed or is empty, the contact is left as it is and `email_id` is cleared only if it was not changed. A row whose supplier has not changed is left untouched.

**Conditions**

- Applies only to rows whose supplier value changed.

**Evidence** [request_for_quotation.py L194–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L194-L202) `RequestforQuotation.clear_previous_supplier_contact`

**Tests cited** `TestRequestforQuotation.test_supplier_change_refills_contact_and_email`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-buy-229"></a>

### E-BUY-229 · RFQ source document consistency

`validation` · trigger `validate` · applies to Request for Quotation · confidence high

Rows referencing a Material Request must match the request on company at header level and on item code and unit at row level. Several rows may reference the same request row.

**Refused when**

- A mismatch or unresolved reference to the request is refused by the shared comparison.

**Evidence** [request_for_quotation.py L140–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L140-L154) `RequestforQuotation.validate_with_previous_doc`

**Tests cited** `TestRequestforQuotation.test_item_change_on_material_request_row_is_blocked`

---

<a id="e-buy-230"></a>

### E-BUY-230 · RFQ submit and cancel state

`state` · trigger `on_submit` · applies to Request for Quotation · confidence high

Submission writes status Submitted, resets every supplier row to email not sent and quote status Pending, then mails the suppliers. Cancellation writes status Cancelled and does nothing else.

**Steps**

1. Set status.
2. Reset each row `email_sent` and `quote_status`.
3. Send the request.

**Porting notes**

- The reset of `email_sent` and `quote_status` is made on the rows in memory during submission; the dispatch saves only the rows it mails, so whether the reset is stored for other rows depends on the framework's submit order.

**Open questions**

- Whether the in-memory reset of rows that are not mailed is persisted.

**Evidence** [request_for_quotation.py L212–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L212-L217) `RequestforQuotation.on_submit`; [request_for_quotation.py L228–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L228-L229) `RequestforQuotation.on_cancel`

---

<a id="e-buy-231"></a>

### E-BUY-231 · RFQ print supplier part numbers

`defaulting` · trigger `before_print` · applies to Request for Quotation · confidence high

Printing without a preselected supplier previews the first supplier row: that supplier is set on the document and each item receives its supplier part number from Item Supplier. An already chosen supplier or an empty supplier table is left as is.

**Edge cases**

- The values are set in memory for printing only; no save occurs here.

**Evidence** [request_for_quotation.py L219–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L219-L226) `RequestforQuotation.before_print`; [request_for_quotation.py L270–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L270-L275) `RequestforQuotation.update_supplier_part_no`

---

<a id="e-buy-232"></a>

### E-BUY-232 · RFQ email preview

`report` · trigger `api:erpnext.buying.doctype.request_for_quotation.request_for_quotation.RequestforQuotation.get_supplier_email_preview` · applies to Request for Quotation · confidence high

Preview renders the subject and message for one supplier using the first row for that supplier, with an empty password link and the portal link, and returns the message after HTML sanitising. Nothing is sent or saved.

**Refused when**

- A row without an email address is refused with row and supplier.

**Edge cases**

- A supplier not on the request has no matching row and fails with an unhandled lookup error.

**Evidence** [request_for_quotation.py L231–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L231-L242) `RequestforQuotation.get_supplier_email_preview`; [request_for_quotation.py L204–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L204-L210) `RequestforQuotation.validate_email_id`

**Tests cited** `TestRequestforQuotation.test_email_preview_keeps_formatting_and_drops_event_handlers`

---

<a id="e-buy-233"></a>

### E-BUY-233 · RFQ dispatch per supplier

`automation` · trigger `called-by:on_submit` · applies to Request for Quotation · confidence high

Sending visits every supplier row that has a non-null email field and the send switch on. For each it requires an email value, obtains the portal link, prepares the portal user and contact, sets supplier part numbers, mails the request, marks the row as sent, fills a missing contact with the one just linked and saves the row.

**Conditions**

- Rows with send switched off or a null email are skipped silently.

**Steps**

1. Validate the email.
2. Create or link the portal user and contact.
3. Send and set `email_sent`.

**Refused when**

- An empty but non-null email address is refused.

**Edge cases**

- The same dispatch is run again by the send emails action on a submitted request (see the rule on `send_supplier_emails`).

**Evidence** [request_for_quotation.py L244–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L244-L258) `RequestforQuotation.send_to_supplier`; [request_for_quotation.py L474–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L474-L475) `send_supplier_emails`

---

<a id="e-buy-234"></a>

### E-BUY-234 · RFQ portal link

`integration` · trigger `called-by:get_link` · applies to Request for Quotation · confidence high

The supplier link is the site URL of the Portal Menu Item route registered for Request for Quotation followed by the document name.

**Settings**

- Portal Menu Item route for Request for Quotation

**Refused when**

- No route configured stops the action and asks for the request to be added to Portal Settings.

**Evidence** [request_for_quotation.py L260–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L260-L268) `RequestforQuotation.get_link`

**Tests cited** `TestRequestforQuotation.test_get_link`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-235"></a>

### E-BUY-235 · RFQ portal user eligibility

`permission` · trigger `called-by:update_supplier_contact` · applies to Request for Quotation · confidence high

If a user already exists for the row email, contact linking proceeds only when that user is a Website User and every existing portal user entry of theirs belongs to this same supplier. Otherwise the user is not linked and no contact is returned, although the mail is still sent. With no existing user a new one is created first.

**Conditions**

- System users and users of another customer or supplier are never attached.

**Evidence** [request_for_quotation.py L277–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L277-L290) `RequestforQuotation.update_supplier_contact`; [request_for_quotation.py L465–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L465-L471) `can_link_portal_user`

**Tests cited** `TestRequestforQuotation.test_staff_or_other_party_user_is_not_made_portal_user`

---

<a id="e-buy-236"></a>

### E-BUY-236 · RFQ contact and supplier portal link

`integration` · trigger `called-by:link_supplier_contact` · applies to Request for Quotation · confidence high

The row contact is loaded, or a new one is created named after the supplier, linked to it and given the user email as primary. Email and user are filled only when the contact has neither. The contact is saved bypassing permissions, and the user is appended to the supplier portal user table if absent, saving the supplier without validation, mandatory or permission checks. The contact name is returned only when the row had no contact.

**Edge cases**

- A contact that already has either an email or a user keeps both fields unchanged.

**Evidence** [request_for_quotation.py L292–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L292-L313) `RequestforQuotation.link_supplier_contact`; [request_for_quotation.py L315–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L315-L330) `RequestforQuotation.update_user_in_supplier`

**Tests cited** `TestRequestforQuotation.test_portal_user_with_new_supplier`

---

<a id="e-buy-237"></a>

### E-BUY-237 · RFQ portal user creation

`automation` · trigger `called-by:update_supplier_contact` · applies to Request for Quotation · confidence high

A new Website User is created for the row email with a welcome email and a redirect to the request link. The first name is the full contact name when available, otherwise the supplier name or identifier. The user is saved without permission checks and the password setup address is returned.

**Edge cases**

- The returned address is the generic forgot-password page rather than a per-user token.
- A new user is created only when no User exists for the row email. An existing user is reused only if `can_link_portal_user` accepts it: a Website User with no portal user entry for any other party ([E-BUY-235](/kb/rules/e-buy-2/#e-buy-235)).

**Evidence** [request_for_quotation.py L332–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L332-L353) `RequestforQuotation.create_user`; [request_for_quotation.py L464–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L464-L471) `can_link_portal_user`; [request_for_quotation.py L281–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L281-L286) `RequestforQuotation.update_supplier_contact`

---

<a id="e-buy-238"></a>

### E-BUY-238 · RFQ email content

`integration` · trigger `called-by:send_to_supplier, get_supplier_email_preview` · applies to Request for Quotation · confidence high

The message template is the HTML body when `use_html` is set, else the plain supplier message. It is rendered with restricted globals against the document fields plus contact, supplier, supplier name, password and portal buttons and the current user full name, with Guest shown as Administrator. The subject is the document subject, else the template subject, else a default title, rendered the same way. Preview mode returns here.

**Evidence** [request_for_quotation.py L355–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L355-L396) `RequestforQuotation.supplier_rfq_mail`

---

<a id="e-buy-239"></a>

### E-BUY-239 · RFQ email delivery

`automation` · trigger `called-by:supplier_rfq_mail` · applies to Request for Quotation · confidence high

The sender is the address of the configured fixed procurement Email Account; without one it is the session user unless that is a built-in system account, in which case no sender is given. Existing attachments are added when `send_attached_files` is set, and a document print in the supplier language or system language when `send_document_print` is set, using the default or Standard format and letter head. The mail is sent as a communication on the request and a confirmation is shown.

**Settings**

- Buying Settings.`fixed_email` chooses the sender.
- Request `send_attached_files` and `send_document_print` control attachments.

**Edge cases**

- A confirmation message naming the supplier is shown after each mail.
- Before the print is attached on the send path, the supplier part numbers have been set for the supplier being mailed, so each supplier's print shows its own numbers.

**Evidence** [request_for_quotation.py L376–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L376-L380) `RequestforQuotation.supplier_rfq_mail`; [request_for_quotation.py L398–422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L398-L422) `RequestforQuotation.supplier_rfq_mail`; [request_for_quotation.py L424–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L424-L436) `RequestforQuotation.send_email`; [request_for_quotation.py L438–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L438-L439) `RequestforQuotation.get_attachments`; [request_for_quotation.py L253–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L253-L254) `RequestforQuotation.send_to_supplier`

---

<a id="e-buy-240"></a>

### E-BUY-240 · RFQ supplier quote status

`state` · trigger `called-by:update_rfq_supplier_status` · applies to Request for Quotation · confidence high

For all supplier rows, or only the named supplier, quote status becomes Received when every request item has at least one submitted quotation line from that supplier referencing it, and Pending if any item has none. The method only changes the rows in memory.

**Conditions**

- Only submitted quotation lines count.

**Edge cases**

- A request with no items yields Received.

**Porting notes**

- The values written are the translated words for Received and Pending, so the stored value depends on the language in force; a re-implementation should store fixed codes.

**Open questions**

- No caller of this method was found in the source; the quotation controller has its own method of the same name that drives status on submit and cancel.

**Evidence** [request_for_quotation.py L441–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L441-L462) `RequestforQuotation.update_rfq_supplier_status`

**Tests cited** `TestRequestforQuotation.test_quote_status`

---

<a id="e-buy-241"></a>

### E-BUY-241 · RFQ resend emails

`permission` · trigger `api:erpnext.buying.doctype.request_for_quotation.request_for_quotation.send_supplier_emails` · applies to Request for Quotation · confidence high

Resending is POST only. It requires the request portal menu item to be enabled and write permission on the document, and sends only for a submitted request. Supplier rows are not reset first.

**Conditions**

- A draft or cancelled request is silently ignored.

**Settings**

- Portal Menu Item `enabled` for Request for Quotation

**Refused when**

- A disabled portal entry is refused with instructions to enable it.

**Edge cases**

- The portal setting is checked before the request is loaded. Every row with an email and `send_email` on is mailed again, including rows already marked as sent ([E-BUY-233](/kb/rules/e-buy-2/#e-buy-233)).

**Evidence** [request_for_quotation.py L474–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L474-L479) `send_supplier_emails`; [request_for_quotation.py L482–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L482-L488) `check_portal_enabled`; [request_for_quotation.py L246–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L246-L247) `RequestforQuotation.send_to_supplier`

**Tests cited** `TestRequestforQuotation.test_send_supplier_emails_needs_write_permission`

---
