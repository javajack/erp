---
title: "E-CTL-TRADE: rules 121 to 241"
description: "Rule catalogue for Buying, selling, returns and status tracking controllers, part 2 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 5 for [Buying, selling, returns and status tracking controllers](/kb/trade/e-ctl-trade/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-trade-121"></a>

### E-CTL-TRADE-121 · Reprice a stock-unit remap

`calculation` · trigger `called-by:map_in_stock_uom` · applies to sales and purchase returns · confidence high

When mapping to stock units include `margin_rate_or_amount` only for Amount margins. Divide rate, `price_list_rate`, `discount_amount` and `rate_with_margin` and any included margin by the original `conversion_factor`. Round each at its own precision before assigning `stock_uom` and a factor of one.

**Conditions**

- When mapping to stock units include `margin_rate_or_amount` only for Amount margins.

**Formula**

New unit amount equals round(old unit amount / `conversion_factor`, field precision).

**Evidence** [sales_and_purchase_return.py L815–825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L815-L825) `map_in_stock_uom`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-122"></a>

### E-CTL-TRADE-122 · Consolidated POS restriction

`validation` · trigger `called-by:make_return_doc` · applies to Sales Invoice · confidence high

The requested source is a Sales Invoice. Read `is_consolidated` and `is_pos` before mapping. Either flag alone passes.

**Conditions**

- The requested source is a Sales Invoice.

**Refused when**

- Block a source with both flags and identify the consolidated invoice that cannot be returned.

**Evidence** [sales_and_purchase_return.py L828–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L828-L844) `make_return_doc`

---

<a id="e-ctl-trade-123"></a>

### E-CTL-TRADE-123 · Return mapping contract

`defaulting` · trigger `api: make_sales_return (Delivery Note, Sales Invoice, POS Invoice), make_debit_note (Purchase Invoice), make_purchase_return and make_purchase_return_against_rejected_warehouse (Purchase Receipt), make_subcontract_return and make_subcontract_return_against_rejected_warehouse (Subcontracting Receipt); all call make_return_doc` · applies to sales and purchase returns · confidence high

Map a submitted source to a new or supplied same-type target. Require source read access and target creation permission, checking creation before loading the source unless strict user permissions defer it until after mapping. Include only selected children where a table selection exists. Rejection-only mode requires nonzero rejection, otherwise quantity or rejection qualifies. Initially map serial, batch, bill of material and zero valuation permission, negate item quantity and clear pricing rules, then apply the quantity and tracking changes of [E-CTL-TRADE-131](/kb/rules/e-ctl-trade-2/#e-ctl-trade-131) through [E-CTL-TRADE-137](/kb/rules/e-ctl-trade-2/#e-ctl-trade-137). Negate schedule payment amounts. Copy the packed parent detail to `parent_detail_docname` and the packed row name alone to `return_against_packed_item`. Postprocessing replaces the parent detail with the matching target item index or null.

**Conditions**

- Require source read and target create permissions, submitted source, eligible item quantities and any per-table child selection.

**Settings**

- System Settings `apply_strict_user_permissions` defers the creation check.

**Refused when**

- The mapping validation excludes a source whose docstatus differs from one.
- Missing read permission blocks loading the source for mapping.
- Missing create permission blocks the target at the applicable check.

**Evidence** [sales_and_purchase_return.py L1161–1193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1161-L1193) `make_return_doc`; [sales_and_purchase_return.py L1155–1159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1155-L1159) `make_return_doc.item_condition`; [sales_and_purchase_return.py L1152–1153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1152-L1153) `make_return_doc.update_terms`; [sales_and_purchase_return.py L942–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L942-L944) `make_return_doc.update_item`; [sales_and_purchase_return.py L931–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L931-L940) `make_return_doc.update_packed_items`; [sales_and_purchase_return.py L1071–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1071-L1099) `make_return_doc.update_item`; [sales_and_purchase_return.py L1110–1127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1110-L1127) `make_return_doc.update_non_bundled_serial_nos`; [mapper.py L60–105](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L60-L105) `get_mapped_doc`; [mapper.py L135–175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L135-L175) `get_mapped_doc`; [mapper.py L178–189](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L178-L189) `map_doc`; [mapper.py L221–229](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L221-L229) `map_fields`

**Audit** round 1 (before the re-read): inaccurate

---

<a id="e-ctl-trade-124"></a>

### E-CTL-TRADE-124 · Remove spent rejection rows

`validation` · trigger `called-by:make_return_doc` · applies to sales and purchase returns · confidence high

The caller requests `return_against_rejected_qty`. After mapping remove rows whose quantity rounds to zero at row quantity precision. Normal mapping leaves such rows alone.

**Conditions**

- The caller requests `return_against_rejected_qty`.

**Refused when**

- If no rows remain, stop and explain that the source's rejected quantity is exhausted.

**Evidence** [sales_and_purchase_return.py L1195–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1195-L1205) `make_return_doc`

---

<a id="e-ctl-trade-125"></a>

### E-CTL-TRADE-125 · Initialize return header

`defaulting` · trigger `called-by:make_return_doc` · applies to sales and purchase returns · confidence high

A source has been mapped to a target of the same type. Set `is_return` and `ignore_pricing_rule`, clear pricing rules and header warehouse, link the source. Clear debit note status on Sales Invoice. Copy POS status for sales and POS invoices and fill an absent heading with Credit Note. Replace purchase invoice heading with Debit Note. Set the Delivery Note header warehouse from Company.

**Conditions**

- A source has been mapped to a target of the same type.

**Steps**

1. Set `is_return` and `ignore_pricing_rule`, clear pricing rules and header warehouse, link the source. Clear debit note status on Sales Invoice.
2. Copy POS status for sales and POS invoices and fill an absent heading with Credit Note. Replace purchase invoice heading with Debit Note. Set the Delivery Note header warehouse from Company.

**Settings**

- Company.`default_warehouse_for_sales_return` supplies the sales return location.

**Evidence** [sales_and_purchase_return.py L831–834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L831-L834) `make_return_doc`; [sales_and_purchase_return.py L846–868](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L846-L868) `make_return_doc.set_missing_values`

---

<a id="e-ctl-trade-126"></a>

### E-CTL-TRADE-126 · Withholding, advances and charge signs

`defaulting` · trigger `called-by:make_return_doc` · applies to sales and purchase returns · confidence high

Sales and purchase invoices inherit the withholding group and threshold override. POS invoices join them for advance removal. Empty advances and disable automatic allocation on these invoices. Negate each Actual tax amount. Update packed rows when supported on returns and negate a populated discount from the source. Subcontracting receipts restore original header and supplier warehouses. Other types recalculate taxes and totals.

**Conditions**

- Sales and purchase invoices inherit the withholding group and threshold override. POS invoices join them for advance removal.

**Steps**

1. Empty advances and disable automatic allocation on these invoices. Negate each Actual tax amount.
2. Update packed rows when supported on returns and negate a populated discount from the source. Subcontracting receipts restore original header and supplier warehouses. Other types recalculate taxes and totals.

**Evidence** [sales_and_purchase_return.py L869–880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L869-L880) `make_return_doc.set_missing_values`; [sales_and_purchase_return.py L919–929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L919-L929) `make_return_doc.set_missing_values`

---

<a id="e-ctl-trade-127"></a>

### E-CTL-TRADE-127 · Net refund payment rows

`calculation` · trigger `called-by:make_return_doc` · applies to Sales Invoice, POS Invoice · confidence high

When a sales or POS invoice return is mapped, the system clears `consolidated_invoice` (and on a Sales Invoice `pos_closing_entry`), copies `party_account_currency`, empties `payments` and turns on `update_billed_amount_in_delivery_note`. The change already handed back is first allocated to the original payment rows: the row chosen by the POS closing change logic for `account_for_change_amount` comes first, each row absorbs the smaller of the remaining change and its own amount, and the rest spills to later rows. For every original payment the system rounds amount minus its share of change at the amount precision, multiplies that by the source `conversion_rate` and rounds at the source `base_paid_amount` precision, and appends a row with both values negated, keeping mode, type, account and default flag. If the return is a POS transaction (`is_pos`), `paid_amount` becomes source `change_amount` minus source `paid_amount`, rounded at the target precision.

**Conditions**

- The mapped sales or POS invoice is a return.

**Steps**

1. Clear consolidation and, on sales invoices, the POS closing entry. Copy party account currency, reset payments and enable delivery billed updates.
2. For each original payment round amount less allocated change at payment precision. Multiply that rounded balance by source `conversion_rate` and round at source `base_paid_amount` precision. Append both negatives retaining payment mode, type, account and default.
3. For POS transactions set `paid_amount` to source change less original paid total rounded at target paid precision.

**Formula**

Refund row equals negative rounded net tender. Base refund equals negative rounded converted net tender.

**Evidence** [sales_and_purchase_return.py L882–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L882-L912) `make_return_doc.set_missing_values`; [sales_and_purchase_return.py L1989–1999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1989-L1999) `get_change_by_payment_row`

---

<a id="e-ctl-trade-128"></a>

### E-CTL-TRADE-128 · Allocate change before refund

`calculation` · trigger `called-by:make_return_doc` · applies to sales and purchase returns · confidence high

The invoice supplies payment rows, change and the change account. Choose the first cash row on the change account, then any row there, then any cash row. Move that choice first preserving other order. Allocate by row index, reducing the remaining change each time. Without a choice retain input order. A missing change or row amount converts to zero. Keep allocating even after change reaches zero, so a negative row can increase the remaining change.

**Conditions**

- The invoice supplies payment rows, change and the change account.

**Formula**

Each allocation equals min(`change_left`, row amount).

**Evidence** [sales_and_purchase_return.py L1986–1999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1986-L1999) `get_change_by_payment_row`; [pos_closing_entry.py L392–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L392-L400) `get_change_payment_row`; [sales_and_purchase_return.py L892–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L892-L896) `make_return_doc.set_missing_values`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-129"></a>

### E-CTL-TRADE-129 · Debit note payments

`defaulting` · trigger `called-by:make_return_doc` · applies to Purchase Invoice · confidence high

A Purchase Invoice is mapped as a return. Negate original `paid_amount` and `base_paid_amount`. Clear both the payment terms template and the schedule.

**Conditions**

- A Purchase Invoice is mapped as a return.

**Evidence** [sales_and_purchase_return.py L882–883](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L882-L883) `make_return_doc.set_missing_values`; [sales_and_purchase_return.py L913–917](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L913-L917) `make_return_doc.set_missing_values`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-130"></a>

### E-CTL-TRADE-130 · Keep packed returns linked

`defaulting` · trigger `called-by:make_return_doc` · applies to Packed Item · confidence high

The target has packed rows. Use `dn_detail` on delivery, otherwise the normalized document item field. Index returned parent rows by original reference. Negate each packed quantity and replace `parent_detail_docname` with the corresponding target row index, empty when unmatched. Override the warehouse only with a configured sales return location. Repeated original references resolve to the last target item index. The separate original packed name survives this replacement.

**Conditions**

- The target has packed rows. Use `dn_detail` on delivery, otherwise the normalized document item field.

**Settings**

- Company.`default_warehouse_for_sales_return` overrides packed locations.

**Evidence** [sales_and_purchase_return.py L931–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L931-L940) `make_return_doc.update_packed_items`; [sales_and_purchase_return.py L831–834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L831-L834) `make_return_doc`; [sales_and_purchase_return.py L1183–1189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1183-L1189) `make_return_doc`

---

<a id="e-ctl-trade-131"></a>

### E-CTL-TRADE-131 · Receipt return details

`defaulting` · trigger `called-by:make_return_doc` · applies to Purchase Receipt, Subcontracting Receipt · confidence high

For purchase and subcontracting receipts obtain earlier returns by original supplier, detail and warehouse. Only ordinary mapping assigns remaining acceptance and stored stock quantity here. Compute acceptance and rejection balances separately in stock units. Map both on a purchase receipt. On a subcontracting receipt map only acceptance and initialize `received_qty` to negative source quantity. Where supported set `stock_qty` to prior stored acceptance minus original stored units. Preserve rejected warehouse and corresponding order and detail references. Set the original receipt detail, reset subcontract process loss to zero or preserve both delivery references on purchase receipts.

**Conditions**

- For purchase and subcontracting receipts obtain earlier returns by original supplier, detail and warehouse. Only ordinary mapping assigns remaining acceptance and stored stock quantity here.

**Steps**

1. Compute acceptance and rejection balances separately in stock units. Map both on a purchase receipt. On a subcontracting receipt map only acceptance and initialize `received_qty` to negative source quantity. Where supported set `stock_qty` to prior stored acceptance minus original stored units.
2. Preserve rejected warehouse and corresponding order and detail references. Set the original receipt detail, reset subcontract process loss to zero or preserve both delivery references on purchase receipts.

**Edge cases**

- The ordinary subcontracting `received_qty` uses the original quantity before prior returns.
- Only returns in the original accepted and rejected warehouses of the row are deducted; a return booked in any other warehouse is not subtracted from the remainder.
- `stock_qty` of the return row is not rounded here.

**Evidence** [sales_and_purchase_return.py L946–974](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L946-L974) `make_return_doc.update_item`; [sales_and_purchase_return.py L982–988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L982-L988) `make_return_doc.update_item`

---

<a id="e-ctl-trade-132"></a>

### E-CTL-TRADE-132 · Return from rejection location

`defaulting` · trigger `called-by:make_return_doc` · applies to Purchase Receipt, Subcontracting Receipt · confidence high

Rejection-only mapping is requested on a purchase or subcontracting receipt. Map remaining rejected stock as the main negative quantity. Clear rejected quantity and warehouse, set the main warehouse to the original rejected warehouse, copy quantity to `received_qty` and enable `return_qty_from_rejected_warehouse`.

**Conditions**

- Rejection-only mapping is requested on a purchase or subcontracting receipt.

**Edge cases**

- `stock_qty` is not reassigned from the remaining quantity in this mode.
- The serial numbers are not moved between the accepted and rejected fields here; serial tracking follows [E-CTL-TRADE-136](/kb/rules/e-ctl-trade-2/#e-ctl-trade-136) and [E-CTL-TRADE-137](/kb/rules/e-ctl-trade-2/#e-ctl-trade-137) unchanged.

**Open questions**

- The lines do not show whether a later step replaces the accepted-side serial numbers on a rejection-only return with the rejected ones.

**Evidence** [sales_and_purchase_return.py L946–957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L946-L957) `make_return_doc.update_item`; [sales_and_purchase_return.py L969–981](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L969-L981) `make_return_doc.update_item`; [sales_and_purchase_return.py L990–996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L990-L996) `make_return_doc.update_item`

---

<a id="e-ctl-trade-133"></a>

### E-CTL-TRADE-133 · Map debit item balances

`calculation` · trigger `called-by:make_return_doc` · applies to Purchase Invoice · confidence high

A purchase invoice item is returned against its supplier and original detail. Map remaining accepted and rejected conversions into a usable unit. Derive received quantity even for a debit without stock movement. Set stock units to previous stored returns minus original stored stock. Keep order, receipt, both detail links, rejected warehouse, original invoice item, withholding category and `apply_tds`.

**Conditions**

- A purchase invoice item is returned against its supplier and original detail.

**Steps**

1. Map remaining accepted and rejected conversions into a usable unit. Derive received quantity even for a debit without stock movement. Set stock units to previous stored returns minus original stored stock.
2. Keep order, receipt, both detail links, rejected warehouse, original invoice item, withholding category and `apply_tds`.

**Formula**

`received_qty` equals round(qty + `rejected_qty`, `received_qty` precision).

**Evidence** [sales_and_purchase_return.py L998–1024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L998-L1024) `make_return_doc.update_item`

---

<a id="e-ctl-trade-134"></a>

### E-CTL-TRADE-134 · Map delivery balances

`defaulting` · trigger `called-by:make_return_doc` · applies to Delivery Note · confidence high

A delivery row is mapped by original customer and detail. Map the remaining converted quantity and set stock quantity to stored returns minus original stock. Preserve order, invoice, order detail, expense account, cost center and target warehouse. Set `dn_detail` to the source row and replace warehouse only when configured.

**Conditions**

- A delivery row is mapped by original customer and detail.

**Settings**

- Company.`default_warehouse_for_sales_return` overrides the receiving location.

**Evidence** [sales_and_purchase_return.py L1026–1044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1026-L1044) `make_return_doc.update_item`; [sales_and_purchase_return.py L831–834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L831-L834) `make_return_doc`

---

<a id="e-ctl-trade-135"></a>

### E-CTL-TRADE-135 · Map credit item balances

`defaulting` · trigger `called-by:make_return_doc` · applies to Sales Invoice, POS Invoice · confidence high

The source is a sales or POS invoice row. Map remaining converted quantity by customer and detail and set stock units to prior stored returns minus original stock. Carry order, delivery, both detail links and expense account. Sales rows receive `sales_invoice_item`, withholding category and `apply_tds`. POS rows receive `pos_invoice_item`. Override warehouse only when configured.

**Conditions**

- The source is a sales or POS invoice row.

**Settings**

- Company.`default_warehouse_for_sales_return` supplies the override.

**Evidence** [sales_and_purchase_return.py L1045–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1045-L1069) `make_return_doc.update_item`; [sales_and_purchase_return.py L831–834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L831-L834) `make_return_doc`

---

<a id="e-ctl-trade-136"></a>

### E-CTL-TRADE-136 · Select return tracking format

`defaulting` · trigger `called-by:make_return_doc` · applies to sales and purchase returns · confidence high

The mapping examines the original bundle, direct serial and batch fields and `use_serial_batch_fields`. Clear direct fields for bundle-only rows. Enable direct fields when a serial or batch exists without a bundle and the flag is off. If both formats are enabled but incomplete, disable direct fields and clear both values. A serial suffices, or a batch alone for a nonserialized item. Only coded items using direct fields and tracking batches or serials undergo serial filtering.

**Conditions**

- The mapping examines the original bundle, direct serial and batch fields and `use_serial_batch_fields`.

**Steps**

1. Clear direct fields for bundle-only rows. Enable direct fields when a serial or batch exists without a bundle and the flag is off.
2. If both formats are enabled but incomplete, disable direct fields and clear both values. A serial suffices, or a batch alone for a nonserialized item.
3. Only coded items using direct fields and tracking batches or serials undergo serial filtering.

**Evidence** [sales_and_purchase_return.py L1071–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1071-L1099) `make_return_doc.update_item`; [sales_and_purchase_return.py L1101–1108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1101-L1108) `make_return_doc.has_complete_serial_batch_fields`

---

<a id="e-ctl-trade-137"></a>

### E-CTL-TRADE-137 · Remaining direct serials

`defaulting` · trigger `called-by:make_return_doc` · applies to sales and purchase returns · confidence high

On a return mapped with direct serial fields, the system handles `serial_no` and `rejected_serial_no` independently, each only when the original row has a value. For each field it collects the same field from submitted returns against the original whose row points to this original row (`dn_detail` for a delivery, otherwise the child type turned into an identifier), subtracts those serial numbers from the original set, and writes the difference to the target as a newline list. If nothing is left, the target is not touched, so it keeps the value copied by the mapping, including already returned numbers.

**Conditions**

- The row has an item code, direct serial and batch fields are on for the target, and the item tracks batches or serials.

**Edge cases**

- Set subtraction loses the original order and duplicates.
- Only the direct text fields of earlier returns are read here; serial numbers returned through bundles are not subtracted.
- Input lists may be separated by commas or newlines; blank entries are dropped.

**Evidence** [sales_and_purchase_return.py L1110–1127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1110-L1127) `make_return_doc.update_non_bundled_serial_nos`; [sales_and_purchase_return.py L1129–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1129-L1150) `make_return_doc.get_returned_non_bundled_serial_nos`; [sales_and_purchase_return.py L1091–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1091-L1099) `make_return_doc.update_item`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

---

<a id="e-ctl-trade-138"></a>

### E-CTL-TRADE-138 · Return cost lookup

`calculation` · trigger `called-by:get_rate_for_return (callers in E-CTL-TRADE-516 and E-CTL-TRADE-517)` · applies to sales and purchase returns · confidence high

Recover a missing `return_against` from the cached voucher. Use `purchase_receipt_item`, `purchase_invoice_item`, `dn_detail`, `sales_invoice_item` or `subcontracting_receipt_item` by type. POS Invoice also uses `sales_invoice_item` here. Prefer the packed return cost. Only if absent read one matching stock ledger value. For purchase invoices, purchase receipts and subcontracting receipts take `incoming_rate`. Otherwise take absolute value change per actual unit. The ordinary lookup includes cancelled rows and coerces an absent value to zero. Apply the location tests and final override in [E-CTL-TRADE-143](/kb/rules/e-ctl-trade-2/#e-ctl-trade-143) and [E-CTL-TRADE-518](/kb/rules/e-ctl-trade-5/#e-ctl-trade-518).

**Conditions**

- Recover a missing `return_against` from the cached voucher. Use `purchase_receipt_item`, `purchase_invoice_item`, `dn_detail`, `sales_invoice_item` or `subcontracting_receipt_item` by type. POS Invoice also uses `sales_invoice_item` here.

**Edge cases**

- The general lookup has no explicit ordering or zero-divisor protection.
- A packed-row result, including zero, suppresses the ledger lookup.
- For `POS Invoice` the original-row link read is `sales_invoice_item`.

**Formula**

Sales-side ledger rate equals abs(`stock_value_difference` / `actual_qty`).

**Evidence** [sales_and_purchase_return.py L1208–1237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1208-L1237) `get_rate_for_return`; [sales_and_purchase_return.py L1262–1265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1262-L1265) `get_rate_for_return`; [sales_and_purchase_return.py L1366–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1366-L1375) `get_return_against_item_fields`; [sales_and_purchase_return.py L1388–1430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1388-L1430) `get_filters`

---

<a id="e-ctl-trade-139"></a>

### E-CTL-TRADE-139 · Standalone expired batch

`calculation` · trigger `called-by:get_rate_for_return` · applies to Delivery Note, Sales Invoice · confidence high

Selling Settings enables `set_zero_rate_for_expired_batch`, the item has batch and expiry tracking and there is no original on this sales invoice or delivery. Read the detail batch. Only when posting date strictly follows a populated expiry date, persist zero `incoming_rate` on the item and return zero immediately. Missing expiry or same-day posting keeps normal valuation.

**Conditions**

- Selling Settings enables `set_zero_rate_for_expired_batch`, the item has batch and expiry tracking and there is no original on this sales invoice or delivery.

**Settings**

- Selling Settings.`set_zero_rate_for_expired_batch` activates the override.

**Edge cases**

- The expiry comparison accesses the ledger argument directly when a batch exists.

**Formula**

Eligible expired rate equals zero.

**Evidence** [sales_and_purchase_return.py L1239–1260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1239-L1260) `get_rate_for_return`; [sales_and_purchase_return.py L1972–1983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1972-L1983) `is_batch_expired`

---

<a id="e-ctl-trade-140"></a>

### E-CTL-TRADE-140 · Sales return cost fallback

`calculation` · trigger `called-by:get_rate_for_return` · applies to Sales Invoice, Delivery Note · confidence high

After the packed or ledger lookup, a `Sales Invoice` or `Delivery Note` that has no nonzero rate, or no original, replaces the rate with the `incoming_rate` stored on the row named by `voucher_detail_no`. Only when that is empty (null) and a ledger row was supplied does the system compute an incoming rate from the ledger item, warehouse, date, time, actual quantity, bundle, company and voucher, without demanding a rate. If the rate is still empty or zero, it uses the `rate` field of the named row (the selling rate as entered) unless that row has `allow_zero_valuation_rate`. When the caller passes a document row instead of a row name, both row reads find nothing and the result can be empty.

**Conditions**

- The voucher type is `Sales Invoice` or `Delivery Note`.

**Steps**

1. Replace the lookup with the item's `incoming_rate`. Only when that is null and a ledger row exists request incoming value using ledger item, warehouse, date, time, actual quantity, bundle, company and voucher without demanding a rate.
2. For any still false rate use the row selling rate if details exist and `allow_zero_valuation_rate` is off. Otherwise retain the result.

**Edge cases**

- A read of a child table with no row name returns nothing, because the database helper runs a query only when a filter is given.
- A zero rate from the packed lookup is also replaced by these fallbacks.

**Formula**

Final fallback = numeric `rate` of the row when zero valuation is not allowed.

**Evidence** [sales_and_purchase_return.py L1262–1292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1262-L1292) `get_rate_for_return`; [database.py L687–729](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L687-L729) `Database.get_values`

---

<a id="e-ctl-trade-141"></a>

### E-CTL-TRADE-141 · Packed reversal blend

`calculation` · trigger `called-by:get_rate_for_returned_packed_item` · applies to Packed Item · confidence high

For a return that has an original and is a `Delivery Note` or `Sales Invoice`, the rate of a packed component is a weighted blend of the rates of the delivered packed rows it reverses. If the caller supplies a row, it counts only when it is a `Packed Item`. Otherwise the system reads the return packed rows with the ledger row parent detail and item and a nonzero `qty`, matched by bundle, or by warehouse when the ledger row has no bundle. Each row with a `return_against_packed_item` link is weighted by its absolute `qty`, or one when zero. If there is no weight or no delivered rate, the lookup yields nothing and the ledger lookup is used; otherwise delivered rows without a rate count as zero.

**Conditions**

- Only a linked Delivery Note or Sales Invoice qualifies. A supplied item must be a Packed Item, otherwise without an item query nonzero packed rows matching ledger detail, component and bundle or warehouse when unbundled.

**Edge cases**

- Two return rows pointing to the same delivered row keep only the later weight.
- Without a document row the lookup needs a ledger row.

**Formula**

Rate equals sum of weight × rate divided by sum of weights.

**Evidence** [sales_and_purchase_return.py L1295–1309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1295-L1309) `get_rate_for_returned_packed_item`; [sales_and_purchase_return.py L1312–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1312-L1334) `get_returned_qty_by_delivered_packed_item`; [packed_item.py L340–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L340-L344) `get_location_filters`

---

<a id="e-ctl-trade-142"></a>

### E-CTL-TRADE-142 · Delivered component rate

`calculation` · trigger `called-by:get_delivered_packed_item_rates` · applies to Packed Item · confidence high

Match requested packed names to active stock movements for the specified voucher type and number, same parent voucher, parent detail and component. Require equal bundle links or, for a blank packed bundle, equal warehouses. Return a dictionary keyed by packed row with a null divisor at zero quantity.

**Conditions**

- Match requested packed names to active stock movements for the specified voucher type and number, same parent voucher, parent detail and component.

**Edge cases**

- If a packed row matches several ledger entries, the last one returned wins; the query sets no order.
- A packed row whose ledger quantity is zero gets an empty rate, which the blend counts as zero.

**Formula**

Rate equals abs(`stock_value_difference` / `actual_qty`) for nonzero movement.

**Evidence** [sales_and_purchase_return.py L1337–1363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1337-L1363) `get_delivered_packed_item_rates`

---

<a id="e-ctl-trade-143"></a>

### E-CTL-TRADE-143 · Original ledger filters

`defaulting` · trigger `called-by:get_filters inside get_rate_for_return` · applies to sales and purchase returns · confidence high

The original stock movement is searched by voucher type, original document number and item. The link to the original row is read from the supplied row, or else from the stored return row, and added as `voucher_detail_no` only when present. On purchase receipts, purchase invoices and subcontracting receipts, when a row or ledger warehouse is known and the link exists, the accepted and rejected warehouses of the submitted original row are fetched; the warehouse compared is that of the supplied row, taking the rejected warehouse when accepted quantity is zero and rejected quantity is not, and otherwise the ledger warehouse. A warehouse filter is added only if it is in that list. For a linked `Subcontracting Receipt`, if the compared warehouse equals the main warehouse of the return row, the filter is then overridden as in [E-CTL-TRADE-518](/kb/rules/e-ctl-trade-5/#e-ctl-trade-518).

**Conditions**

- The type, original number and item always apply.

**Edge cases**

- The base filter does not exclude cancelled movements.
- The return type is also the ledger voucher type, since a return and its original have the same type.
- A supplied document row replaces the warehouse of the ledger row when choosing the location filter.
- Without a referenced row no location filter is added and any entry of the item in the original can match.

**Evidence** [sales_and_purchase_return.py L1378–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1378-L1416) `get_filters`; [sales_and_purchase_return.py L1453–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1453-L1467) `get_warehouses_for_return`; [sales_and_purchase_return.py L1417–1430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1417-L1430) `get_filters`; [sales_and_purchase_return.py L1433–1441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1433-L1441) `get_subcontracting_return_warehouse`; [sales_and_purchase_return.py L1444–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1444-L1450) `is_rejected_subcontracting_return`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-ctl-trade-145"></a>

### E-CTL-TRADE-145 · Prior serial numbers

`calculation` · trigger `called-by:make_installation_note (Delivery Note) and get_pos_returned_serial_nos (POS Invoice serial availability)` · applies to sales and purchase returns · confidence high

Select submitted returns for the original and child link, using `dn_detail` for Delivery Note Item. Optionally omit `ignore_voucher_detail_no`. Rejected bundle queries additionally require positive `rejected_qty`. Default to the ordinary bundle and serial field. For rejection read `rejected_serial_no` instead. Append parsed old values only when the requested bundle is absent. Extend with serials retrieved from the collected ordinary bundle IDs. Derive the ordinary reference by lowercasing the child type and replacing spaces and hyphens with underscores. Append an ordinary bundle lookup per result including nulls. Any results cause expansion by parent membership in that list, ordered by entry index without a populated serial or status restriction. Keep duplicates.

**Conditions**

- Select submitted returns for the original and child link, using `dn_detail` for Delivery Note Item. Optionally omit `ignore_voucher_detail_no`. Rejected bundle queries additionally require positive `rejected_qty`.

**Edge cases**

- In rejected mode the collected values are read from `serial_and_batch_bundle`, which that query does not select, so serial numbers held in rejected bundles are not returned.
- The installation note removes these numbers from the valid serials of the delivery row.
- Duplicates are kept.

**Formula**

Result combines direct serials and serials expanded from collected bundles.

**Evidence** [sales_and_purchase_return.py L1470–1517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1470-L1517) `get_returned_serial_nos`; [serial_batch_bundle.py L705–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L705-L718) `get_serial_nos`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [__init__.py L863–865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L863-L865) `scrub`; [delivery_note.py L1728–1730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1728-L1730) `make_installation_note`; [serial_and_batch_bundle.py L3580–3587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3580-L3587) `get_pos_returned_serial_nos`

---

<a id="e-ctl-trade-146"></a>

### E-CTL-TRADE-146 · Prior batch consumption

`calculation` · trigger `api: none found; the function get_returned_batches has no caller in the application` · applies to sales and purchase returns · confidence high

This helper reports batch quantities of earlier returns of one original row. It reads submitted returns against the original whose row points to the given child row (the link identifier is built from the child type, with `dn_detail` for `Delivery Note Item`), optionally excluding one ignored row and, for the rejected bundle field, only rows with positive `rejected_qty`. It selects the requested bundle field (the ordinary one by default), `batch_no` and `stock_qty`. A row with a batch and no value in the requested bundle field contributes its stock quantity, and only the first such row per batch counts. Bundle contents are then laid over these as in [E-CTL-TRADE-427](/kb/rules/e-ctl-trade-4/#e-ctl-trade-427).

**Conditions**

- Returns must be submitted and against the given parent document.

**Edge cases**

- The stock quantity kept is the stored value with its sign.
- The search of the application found no caller of this helper.

**Evidence** [sales_and_purchase_return.py L1520–1560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1520-L1560) `get_returned_batches`

---

<a id="e-ctl-trade-147"></a>

### E-CTL-TRADE-147 · Require return tracking availability

`validation` · trigger `called-by:available_serial_batch_for_return` · applies to sales and purchase returns · confidence high

The caller supplies a link field, child type, references and optional rejection flag defaulting false. Resolve bundles and aggregate availability. The lookup alone returns an empty mapping without bundles. The requiring wrapper refuses an empty mapping but does not inspect individual balances.

**Conditions**

- The caller supplies a link field, child type, references and optional rejection flag defaulting false.

**Refused when**

- When the resulting mapping is empty, report that no serial or batch selection is available.

**Evidence** [sales_and_purchase_return.py L1563–1568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1563-L1568) `available_serial_batch_for_return`; [sales_and_purchase_return.py L1571–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1571-L1577) `get_available_serial_batches`

---

<a id="e-ctl-trade-148"></a>

### E-CTL-TRADE-148 · Origin keys for tracked units

`defaulting` · trigger `called-by:get_serial_batches_based_on_bundle` · applies to sales and purchase returns · confidence high

For the chosen bundles, only submitted entries are read, ordered by bundle creation and then entry index. Each entry is keyed by the row name of its bundle (`voucher_detail_no`). If the bundle belongs to a return voucher, the key is instead the value of the requested link field on that return item row. When the caller works on `Packed Item` rows and the key is still empty, the link field is looked up on the packed row with that parent detail and item, then on the packed row of that name; for a delivery the key then becomes the `dn_detail` of that delivery row, and for a sales invoice its `sales_invoice_item`. Keys for packed rows are always paired with the item code.

**Conditions**

- Bundle names come from [E-CTL-TRADE-150](/kb/rules/e-ctl-trade-2/#e-ctl-trade-150) and [E-CTL-TRADE-151](/kb/rules/e-ctl-trade-2/#e-ctl-trade-151).

**Edge cases**

- The delivery and sales invoice translation happens only when the first key was empty.

**Evidence** [sales_and_purchase_return.py L1580–1622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1580-L1622) `get_serial_batches_based_on_bundle`

---

<a id="e-ctl-trade-149"></a>

### E-CTL-TRADE-149 · Tracking availability balances

`calculation` · trigger `called-by:get_serial_batches_based_on_bundle` · applies to sales and purchase returns · confidence high

Sales Invoice and Delivery Note quantities reverse sign here. Other types retain entry signs. Accumulate total quantity per key. Add signed quantity by serial when present, otherwise by batch when present. Save the last `incoming_rate` seen for each such identifier. Untracked entries affect only total.

**Conditions**

- Sales Invoice and Delivery Note quantities reverse sign here. Other types retain entry signs.

**Edge cases**

- Only `Sales Invoice` and `Delivery Note` entry quantities are reversed; `POS Invoice` entries keep their sign.
- An entry with a serial number is not also counted under its batch.
- The valuation kept is the last entry read, in bundle creation order.

**Formula**

Available quantity equals the sum of normalized signed entry quantities.

**Evidence** [sales_and_purchase_return.py L1623–1646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1623-L1646) `get_serial_batches_based_on_bundle`

---

<a id="e-ctl-trade-150"></a>

### E-CTL-TRADE-150 · Bundle reference expansion

`defaulting` · trigger `called-by:get_serial_and_batch_bundle` · applies to sales and purchase returns · confidence high

Start from submitted rows named in `reference_ids` with a populated ordinary or requested rejection bundle. For Packed Item extend the supplied list in place with submitted delivery and sales rows pointing to the originals. Query by the caller's field and return matching IDs directly. If no original bundle exists return an empty mapping. Otherwise for ordinary nonpacked selection also append submitted bundles on rows pointing to those references.

**Conditions**

- Start from submitted rows named in `reference_ids` with a populated ordinary or requested rejection bundle.

**Steps**

1. For Packed Item extend the supplied list in place with submitted delivery and sales rows pointing to the originals. Query by the caller's field and return matching IDs directly.
2. If no original bundle exists return an empty mapping. Otherwise for ordinary nonpacked selection also append submitted bundles on rows pointing to those references.

**Evidence** [sales_and_purchase_return.py L1649–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1649-L1684) `get_serial_and_batch_bundle`; [sales_and_purchase_return.py L1716–1729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1716-L1729) `get_filters_for_packed_item`

---

<a id="e-ctl-trade-151"></a>

### E-CTL-TRADE-151 · Bundles returning rejected stock

`defaulting` · trigger `called-by:get_serial_and_batch_bundle` · applies to sales and purchase returns · confidence high

Rejected mode has initial submitted rejection bundles and the type is not Packed Item. Fetch linked submitted rows without requiring rejection bundles. Skip rows missing both links. On Purchase Receipt Item read `return_qty_from_rejected_warehouse` and use the ordinary bundle when flagged. Otherwise append the rejection bundle, even if empty.

**Conditions**

- Rejected mode has initial submitted rejection bundles and the type is not Packed Item.

**Edge cases**

- The rejected-warehouse flag is read only for `Purchase Receipt Item`, so a flagged `Subcontracting Receipt` return row contributes its rejected bundle field, which can be empty.
- If no original row has a rejected bundle, nothing is returned even when earlier returns have bundles.

**Evidence** [sales_and_purchase_return.py L1649–1664](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1649-L1664) `get_serial_and_batch_bundle`; [sales_and_purchase_return.py L1666–1677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1666-L1677) `get_serial_and_batch_bundle`; [sales_and_purchase_return.py L1685–1713](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1685-L1713) `get_serial_and_batch_bundle`

---

<a id="e-ctl-trade-152"></a>

### E-CTL-TRADE-152 · Pick serials for a return

`defaulting` · trigger `called-by:filter_serial_batches` · applies to sales and purchase returns · confidence high

Default to `stock_qty` or quantity when the requested field is unsupported, and to the ordinary warehouse. A populated serial map takes priority over batches. Use absolute requested bundle units and carry both valuation maps. Keep serials with any nonzero balance. On purchase invoices and purchase or subcontracting receipts intersect with Serial No records currently in the warehouse. If too many remain, take the first integer quantity and sort that slice only. Otherwise keep available order. Convert a rejected request to stock units at row stock precision first. No warehouse ordering is explicitly requested.

**Conditions**

- Default to `stock_qty` or quantity when the requested field is unsupported, and to the ordinary warehouse. A populated serial map takes priority over batches.

**Edge cases**

- Even a serial map containing only zero balances prevents batch fallback.
- Fewer serial numbers than required, or none, raises no error here; the bundle builder of [E-CTL-TRADE-431](/kb/rules/e-ctl-trade-4/#e-ctl-trade-431) then decides.
- Negative serial balances count as available because only zero is excluded.

**Evidence** [sales_and_purchase_return.py L1732–1768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1732-L1768) `filter_serial_batches`; [sales_and_purchase_return.py L1885–1888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1885-L1888) `get_available_serial_nos`; [sales_and_purchase_return.py L1875–1882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1875-L1882) `get_return_bundle_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

---

<a id="e-ctl-trade-153"></a>

### E-CTL-TRADE-153 · Allocate available batches

`calculation` · trigger `called-by:filter_serial_batches` · applies to sales and purchase returns · confidence high

Only use batches without a serial map. Stop when absolute demand is satisfied. In map order negate balances for internal customers and skip nonpositive candidates. For purchase invoices and purchase or subcontracting receipts cap each candidate at warehouse stock level at posting date and time. Remember the last candidate made unavailable by this cap. Take the lesser of positive availability and remaining demand. Partial allocations are returned even with a shortfall. Stock-level mode combines batch and direct ledger balances and applies reservation adjustments without subtracting POS holds or applying the later-entry check. Retain positive balances at stock ledger movement precision and sum matching batches for a populated batch and warehouse.

**Conditions**

- Only use batches without a serial map. Stop when absolute demand is satisfied.

**Steps**

1. In map order negate balances for internal customers and skip nonpositive candidates. For purchase invoices and purchase or subcontracting receipts cap each candidate at warehouse stock level at posting date and time. Remember the last candidate made unavailable by this cap.
2. Take the lesser of positive availability and remaining demand. Partial allocations are returned even with a shortfall.

**Refused when**

- When a warehouse cap eliminated a candidate and nothing was allocated, refuse and identify the last unavailable batch and warehouse.

**Formula**

Take equals min(`batch_qty`, remaining units).

**Evidence** [sales_and_purchase_return.py L1732–1744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1732-L1744) `filter_serial_batches`; [sales_and_purchase_return.py L1754–1754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1754-L1754) `filter_serial_batches`; [sales_and_purchase_return.py L1769–1801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1769-L1801) `filter_serial_batches`; [sales_and_purchase_return.py L1815–1822](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1815-L1822) `get_available_batch_qty`; [serial_and_batch_bundle.py L3829–3844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3829-L3844) `get_batch_qty_for_stock`; [serial_and_batch_bundle.py L3860–3913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3860-L3913) `get_auto_batch_nos`

---

<a id="e-ctl-trade-154"></a>

### E-CTL-TRADE-154 · Consume tracking picks

`state` · trigger `called-by:remove_picked_serial_batches` · applies to sales and purchase returns · confidence high

Later return rows reuse the same availability object. Remove picked serials if present. Subtract picked batch quantities, adding instead for internal customers, then round each result at Serial and Batch Entry quantity precision.

**Conditions**

- Later return rows reuse the same availability object.

**Formula**

New balance equals round(old balance minus sign × pick), where internal customer sign is negative and other sign positive.

**Evidence** [sales_and_purchase_return.py L1804–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1804-L1812) `remove_picked_serial_batches`

---

<a id="e-ctl-trade-155"></a>

### E-CTL-TRADE-155 · Draft a return bundle

`defaulting` · trigger `called-by:make_serial_batch_bundle_for_return` · applies to sales and purchase returns · confidence high

Default warehouse to the row warehouse and quantity field to `stock_qty`, falling back to quantity if unsupported. Require the selected raw quantity. Use inward direction for sales, POS and delivery and outward otherwise. An internal customer forces outward at `target_warehouse`. Create without submission using item, selected serials and batches and their valuations, posting timestamp, company, voucher and detail. Use signed field value except that `rejected_qty` is converted to stock units as quantity times `conversion_factor`, rounded at `stock_qty` precision. Return the new name. The builder returns an empty mapping if it produces no entries, so the resulting name can be null. Blank a cancelled voucher link before saving. A nonzero outward total must cover nonzero demand after separately rounding both magnitudes at bundle total precision.

**Conditions**

- Default warehouse to the row warehouse and quantity field to `stock_qty`, falling back to quantity if unsupported. Require the selected raw quantity.

**Steps**

1. Use inward direction for sales, POS and delivery and outward otherwise. An internal customer forces outward at `target_warehouse`.
2. Create without submission using item, selected serials and batches and their valuations, posting timestamp, company, voucher and detail. Use signed field value except convert `rejected_qty` through `get_stock_qty`. Return the new name.

**Refused when**

- Refuse a false selected quantity and identify the item requiring units.
- After saving, an outward shortfall in the rounded comparison requires more warehouse stock.

**Evidence** [sales_and_purchase_return.py L1825–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1825-L1872) `make_serial_batch_bundle_for_return`; [sales_and_purchase_return.py L1875–1882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1875-L1882) `get_return_bundle_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [serial_batch_bundle.py L1285–1292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1285-L1292) `SerialBatchCreation.set_other_details`; [serial_batch_bundle.py L1354–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1354-L1380) `SerialBatchCreation.make_serial_and_batch_bundle`; [serial_batch_bundle.py L1415–1424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1415-L1424) `SerialBatchCreation.validate_qty`

---

<a id="e-ctl-trade-156"></a>

### E-CTL-TRADE-156 · Payment data authorization

`permission` · trigger `api:erpnext.controllers.sales_and_purchase_return.get_payment_data; client (POS return payment filling)` · applies to Sales Invoice, POS Invoice · confidence high

Resolve parent type from a payment with the supplied parent name. No match returns an empty list before authorization. Allow Sales Invoice and POS Invoice only. Check document permission before returning `mode_of_payment` and amount for all payment rows with that parent name.

**Conditions**

- Resolve parent type from a payment with the supplied parent name. No match returns an empty list before authorization.

**Refused when**

- Reject any other parent type as unauthorized.
- The permission gate refuses users lacking access to the resolved invoice.

**Evidence** [sales_and_purchase_return.py L1896–1909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1896-L1909) `get_payment_data`; [sales_and_purchase_return.py L1892–1892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1892-L1892) `<module>`

---

<a id="e-ctl-trade-157"></a>

### E-CTL-TRADE-157 · Return query authorization

`permission` · trigger `called-by:validate_returnable_invoice` · applies to Sales Invoice, POS Invoice · confidence high

An invoice query supplies a document type and invoice name. Accept only Sales Invoice or POS Invoice and require permission for the specified document. This gate performs no status check.

**Conditions**

- An invoice query supplies a document type and invoice name.

**Refused when**

- Reject an unsupported document type with a permission error.
- Deny access if the permission check on the invoice fails.

**Evidence** [sales_and_purchase_return.py L1912–1916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1912-L1916) `validate_returnable_invoice`; [sales_and_purchase_return.py L1892–1892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1892-L1892) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-158"></a>

### E-CTL-TRADE-158 · Invoice detail return query

`integration` · trigger `api:erpnext.controllers.sales_and_purchase_return.get_invoice_item_returned_qty; client (point of sale past order summary)` · applies to Sales Invoice, POS Invoice · confidence high

The invoice screen asks how much of one invoice row has been returned. The caller supplies the document type, the invoice, the customer and the row name. `validate_returnable_invoice` runs first. Only when the invoice is submitted and is not itself a return does the server answer. It returns the aggregate of [E-CTL-TRADE-119](/kb/rules/e-ctl-trade-1/#e-ctl-trade-119), which sums the absolute row quantities of the submitted returns made against this invoice for that customer and that row. In every other state it returns no value.

**Conditions**

- Run `validate_returnable_invoice` first. Only a submitted invoice that is not a return qualifies.

**Evidence** [sales_and_purchase_return.py L1920–1925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1920-L1925) `get_invoice_item_returned_qty`; [sales_and_purchase_return.py L769–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L769-L781) `get_returned_qty_map_for_row`

---

<a id="e-ctl-trade-159"></a>

### E-CTL-TRADE-159 · Invoice returnability query

`state` · trigger `api:erpnext.controllers.sales_and_purchase_return.is_invoice_returnable; client (point of sale return button)` · applies to Sales Invoice, POS Invoice · confidence high

The point of sale asks whether an invoice can still be returned. After authorization a return invoice or a draft gives false. Otherwise the server takes every row of the invoice and compares its quantity, by exact equality, with the sum of absolute quantities returned for that row in submitted returns against this invoice for the same customer. The answer is true when at least one row differs, and false when every row matches exactly or the invoice has no rows.

**Conditions**

- After authorization reject returns and draft invoices with a false result.

**Edge cases**

- A cancelled invoice is not excluded by the status test.
- A row with no returns has an empty returned quantity, which is unequal to its quantity, so the invoice counts as returnable.
- An over-returned row is also unequal and keeps the invoice returnable.
- Quantities are compared in transaction units, with no conversion to stock units and no rounding tolerance.

**Evidence** [sales_and_purchase_return.py L1929–1946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1929-L1946) `is_invoice_returnable`; [sales_and_purchase_return.py L731–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L731-L739) `get_returned_qty_map_for_row`; [sales_and_purchase_return.py L747–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L747-L781) `get_returned_qty_map_for_row`

---

<a id="e-ctl-trade-160"></a>

### E-CTL-TRADE-160 · Find consolidated sale detail

`integration` · trigger `called-by:POSInvoice consolidated credit note mapping` · applies to Sales Invoice Item · confidence high

The invoice is not a return and its item matches both POS invoice and POS detail. Return the first matching sales item name without status or ordering restrictions. No match and any caught exception both give no result.

**Conditions**

- The invoice is not a return and its item matches both POS invoice and POS detail.

**Edge cases**

- The point of sale invoice builds its credit note rows with this lookup, passing the invoice it returns against and the original point of sale row.

**Evidence** [sales_and_purchase_return.py L1949–1969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1949-L1969) `get_sales_invoice_item_from_consolidated_invoice`; [pos_invoice.py L348–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L348-L355) `POSInvoice.create_return_sales_invoice`

---

<a id="e-ctl-trade-161"></a>

### E-CTL-TRADE-161 · Sales price permissions

`permission` · trigger `called-by:SellingController.__setup__` · applies to selling transactions · confidence high

Selling setup ignores field permission levels for `selling_price_list` and `price_list_currency`. It grants no other field exemption here.

**Evidence** [selling_controller.py L26–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L26-L27) `SellingController.__setup__`

---

<a id="e-ctl-trade-162"></a>

### E-CTL-TRADE-162 · Draft availability refresh

`defaulting` · trigger `onload` · applies to selling transactions · confidence high

A quotation, order, delivery or sales invoice is draft and has no action attribute. After inherited loading update both ordinary and packed rows with bin details for the item, warehouse and company including child warehouses. Other states skip this lookup. Sum `projected_qty`, `actual_qty` and `reserved_qty` by item over the warehouse and its descendants, fetched in tree order without permission filtering. Use zero for absent sums or no warehouse. With a company also set `company_total_stock` to the sum of actual units across bins joined to that company's warehouses, even without a selected warehouse. This sum can be null.

**Conditions**

- A quotation, order, delivery or sales invoice is draft and has no action attribute.

**Evidence** [selling_controller.py L29–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L29-L43) `SellingController.onload`; [get_item_details.py L1944–1971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1944-L1971) `_get_bin_details`; [get_item_details.py L1974–1984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1974-L1984) `get_company_total_stock`; [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`

---

<a id="e-ctl-trade-163"></a>

### E-CTL-TRADE-163 · Sales inspection and terms defaults

`defaulting` · trigger `onload` · applies to selling transactions · confidence high

Submitted delivery notes and sales invoices receive the inspection flag. Drafts with company and no terms text qualify for terms defaults. Expose `allow_to_make_qc_after_submission` from Stock Settings for qualifying submitted forms. For qualifying drafts keep an existing template or take `default_selling_terms` and display missing terms only when the template exists, is enabled and supports selling. Render using document context. Template or argument errors leave the text empty with an orange alert. A permission failure discards new messages and alerts about template access. Rendering first requires read permission on the template and then checks it again for being enabled and applicable. A template whose text contains a dot followed by two underscores is refused outright, and this refusal is not caught, so it stops the form load. A template with no text leaves the terms empty.

**Conditions**

- Submitted delivery notes and sales invoices receive the inspection flag. Drafts with company and no terms text qualify for terms defaults.

**Settings**

- Stock Settings.`allow_to_make_quality_inspection_after_purchase_or_delivery` supplies the flag.
- Company.`default_selling_terms` supplies the template.

**Refused when**

- A template whose text reaches for a double-underscore attribute is refused as an illegal template, even while a draft is only being loaded.

**Evidence** [selling_controller.py L45–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L45-L58) `SellingController.onload`; [accounts_controller.py L915–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L915-L935) `AccountsController.set_missing_terms`; [accounts_controller.py L937–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L937-L950) `AccountsController.set_missing_terms_for_display`; [terms_and_conditions.py L45–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L45-L60) `get_terms_and_conditions`

---

<a id="e-ctl-trade-164"></a>

### E-CTL-TRADE-164 · Selling validation order

`validation` · trigger `validate` · applies to selling transactions · confidence high

The selling controller validates the transaction. Validate sales terms before inherited validation, then customer, item eligibility and units. Skip maximum discount only for debit notes or returns. Check prices and set stock units, purchase references, gross profit, income defaults and address text. Check price geography, duplicates and target locations, then reservation locations for Sales Invoice. Check recurring dates and sample retention before setting bundles separately for each populated item and packing table. The inherited validation includes the accounts controller step that computes incoming costs (`set_incoming_rate`, [E-CTL-TRADE-193](/kb/rules/e-ctl-trade-2/#e-ctl-trade-193)), so costs are already filled when the price floor is tested. The terms refusals are [E-CTL-TRADE-380](/kb/rules/e-ctl-trade-4/#e-ctl-trade-380), the unit refusal is [E-CTL-TRADE-381](/kb/rules/e-ctl-trade-4/#e-ctl-trade-381) and the income account default is [E-CTL-TRADE-224](/kb/rules/e-ctl-trade-2/#e-ctl-trade-224).

**Conditions**

- The selling controller validates the transaction.

**Steps**

1. Validate sales terms before inherited validation, then customer, item eligibility and units. Skip maximum discount only for debit notes or returns. Check prices and set stock units, purchase references, gross profit, income defaults and address text.
2. Check price geography, duplicates and target locations, then reservation locations for Sales Invoice. Check recurring dates and sample retention before setting bundles separately for each populated item and packing table.

**Evidence** [selling_controller.py L60–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L60-L83) `SellingController.validate`; [accounts_controller.py L303–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L303-L343) `AccountsController.validate`

---

<a id="e-ctl-trade-165"></a>

### E-CTL-TRADE-165 · Refresh commissions on edits

`automation` · trigger `before_update_after_submit` · applies to selling transactions · confidence high

Skip when `sales_team` exists and its child table is unchanged. Otherwise calculate commission first and team contribution second. Missing table metadata does not by itself cause this early exit. A new document or different row count fails equality. Compare rows by position and dates as strings, ignoring creation, modification time and modifier.

**Conditions**

- Skip when `sales_team` exists and its child table is unchanged.

**Edge cases**

- An edit after submission that changes only the sales partner or the commission rate, and leaves a `sales_team` table unchanged, does not recalculate the commission or the team amounts.

**Evidence** [selling_controller.py L85–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L85-L90) `SellingController.before_update_after_submit`; [document.py L1198–1225](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1198-L1225) `Document.is_child_table_same`

---

<a id="e-ctl-trade-166"></a>

### E-CTL-TRADE-166 · Reserved delivery warehouse

`validation` · trigger `validate` · applies to selling transactions · confidence high

Exclude returns and sales invoices without stock movement. Require both an order reference and `so_detail`, using `against_sales_order` for delivery and `sales_order` otherwise. Find submitted Sales Order reservations by detail where `delivered_qty` is below `reserved_qty`. Group by detail and warehouse ordered by earliest creation. Without reservations keep the row. Fill a missing warehouse with the first and allow any listed warehouse. Delivery Note validation invokes the same check separately.

**Conditions**

- Exclude returns and sales invoices without stock movement. Require both an order reference and `so_detail`, using `against_sales_order` for delivery and `sales_order` otherwise.

**Refused when**

- Reject a selected warehouse outside the list and show the reserved locations for that item.

**Edge cases**

- Only rows of the items table are checked or given a warehouse. Packed bundle components are not looked at here.
- A reservation counts whatever item it was made for, because the lookup filters on the order detail only.

**Evidence** [selling_controller.py L92–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L92-L118) `SellingController.validate_against_stock_reservation_entries`; [selling_controller.py L1687–1709](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1687-L1709) `get_reserved_warehouses_by_order_row`; [selling_controller.py L77–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L77-L78) `SellingController.validate`; [delivery_note.py L336–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L336-L336) `DeliveryNote.validate`

---

<a id="e-ctl-trade-167"></a>

### E-CTL-TRADE-167 · Price list geography

`validation` · trigger `validate` · applies to selling transactions · confidence high

Skip returns, missing billing address, missing price list or missing country. Read country from `customer_address`. A list without country rows is unrestricted. Otherwise the country must belong to its Price List Country children.

**Conditions**

- Skip returns, missing billing address, missing price list or missing country.

**Refused when**

- Reject an unlisted address country for a restricted list, identifying both list and country.

**Evidence** [selling_controller.py L120–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L120-L127) `SellingController.validate_price_list_country`; [price_list.py L161–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L161-L173) `validate_price_list_country`

---

<a id="e-ctl-trade-168"></a>

### E-CTL-TRADE-168 · Standalone serial ownership

`validation` · trigger `on_submit` · applies to Delivery Note, Sales Invoice · confidence high

Only sales invoice and delivery returns without `return_against` and with item bundles qualify. Collect populated serials from bundle entries. Compare assigned customers only, ignoring absent assignments and empty selections. This runs on submission, for Sales Invoice only with `update_stock` equal to one.

**Conditions**

- Only sales invoice and delivery returns without `return_against` and with item bundles qualify.
- Sales Invoice must update stock.

**Refused when**

- Refuse any serial assigned to another customer and name the owner required for the return.

**Edge cases**

- Only the bundles of rows in the items table are read. Serial numbers on packed bundle components are not checked.

**Evidence** [selling_controller.py L129–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L129-L159) `SellingController.validate_standalone_serial_nos_customer`; [delivery_note.py L521–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L521-L536) `DeliveryNote.on_submit`; [sales_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L599) `SalesInvoice.on_submit`

---

<a id="e-ctl-trade-169"></a>

### E-CTL-TRADE-169 · Sales default order

`defaulting` · trigger `called-by:SellingController.set_missing_values` · applies to selling transactions · confidence high

Inherited defaults run with `for_validate` first. Resolve lead or customer details, set selling price list currency then missing item values with the same validation flag. Finally fill `company_contact_person` from cached company settings only if company is present, the field exists and is empty.

**Conditions**

- Inherited defaults run with `for_validate` first.

**Settings**

- Company.`default_sales_contact` supplies the fallback.

**Evidence** [selling_controller.py L161–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L161-L167) `SellingController.set_missing_values`; [selling_controller.py L223–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L223-L225) `SellingController.set_price_list_and_item_details`; [selling_controller.py L227–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L227-L232) `SellingController.set_company_contact_person`

---

<a id="e-ctl-trade-170"></a>

### E-CTL-TRADE-170 · Party data precedence

`defaulting` · trigger `called-by:SellingController.set_missing_lead_customer_details` · applies to selling transactions · confidence high

Prefer an explicit customer. For named opportunities treat Customer as customer and other origins as lead. Named quotations support Customer or Lead targets only. For customers request details with document, company, posting date, addresses, contact and permission bypass. Request payment terms only when company changed. Drop team data without a team field and `commission_rate` when a partner exists. Fill gaps and refresh contacts. For leads fill gaps with company and document context using transaction date before posting date. Otherwise leave party data alone. The contact fields are refreshed only when the contact person has changed. Unless permissions are ignored, the customer lookup checks access to the customer and whether the customer is allowed for the company, and the lead lookup checks access to the lead.

**Conditions**

- Prefer an explicit customer. For named opportunities treat Customer as customer and other origins as lead. Named quotations support Customer or Lead targets only.

**Steps**

1. For customers request details with document, company, posting date, addresses, contact and permission bypass. Request payment terms only when company changed. Drop team data without a team field and `commission_rate` when a partner exists. Fill gaps and refresh contacts.
2. For leads fill gaps with company and document context using transaction date before posting date. Otherwise leave party data alone.

**Refused when**

- The customer lookup is refused when permissions are not ignored and the user lacks select or read access to the customer, or the customer is restricted from the company.
- The lead lookup is refused when the user lacks permission on the lead.

**Evidence** [selling_controller.py L169–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L169-L217) `SellingController.set_missing_lead_customer_details`; [party.py L164–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L164-L167) `_get_party_details`; [lead.py L492–494](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L492-L494) `get_lead_details`; [transaction_base.py L354–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L354-L361) `TransactionBase.set_contact_details`

---

<a id="e-ctl-trade-171"></a>

### E-CTL-TRADE-171 · Sales tax template

`defaulting` · trigger `called-by:SellingController.set_missing_lead_customer_details` · applies to selling transactions · confidence high

A sales template is selected, taxes are empty and `for_validate` is false. Append each Sales Taxes and Charges Template row. Do not replace existing rows or load the template here during validation. The template is copied row by row with the framework default fields and child linkage fields removed.

**Conditions**

- A sales template is selected, taxes are empty and `for_validate` is false.

**Edge cases**

- The loader also checks that the master type is a permitted tax template type, as described in [E-CTL-TRADE-471](/kb/rules/e-ctl-trade-4/#e-ctl-trade-471).

**Evidence** [selling_controller.py L218–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L218-L221) `SellingController.set_missing_lead_customer_details`; [accounts_controller.py L3939–3959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3939-L3959) `_get_taxes_and_charges`

---

<a id="e-ctl-trade-172"></a>

### E-CTL-TRADE-172 · Remove one shipping charge

`state` · trigger `called-by:SellingController.remove_shipping_charge` · applies to selling transactions · confidence high

A `shipping_rule` exists and has a matching Actual sales tax with the same account and cost center. Remove the last matching tax only, then recalculate charges and totals. Without a match nothing is recalculated.

**Conditions**

- A `shipping_rule` exists and has a matching Actual sales tax with the same account and cost center.

**Edge cases**

- The shipping rule is loaded through the last-created lookup using the stored rule name, which fails with a not-found error when no such rule exists.

**Open questions**

- No caller of this method was found in the sources, so it is unclear what still invokes it.

**Evidence** [selling_controller.py L234–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L234-L248) `SellingController.remove_shipping_charge`; [document.py L4232–4244](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4232-L4244) `get_last_doc`

---

<a id="e-ctl-trade-173"></a>

### E-CTL-TRADE-173 · Sales total wording

`defaulting` · trigger `validate; called-by:submitted order item update; called-by:packed item rate update` · applies to selling transactions · confidence high

The corresponding words field exists. Spell the absolute rounded total unless rounding is disabled, in which case use the absolute grand total. Render base values in company currency and transaction values in document currency. Read `disable_rounded_total` from the transaction whenever that field exists and otherwise from Global Defaults. An absent numeric amount becomes zero.

**Conditions**

- The corresponding words field exists.

**Settings**

- Global Defaults supplies `disable_rounded_total` only without a document field.

**Evidence** [selling_controller.py L250–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L250-L261) `SellingController.set_total_in_words`; [accounts_controller.py L3409–3413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3409-L3413) `AccountsController.is_rounded_total_disabled`; [accounts_controller.py L400–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L400-L400) `AccountsController.validate`; [accounts_controller.py L5381–5383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5381-L5383) `update_child_qty_rate`

---

<a id="e-ctl-trade-174"></a>

### E-CTL-TRADE-174 · Commission percentage

`validation` · trigger `called-by:calculate_taxes_and_totals; before_update_after_submit` · applies to selling transactions · confidence high

The document supports `commission_rate`. Without a sales partner force zero. When the rate is null or a saved document changes partner without changing rate, use cached partner commission or zero. Otherwise keep the entered rate. Round eligible amount and percentage before testing the percentage. Use field precisions and the server rounding policy in [E-CTL-TRADE-407](/kb/rules/e-ctl-trade-4/#e-ctl-trade-407). The commission calculation runs after every tax and total calculation on a Sales Order, Delivery Note, Sales Invoice or POS Invoice, and again for edits after submission ([E-CTL-TRADE-165](/kb/rules/e-ctl-trade-2/#e-ctl-trade-165)). A Quotation is not in that list.

**Conditions**

- The document supports `commission_rate`. Without a sales partner force zero.

**Refused when**

- Reject a rounded rate outside the inclusive range 0 through 100 and identify the commission field.

**Evidence** [selling_controller.py L263–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L263-L286) `SellingController.calculate_commission`; [document.py L2056–2080](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2056-L2080) `Document.round_floats_in`; [accounts_controller.py L1036–1048](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1036-L1048) `AccountsController.calculate_taxes_and_totals`

---

<a id="e-ctl-trade-175"></a>

### E-CTL-TRADE-175 · Partner commission

`calculation` · trigger `called-by:calculate_taxes_and_totals; before_update_after_submit` · applies to selling transactions · confidence high

Commission fields are supported and the rate passed validation. Sum `base_net_amount` only for `grant_commission` items, including signed amounts. Round the resulting percentage commission to `total_commission` precision. Use field precisions and the server rounding policy in [E-CTL-TRADE-407](/kb/rules/e-ctl-trade-4/#e-ctl-trade-407). The eligible amount is stored as the plain sum, with no further rounding, and it is computed even when there is no sales partner, because the sales team allocation uses it.

**Conditions**

- Commission fields are supported and the rate passed validation.

**Formula**

`total_commission` equals round(`amount_eligible_for_commission` × `commission_rate` / 100).

**Evidence** [selling_controller.py L263–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L263-L265) `SellingController.calculate_commission`; [selling_controller.py L288–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L288-L295) `SellingController.calculate_commission`; [document.py L2056–2080](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2056-L2080) `Document.round_floats_in`; [accounts_controller.py L1036–1048](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1036-L1048) `AccountsController.calculate_taxes_and_totals`

---

<a id="e-ctl-trade-176"></a>

### E-CTL-TRADE-176 · Team allocations

`calculation` · trigger `called-by:calculate_taxes_and_totals; before_update_after_submit` · applies to selling transactions · confidence high

A `sales_team` field exists. Only a nonempty team must total 100 percent. Validate the team and round each member's numeric fields. Allocate the eligible amount by `allocated_percentage` at `allocated_amount` precision. Apply each member rate to that rounded allocation and round at incentives precision. Sum percentages and round at team allocation precision. Use field precisions and the server rounding policy in [E-CTL-TRADE-407](/kb/rules/e-ctl-trade-4/#e-ctl-trade-407). Blank salesperson rows bypass member validation but still enter allocation and the total. It runs straight after the commission calculation for Sales Order, Delivery Note, Sales Invoice and POS Invoice and for edits after submission.

**Conditions**

- A `sales_team` field exists. Only a nonempty team must total 100 percent.

**Refused when**

- If a nonempty team's rounded total differs from 100, stop and require full allocation.

**Formula**

Allocated amount equals round(eligible amount × share / 100). Incentives equal round(allocation × `commission_rate` / 100).

**Evidence** [selling_controller.py L297–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L297-L322) `SellingController.calculate_contribution`; [document.py L2056–2080](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2056-L2080) `Document.round_floats_in`; [selling_controller.py L324–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L324-L330) `SellingController.validate_sales_team`; [accounts_controller.py L1036–1048](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1036-L1048) `AccountsController.calculate_taxes_and_totals`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-177"></a>

### E-CTL-TRADE-177 · Inherited disabled salespeople

`validation` · trigger `called-by:SellingController.validate_sales_team` · applies to selling transactions · confidence high

Only populated salesperson rows are checked. Look up inheritance only if a fetched master is disabled. Collect distinct same-type return references for returns or debit notes and amendment sources. Sales invoices also inherit from item delivery notes. Fetch all salespeople on those source teams without a status filter. Allow disabled names already in that union.

**Conditions**

- Only populated salesperson rows are checked. Look up inheritance only if a fetched master is disabled.

**Refused when**

- Reject a disabled salesperson absent from every applicable source and identify the disabled name.

**Edge cases**

- The previously saved version of this document is not an inheritance source. A salesperson already on a draft who has since been disabled therefore blocks the next recalculation unless a return, amendment or delivery source also carries that person.

**Evidence** [selling_controller.py L324–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L324-L346) `SellingController.validate_sales_team`; [selling_controller.py L376–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L376-L389) `SellingController.get_inherited_sales_persons`; [selling_controller.py L391–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L391-L409) `SellingController.get_sales_team_sources`; [selling_controller.py L395–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L395-L397) `SellingController.get_sales_team_sources.add`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-178"></a>

### E-CTL-TRADE-178 · Unique salespeople

`validation` · trigger `called-by:SellingController.validate_sales_team` · applies to selling transactions · confidence high

Only named team members enter the check. Remember names in row order. Blank members are left for mandatory validation.

**Conditions**

- Only named team members enter the check.

**Refused when**

- Reject the second appearance of a salesperson and name the duplicate.

**Evidence** [selling_controller.py L324–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L324-L330) `SellingController.validate_sales_team`; [selling_controller.py L348–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L348-L354) `SellingController.validate_sales_team`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-179"></a>

### E-CTL-TRADE-179 · Individual team share

`validation` · trigger `called-by:SellingController.validate_sales_team` · applies to selling transactions · confidence high

A team row names a salesperson. Check its numeric `allocated_percentage` before contribution rounding. Both endpoints are allowed.

**Conditions**

- A team row names a salesperson.

**Refused when**

- Refuse a share below 0 or above 100 and identify the offending row.

**Evidence** [selling_controller.py L324–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L324-L330) `SellingController.validate_sales_team`; [selling_controller.py L355–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L355-L356) `SellingController.validate_sales_team`

---

<a id="e-ctl-trade-180"></a>

### E-CTL-TRADE-180 · Preserve historical salesperson rates

`validation` · trigger `called-by:SellingController.validate_sales_team` · applies to selling transactions · confidence high

For named members the prior child must match both row name and salesperson to preserve its `commission_rate`. Original rates are available only for linked returns. Use that prior rate first, then the original return source's rate for this person, then the master rate. Validate both entered and resolved rates before overwriting the entered value.

**Conditions**

- For named members the prior child must match both row name and salesperson to preserve its `commission_rate`. Original rates are available only for linked returns.

**Refused when**

- Reject the row if either rate lies outside 0 through 100 inclusive.

**Edge cases**

- The entered commission rate is never kept when it differs from the resolved rate. It is silently replaced, so a new row always takes the original return rate or the master rate.
- A named salesperson with no master record fails with an unhandled lookup error in this loop, unless the previous row supplied the rate.

**Evidence** [selling_controller.py L324–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L324-L330) `SellingController.validate_sales_team`; [selling_controller.py L358–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L358-L374) `SellingController.validate_sales_team`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-181"></a>

### E-CTL-TRADE-181 · Item discount cap

`validation` · trigger `validate; called-by:submitted order or quotation item update` · applies to selling transactions · confidence high

Returns and debit notes bypass this validation. A coded row needs nonzero `max_discount`. Enforce the item percentage cap. For positive `rate_with_margin` also enforce its equivalent amount rounded at `discount_amount` precision. Equality passes both checks. The same cap is re-checked when the items of a submitted Sales Order or Quotation are updated, and there it runs without the debit note or return exemption written in validate.

**Conditions**

- Returns and debit notes bypass this validation. A coded row needs nonzero `max_discount`.

**Refused when**

- If either limit is exceeded, refuse and show the item's maximum discount.

**Formula**

Amount limit equals round(`rate_with_margin` × `max_discount` / 100).

**Evidence** [selling_controller.py L66–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L66-L67) `SellingController.validate`; [selling_controller.py L411–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L411-L424) `SellingController.validate_max_discount`; [accounts_controller.py L5394–5395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5394-L5395) `update_child_qty_rate`

---

<a id="e-ctl-trade-182"></a>

### E-CTL-TRADE-182 · Sale stock units

`calculation` · trigger `validate; called-by:submitted order item update` · applies to selling transactions · confidence high

The row supports `stock_qty`. Even uncoded rows must supply a truthy factor. Convert quantity to stock units and round at `stock_qty` precision only with stock unit editing enabled. Otherwise preserve the product. The item update on a submitted document calls the same conversion again before recalculating totals.

**Conditions**

- The row supports `stock_qty`. Even uncoded rows must supply a truthy factor.

**Settings**

- Stock Settings.`allow_to_edit_stock_uom_qty_for_sales` controls rounding.

**Refused when**

- Reject a missing or zero conversion and request the factor for that row.

**Formula**

`stock_qty` equals qty × `conversion_factor` before optional rounding.

**Evidence** [selling_controller.py L426–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L426-L437) `SellingController.set_qty_as_per_stock_uom`; [accounts_controller.py L5380–5383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5380-L5383) `update_child_qty_rate`

---

<a id="e-ctl-trade-183"></a>

### E-CTL-TRADE-183 · Last purchase price floor

`validation` · trigger `validate; called-by:submitted Sales Order item update` · applies to selling transactions · confidence high

Selling Settings enables `validate_selling_price`. Exclude returns, debit notes, internal transfers, free items and missing codes. Convert cached `last_purchase_rate` to selling units with `conversion_factor` or one. Compare the rounded threshold with `base_net_rate` even for non-stock rows. An internal customer outside an internal transfer still faces this test. The same floor is applied again when the items of a submitted Sales Order are updated.

**Conditions**

- Selling Settings enables `validate_selling_price`. Exclude returns, debit notes, internal transfers, free items and missing codes.
- The internal transfer exclusion applies to a Sales Invoice, Delivery Note or Sales Order with `is_internal_customer` and `represents_company` equal to company.

**Settings**

- Selling Settings.`validate_selling_price` enables the floor.

**Refused when**

- If the net price is lower, show the row, item, required purchase-rate minimum and the setting that controls validation.

**Formula**

Floor equals round(`last_purchase_rate` × factor, `base_net_rate` precision).

**Evidence** [selling_controller.py L459–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L459-L488) `SellingController.validate_selling_price`; [selling_controller.py L440–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L440-L457) `SellingController.validate_selling_price.throw_message`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [accounts_controller.py L5448–5448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5448-L5448) `update_child_qty_rate`

---

<a id="e-ctl-trade-184"></a>

### E-CTL-TRADE-184 · Stock cost price floor

`validation` · trigger `validate; called-by:submitted Sales Order item update` · applies to selling transactions · confidence high

Price validation is enabled on a coded, nonfree sale outside returns, debit notes, internal transfers and internal customers. Require stock status or a product bundle with editable bundle rates disabled. Use `valuation_rate` for sales orders and quotations, `incoming_rate` otherwise. Skip an empty cost. Convert cost to selling units with factor or one and round at `base_net_rate` precision. Equality passes. The product bundle lookup requires an enabled record. The same floor is applied again when the items of a submitted Sales Order are updated.

**Conditions**

- Price validation is enabled on a coded, nonfree sale outside returns, debit notes, internal transfers and internal customers. Require stock status or a product bundle with editable bundle rates disabled.

**Settings**

- Selling Settings.`validate_selling_price` enables this comparison.
- Selling Settings.`editable_bundle_item_rates` defers this bundle check.

**Refused when**

- If `base_net_rate` is below converted cost, stop with the required minimum, item and setting for this check.

**Formula**

Cost floor equals round(selected cost × (`conversion_factor` or one), `base_net_rate` precision).

**Evidence** [selling_controller.py L459–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L459-L481) `SellingController.validate_selling_price`; [selling_controller.py L490–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L490-L505) `SellingController.validate_selling_price`; [selling_controller.py L440–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L440-L457) `SellingController.validate_selling_price.throw_message`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [packed_item.py L184–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L184-L185) `is_product_bundle`; [accounts_controller.py L5448–5448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5448-L5448) `update_child_qty_rate`

---

<a id="e-ctl-trade-185"></a>

### E-CTL-TRADE-185 · Late packed tracking

`automation` · trigger `on_submit; called-by:SellingController.update_stock_ledger` · applies to selling transactions · confidence high

Current packed rows lack bundles. An empty missing set exits. Seed serial and batch usage from existing rows. Resolve the parent item by name and request each missing allocation sharing those usage collections. Revalidate outward batches on these rows only if the batch check is required. Each bundle is built by [E-CTL-TRADE-225](/kb/rules/e-ctl-trade-2/#e-ctl-trade-225), which may also decline to create one. This runs from the submit handlers of Delivery Note, of a stock-updating Sales Invoice and of POS Invoice, and again inside the shared stock posting.

**Conditions**

- Current packed rows lack bundles. An empty missing set exits.

**Porting notes**

- The shared stock posting path requests these bundles during both submission and cancellation.

**Evidence** [selling_controller.py L507–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L507-L523) `SellingController.make_packed_item_bundles`; [delivery_note.py L528–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L528-L535) `DeliveryNote.on_submit`; [sales_invoice.py L594–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L594-L598) `SalesInvoice.on_submit`; [pos_invoice.py L264–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L264-L266) `POSInvoice.on_submit`

---

<a id="e-ctl-trade-186"></a>

### E-CTL-TRADE-186 · Expand sale stock rows

`data-model` · trigger `called-by:SellingController.update_stock_ledger; called-by:get_stock_movements; called-by:validate_warehouse of Delivery Note and Sales Invoice` · applies to selling transactions · confidence high

An enabled bundle replaces its parent with matching packed rows by parent detail and parent item. Other items contribute one row. Use packed quantity directly and packed warehouse falling back to parent warehouse. Use ordinary stock quantity, stock unit and conversion for nonbundles. Carry the physical row's unit, bundle, incoming rate, target and row object but use the parent name, project, zero valuation allowance and invoice or delivery references. Include direct serial and batch only on cancellation. For both movement preview and posting, set company from the document and `voucher_type` from its type. Map the parent’s `allow_zero_valuation_rate` to `allow_zero_valuation` and carry its `sales_invoice_item` and `dn_detail`. Packed quantities undergo numeric conversion without another multiplier, and packed expansion omits stock unit and factor. Direct tracking values are null outside cancellation.

**Conditions**

- An enabled bundle replaces its parent with matching packed rows by parent detail and parent item. Other items contribute one row.

**Steps**

1. Use packed quantity directly and packed warehouse falling back to parent warehouse. Use ordinary stock quantity, stock unit and conversion for nonbundles.
2. Carry the physical row's unit, bundle, incoming rate, target and row object but use the parent name, project, zero valuation allowance and invoice or delivery references. Include direct serial and batch only on cancellation.

**Edge cases**

- A bundle without matching packed rows contributes nothing.
- The warehouse requirement checks of Delivery Note and Sales Invoice read this same expanded list, so they apply to bundle components rather than to the bundle parent.

**Evidence** [selling_controller.py L525–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L525-L582) `SellingController.get_item_list`; [selling_controller.py L584–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L584-L592) `SellingController.has_product_bundle`; [selling_controller.py L594–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L594-L610) `SellingController._fetch_product_bundle_items`; [selling_controller.py L852–860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L852-L860) `SellingController.get_stock_movements`; [selling_controller.py L862–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L870) `SellingController.update_stock_ledger`; [delivery_note.py L465–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L465-L470) `DeliveryNote.validate_warehouse`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-ctl-trade-187"></a>

### E-CTL-TRADE-187 · Cache bundle membership

`defaulting` · trigger `called-by:SellingController.has_product_bundle` · applies to selling transactions · confidence high

On the first request initialize a document-local map. Fetch only on a cache miss. Query enabled Product Bundle records for every uncached item and the requested code even when absent from the document. Store both positive and negative membership results.

**Conditions**

- On the first request initialize a document-local map. Fetch only on a cache miss.

**Evidence** [selling_controller.py L584–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L584-L592) `SellingController.has_product_bundle`; [selling_controller.py L594–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L594-L610) `SellingController._fetch_product_bundle_items`

---

<a id="e-ctl-trade-188"></a>

### E-CTL-TRADE-188 · Delivered order quantity

`calculation` · trigger `called-by:SellingController.get_already_delivered_qty` · applies to Sales Order · confidence high

Match both order and detail, excluding the current name from each channel. Sum submitted delivery item quantities and quantities on submitted invoices with stock updates. Missing totals count as zero. No return filter or unit conversion is applied here.

**Conditions**

- Match both order and detail, excluding the current name from each channel.

**Edge cases**

- The sums add the transaction quantity `qty`, not the stock quantity.

**Open questions**

- No caller of this method was found in the sources.

**Formula**

Delivered total equals signed delivery sum plus signed stock invoice sum.

**Evidence** [selling_controller.py L612–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L612-L635) `SellingController.get_already_delivered_qty`

---

<a id="e-ctl-trade-189"></a>

### E-CTL-TRADE-189 · Submitted order details

`defaulting` · trigger `called-by:SellingController.get_so_qty_and_warehouse` · applies to Sales Order · confidence high

Only a submitted Sales Order Item with the requested name qualifies. Return its numeric quantity and warehouse. If absent return zero and an empty warehouse.

**Conditions**

- Only a submitted Sales Order Item with the requested name qualifies.

**Open questions**

- No caller of this method was found in the sources.

**Evidence** [selling_controller.py L637–646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L637-L646) `SellingController.get_so_qty_and_warehouse`

---

<a id="e-ctl-trade-190"></a>

### E-CTL-TRADE-190 · Customer hold release

`validation` · trigger `validate` · applies to selling transactions · confidence high

Skip quotations, consolidated processing flagged by `is_consolidated`, returns and absent customers. Block a customer `on_hold` when `release_date` is absent or today precedes it. Permit the release date itself and later dates.

**Conditions**

- Skip quotations, consolidated processing flagged by `is_consolidated`, returns and absent customers.

**Refused when**

- When the hold is active, identify the blocked customer and prevent the transaction.

**Evidence** [selling_controller.py L648–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L648-L654) `SellingController.ensure_customer_is_not_blocked`; [customer.py L708–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L708-L712) `is_customer_blocked`

---

<a id="e-ctl-trade-191"></a>

### E-CTL-TRADE-191 · Order hold delegation

`validation` · trigger `validate; on_cancel` · applies to Sales Order · confidence high

A return bypasses the order hold and closed check. For all other calls invoke the inherited Sales Order status check with the caller's reference field. [E-CTL-TRADE-388](/kb/rules/e-ctl-trade-4/#e-ctl-trade-388) defines the exclusions and refusal. Delivery Note calls it with `against_sales_order` and Sales Invoice with `sales_order`, each both in validation and on cancellation.

**Conditions**

- A return bypasses the order hold and closed check.

**Evidence** [selling_controller.py L656–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L656-L659) `SellingController.check_sales_order_on_hold_or_close`; [delivery_note.py L322–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L322-L322) `DeliveryNote.validate`; [delivery_note.py L544–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L544-L544) `DeliveryNote.on_cancel`; [sales_invoice.py L369–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L369-L369) `SalesInvoice.validate`; [sales_invoice.py L737–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L737-L737) `SalesInvoice.on_cancel`

---

<a id="e-ctl-trade-192"></a>

### E-CTL-TRADE-192 · Refresh order reservations

`state` · trigger `called-by:SellingController.update_stock_ledger` · applies to Sales Order · confidence high

A delivery has `against_sales_order` or a stock-updating sales invoice has `sales_order`. Both need `so_detail`. Group detail names by order, load each order lazily and refresh reservation quantities for those details. Closed orders are eligible for returns only.

**Conditions**

- A delivery has `against_sales_order` or a stock-updating sales invoice has `sales_order`. Both need `so_detail`.

**Refused when**

- Reject a cancelled order or a closed order outside returns and identify the invalid sales order.

**Edge cases**

- The refresh runs inside stock posting on both submission and cancellation, so cancelling a non-return delivery whose order is closed is also refused.

**Evidence** [selling_controller.py L661–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L661-L682) `SellingController.update_reserved_qty`; [selling_controller.py L862–864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L864) `SellingController.update_stock_ledger`

---

<a id="e-ctl-trade-193"></a>

### E-CTL-TRADE-193 · Sales cost scope

`defaulting` · trigger `validate` · applies to selling transactions · confidence high

Process Delivery Note and Sales Invoice, plus POS Invoice only for a standalone return. Sales and POS invoices require stock updates or internal transfer. Read the previous document and process regular and packed stock rows only. Load serial, batch and expiry attributes for each. Other items keep their rates. Only a Sales Invoice or Delivery Note with an internal customer representing the billing company qualifies as internal here. Thus a POS Invoice always needs stock updating. It is invoked from the accounts controller validation on every save and submit, after missing values have been set.

**Conditions**

- Process Delivery Note and Sales Invoice, plus POS Invoice only for a standalone return. Sales and POS invoices require stock updates or internal transfer.

**Evidence** [selling_controller.py L709–740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L709-L740) `SellingController.set_incoming_rate`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [accounts_controller.py L316–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L316-L343) `AccountsController.validate`

---

<a id="e-ctl-trade-194"></a>

### E-CTL-TRADE-194 · Intentional zero incoming cost

`defaulting` · trigger `called-by:SellingController.set_incoming_rate` · applies to selling transactions · confidence high

A qualifying stock row is on a standalone return. Expired batches require the selling switch, batch tracking, expiry tracking and posting after a populated batch expiry date. Force `incoming_rate` to zero for such expired batches. Otherwise keep zero for a standalone row explicitly permitting zero valuation and lacking an incoming rate. Both cases bypass ordinary price lookup.

**Conditions**

- A qualifying stock row is on a standalone return. Expired batches require the selling switch, batch tracking, expiry tracking and posting after a populated batch expiry date.

**Settings**

- Selling Settings.`set_zero_rate_for_expired_batch` enables the expiry exception.

**Edge cases**

- The expiry test reads only the direct `batch_no` of the row. A batch held only in a serial and batch bundle is not tested, and a row without a batch number is treated as not expired ([E-CTL-TRADE-519](/kb/rules/e-ctl-trade-5/#e-ctl-trade-519)).

**Evidence** [selling_controller.py L709–755](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L709-L755) `SellingController.set_incoming_rate`; [sales_and_purchase_return.py L1972–1983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1972-L1983) `is_batch_expired`

---

<a id="e-ctl-trade-195"></a>

### E-CTL-TRADE-195 · Invalidate changed sales cost

`state` · trigger `called-by:SellingController.set_incoming_rate` · applies to selling transactions · confidence high

A before-save document exists and the row occurs by name in its items or packed rows. Use packed quantity for a current component, otherwise first nonzero stock, actual or transaction quantity. For the old row always use that fallback order. Clear `incoming_rate` to zero when item, warehouse, quantity, direct serial, direct batch, bundle serial list or bundle batch list changed. Keep unmatched or identical rows untouched. Only compare in the current valuation path after the zero exceptions. Use the first name match with ordinary rows searched first. Compare populated bundle serials ordered by index and maps of summed signed quantity by populated batch. Missing bundles give empty collections.

**Conditions**

- A before-save document exists and the row occurs by name in its items or packed rows.

**Edge cases**

- A Packed Item row has its own `actual_qty` field, holding warehouse stock. For an old packed row the fallback order picks that figure before `qty`, so the comparison with the packed quantity can differ and clear the cost even though nothing changed.

**Evidence** [selling_controller.py L685–707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L685-L707) `SellingController.set_incoming_rate.reset_incoming_rate`; [selling_controller.py L764–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L764-L770) `SellingController.set_incoming_rate`; [selling_controller.py L742–763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L742-L763) `SellingController.set_incoming_rate`; [serial_batch_bundle.py L705–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L705-L718) `get_serial_nos`; [serial_batch_bundle.py L1160–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1160-L1175) `get_batch_nos`; [packed_item.json L150–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L150-L158) `<module>`

---

<a id="e-ctl-trade-196"></a>

### E-CTL-TRADE-196 · Current stock valuation lookup

`calculation` · trigger `called-by:SellingController.set_incoming_rate` · applies to selling transactions · confidence high

After zero exceptions use this path without an original or for untracked Moving Average returns. Refresh a missing cost, a new or submitted non-standalone transaction, any internal transfer or a linked Moving Average return. Take component quantity or first nonzero stock, actual or row quantity. Reset changed costs against the previous document first. Request incoming valuation with item, warehouse, posting date or transaction date, posting time or current time, tracking fields, company, voucher and row, forwarding the zero allowance. Standalone requests demand a rate and disable fallbacks. Others allow fallback without demanding a rate. The conditional refusal is described in [E-CTL-TRADE-400](/kb/rules/e-ctl-trade-4/#e-ctl-trade-400).

**Conditions**

- After zero exceptions use this path without an original or for untracked Moving Average returns. Refresh a missing cost, a new or submitted non-standalone transaction, any internal transfer or a linked Moving Average return.

**Steps**

1. Take component quantity or first nonzero stock, actual or row quantity. Reset changed costs against the previous document first.
2. Request incoming valuation with item, warehouse, posting date or transaction date, posting time or current time, tracking fields, company, voucher and row, forwarding the zero allowance. Standalone requests demand a rate and disable fallbacks. Others allow fallback without demanding a rate.

**Edge cases**

- Return rows carry negative quantities and ordinary sale rows positive ones, so both normally send a negative quantity to the lookup and are valued as outgoing stock.

**Formula**

Lookup units equal selected quantity on return and its negative otherwise.

**Evidence** [selling_controller.py L757–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L757-L800) `SellingController.set_incoming_rate`

---

<a id="e-ctl-trade-197"></a>

### E-CTL-TRADE-197 · Return cost selection

`defaulting` · trigger `called-by:SellingController.set_incoming_rate` · applies to selling transactions · confidence high

For stock rows on Delivery Notes and eligible Sales Invoices or standalone POS returns, honor the explicit zero branches in [E-CTL-TRADE-194](/kb/rules/e-ctl-trade-2/#e-ctl-trade-194) first. Without an original use the current valuation path. With an original use that path only for Moving Average returns with neither serial nor batch tracking. If that linked lookup leaves a false incoming rate, replace it with the original return rate for the item and row. Every other linked row, including a tracked Moving Average return, goes directly to the return lookup in [E-CTL-TRADE-138](/kb/rules/e-ctl-trade-2/#e-ctl-trade-138) through [E-CTL-TRADE-518](/kb/rules/e-ctl-trade-5/#e-ctl-trade-518). After current valuation on a standalone return, substitute the row selling rate only if cost is still false, zero valuation is disallowed and this is not an internal transfer.

**Conditions**

- Invoices update stock or qualify as internal transfers under [E-CTL-TRADE-193](/kb/rules/e-ctl-trade-2/#e-ctl-trade-193). POS requires a standalone return.
- The stock item has passed the expired batch and deliberate zero exceptions.
- Only an untracked linked Moving Average return attempts current valuation before original cost.

**Edge cases**

- A linked document that is not a return, such as a debit note with `return_against`, also takes the original-document lookup and never the current valuation path.

**Evidence** [selling_controller.py L757–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L757-L762) `SellingController.set_incoming_rate`; [selling_controller.py L802–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L802-L819) `SellingController.set_incoming_rate`; [selling_controller.py L845–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L845-L850) `SellingController.set_incoming_rate`; [selling_controller.py L709–755](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L709-L755) `SellingController.set_incoming_rate`; [selling_controller.py L764–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L764-L800) `SellingController.set_incoming_rate`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-ctl-trade-198"></a>

### E-CTL-TRADE-198 · Internal sale transfer price

`calculation` · trigger `called-by:SellingController.set_incoming_rate` · applies to selling transactions · confidence high

Within current valuation the document is an internal delivery or stock update, the item is not packed and arms-length pricing is off. Multiply `incoming_rate` by `conversion_factor` or one. Compare at incoming rate precision and only when different store the unrounded product and alert. Clear margin and both discounts even on equality.

**Conditions**

- Within current valuation the document is an internal delivery or stock update, the item is not packed and arms-length pricing is off.

**Settings**

- Stock Settings.`allow_internal_transfer_at_arms_length_price` bypasses this price and discount change.

**Formula**

Transfer rate equals `incoming_rate` × (`conversion_factor` or one).

**Evidence** [selling_controller.py L725–727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L725-L727) `SellingController.set_incoming_rate`; [selling_controller.py L757–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L757-L762) `SellingController.set_incoming_rate`; [selling_controller.py L821–843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L821-L843) `SellingController.set_incoming_rate`

---

<a id="e-ctl-trade-199"></a>

### E-CTL-TRADE-199 · Preview sales movements

`calculation` · trigger `called-by:putaway capacity validation` · applies to selling transactions · confidence high

Use the expanded item list before ledger filtering. Include negative numeric quantity at the row warehouse. If a target exists add the same quantity with positive multiplier there. Negative return rows reverse both signs.

**Conditions**

- Use the expanded item list before ledger filtering.

**Edge cases**

- The putaway capacity check nets these movements by item and warehouse.

**Formula**

Source units equal negative qty and target units equal qty.

**Evidence** [selling_controller.py L852–860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L852-L860) `SellingController.get_stock_movements`; [putaway_rule.py L538–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L538-L545) `validate_putaway_capacity`

---

<a id="e-ctl-trade-200"></a>

### E-CTL-TRADE-200 · Sales stock posting sequence

`posting` · trigger `on_submit; on_cancel; called-by:repost that recreates stock ledgers; called-by:ledger preview` · applies to selling transactions · confidence high

Refresh reservations then prepare missing packed bundles. Only stock items flagged one with nonzero expanded units post. Repair a zero conversion factor from item and unit or one. Append an existing source first on ordinary submission or return cancellation. Append the target whenever set. Append an existing source last on ordinary cancellation or return submission. Forward the negative-stock flag, default false. Stock Settings or Item can also permit negatives. Direct serials outside landed cost still trigger balance checks. With only item permission, noncancelled outflows drawing reserved stock still require the reservation check under [E-CTL-TRADE-423](/kb/rules/e-ctl-trade-4/#e-ctl-trade-423). After the closing check in [E-CTL-TRADE-419](/kb/rules/e-ctl-trade-4/#e-ctl-trade-419), exclude the boundary revaluation itself and refuse dated Standard Cost entries earlier than the latest submitted effective date or its linked revaluation timestamp. At equality reject cancellation only when the active original for this voucher and detail predates that revaluation by creation time. On cancellation check submitted non-recreating reposts, block an in-progress match and skip and cancel a queued match, mark active voucher entries cancelled, refresh future detection and negate prepared units. Recover a missing outgoing rate for a negative result or incoming rate for a positive result from the newest creation matching voucher type, number, detail and item across warehouses and cancellation states. Use absolute value change per unit or zero for missing or zero units, clearing the opposite rate on recovery. Skip zero movements. Each prepared entry of a stock item is then saved, its valuation is reposted and its bin quantities are updated. After the batch of entries the controller updates batch quantities and validates reserved batches. A repost that recreates ledgers runs this method twice, once as a cancellation and once as a submission, with negative stock allowed.

**Conditions**

- Refresh reservations then prepare missing packed bundles. Only stock items flagged one with nonzero expanded units post.

**Refused when**

- Reject an earlier standard cost posting, including an earlier original at a cancellation tie, and identify the effective cost boundary.
- An in-progress valuation repost prevents cancellation until it completes.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Target when present | Delivery source | Expanded units subject to the source and target rules. | After E-CTL-TRADE-419 and E-CTL-TRADE-420, invert the movement and recover missing directional cost from the newest matching detail and item, zero when unavailable. |

**Evidence** [selling_controller.py L862–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L893) `SellingController.update_stock_ledger`; [selling_controller.py L895–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L895-L897) `SellingController.posts_stock_ledger_entry`; [stock_ledger.py L279–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L279-L306) `make_sl_entries`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_ledger.py L175–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L175-L194) `validate_standard_cost_posting_date`; [stock_ledger.py L197–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L197-L215) `is_before_standard_cost_boundary`; [stock_ledger.py L218–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L218-L240) `get_standard_cost_boundary`; [stock_ledger.py L243–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L243-L257) `throw_standard_cost_backdated_error`; [stock_ledger.py L401–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L401-L426) `validate_cancellation`; [stock_ledger.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L429-L435) `set_as_cancel`; [utils.py L761–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L761-L773) `get_incoming_outgoing_rate_for_cancel`; [stock_ledger.py L275–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L275-L288) `make_sl_entries`; [stock_ledger.py L360–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L360-L387) `repost_current_voucher`; [stock_ledger.py L879–888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L879-L888) `update_entries_after.__init__`; [stock_ledger.py L906–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L906-L912) `update_entries_after.set_item_settings`; [stock_ledger.py L1572–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1572-L1577) `update_entries_after.process_sle`; [stock_ledger.py L3469–3475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3469-L3475) `validate_negative_qty_in_future_sle`; [stock_ledger.py L3511–3517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3511-L3517) `is_reserved_stock_drawn`; [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`; [stock_ledger.py L309–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L309-L327) `make_sl_entries`; [repost_item_valuation.py L570–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L570-L578) `RepostItemValuation.recreate_stock_ledger_entries`; [stock_controller.py L1842–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1842-L1847) `StockController.make_sl_entries`

**Audit** round 1 (before the re-read): inaccurate

---

<a id="e-ctl-trade-201"></a>

### E-CTL-TRADE-201 · Delivery source movement

`posting` · trigger `called-by:SellingController.update_stock_ledger` · applies to selling transactions · confidence high

There is a posting source warehouse. Only unbundled returns without target warehouse and outside Packed Item use the shared return cap. Otherwise round expanded quantity at stock ledger `actual_qty` precision. Negate the chosen quantity, attach `incoming_rate` and request recalculation for returns. Mark the row dependent for ordinary transfers with a target. Keep row tracking outside internal transfers. Internally start with the row package only on submission. Copy a submitted return package inward at source, or if absent recover tracking by ledger detail and warehouse. The internal bundle lookup takes one match without an active filter or explicit ordering. Posted return recovery uses one active positive movement for the detail and warehouse on a sale, negated to row sign, with missing quantity treated as zero. Both warehouse legs carry dimensions and copy populated legacy tracking on cancellation.

**Conditions**

- There is a posting source warehouse. Only unbundled returns without target warehouse and outside Packed Item use the shared return cap.

**Steps**

1. Otherwise round expanded quantity at stock ledger `actual_qty` precision. Negate the chosen quantity, attach `incoming_rate` and request recalculation for returns. Mark the row dependent for ordinary transfers with a target.
2. Keep row tracking outside internal transfers. Internally start with the row package only on submission. Copy a submitted return package inward at source, or if absent recover tracking by ledger detail and warehouse.

**Edge cases**

- The capped quantity of an unbundled return follows the shared return rules [E-CTL-TRADE-061](/kb/rules/e-ctl-trade-1/#e-ctl-trade-061) and [E-CTL-TRADE-062](/kb/rules/e-ctl-trade-1/#e-ctl-trade-062).

**Formula**

Source `actual_qty` equals negative capped or rounded units.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Delivery warehouse on return | Delivery warehouse on sale | Signed expanded stock units at incoming rate, recalculated on return. | Cancel reverses the prepared quantity and may recover the original package. |

**Evidence** [selling_controller.py L899–930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L899-L930) `SellingController.get_sle_for_source_warehouse`; [selling_controller.py L932–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L932-L945) `SellingController.get_source_warehouse_ledger_qty`; [selling_controller.py L1712–1714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1712-L1714) `get_ledger_qty`; [stock_controller.py L1449–1462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1449-L1462) `StockController.get_return_stock_qty`; [stock_ledger.py L279–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L279-L306) `make_sl_entries`; [stock_controller.py L1544–1557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1544-L1557) `StockController.get_posted_return_qty`; [stock_controller.py L1563–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1563-L1565) `StockController.get_stock_qty_sign`; [stock_controller.py L1567–1602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1567-L1602) `StockController.get_sl_entries`

---

<a id="e-ctl-trade-202"></a>

### E-CTL-TRADE-202 · Customer warehouse movement

`posting` · trigger `called-by:SellingController.update_stock_ledger` · applies to selling transactions · confidence high

A target warehouse exists. Rate and package overrides apply on submission only. Use the ledger-rounded signed quantity in the target. For ordinary submission set incoming value and enable recalculation, copying any bundle inward. For returns set outgoing value to incoming cost and mark dependency if a source exists. The shared builder starts with the row bundle, zero incoming rate, parent row project or document project, voucher identity, company, fiscal year, posting date and time and item stock unit. Apply dimensions and copy populated direct tracking on cancellation.

**Conditions**

- A target warehouse exists. Rate and package overrides apply on submission only.

**Edge cases**

- The outward package alternative inside the non-return branch is unreachable.

**Formula**

Target units equal round(qty, `actual_qty` precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Customer warehouse on delivery | Customer warehouse on return | Rounded stock units at incoming cost. | Cancel negates the prepared movement without submission overrides. |

**Evidence** [selling_controller.py L947–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L947-L971) `SellingController.get_sle_for_target_warehouse`; [selling_controller.py L1712–1714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1712-L1714) `get_ledger_qty`; [stock_ledger.py L279–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L279-L306) `make_sl_entries`; [stock_controller.py L1567–1602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1567-L1602) `StockController.get_sl_entries`

---

<a id="e-ctl-trade-203"></a>

### E-CTL-TRADE-203 · Customer purchase references

`defaulting` · trigger `validate; called-by:document mappers; called-by:debit note order unlinking` · applies to selling transactions · confidence high

Sales invoices and deliveries have an items attribute. During validation preserve an existing `po_no` unchanged. Seed the list with any existing value. For invoices collect nonempty purchase numbers from distinct orders and delivery notes. For deliveries read orders and sales invoices. Split all values on commas, trim, deduplicate and join with comma and space. When no purchase number is found anywhere the field is written as an empty string. Mappers that create delivery notes or invoices call it without the validation flag, so an existing value is merged rather than preserved, and a Sales Invoice debit note refreshes it in validation mode before clearing its order links.

**Conditions**

- Sales invoices and deliveries have an items attribute. During validation preserve an existing `po_no` unchanged.

**Edge cases**

- Set iteration provides no stable order and empty tokens are not explicitly removed.

**Evidence** [selling_controller.py L973–981](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L973-L981) `SellingController.set_po_nos`; [selling_controller.py L983–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L983-L989) `SellingController.set_pos_for_sales_invoice`; [selling_controller.py L991–997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L991-L997) `SellingController.set_pos_for_delivery_note`; [selling_controller.py L999–1006](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L999-L1006) `SellingController.get_po_nos`; [sales_invoice.py L1309–1315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1309-L1315) `SalesInvoice.unlink_rate_adjustment_from_orders`; [sales_invoice.py L3098–3101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3098-L3101) `make_delivery_note`

---

<a id="e-ctl-trade-204"></a>

### E-CTL-TRADE-204 · Selected sales item

`integration` · trigger `api:erpnext.controllers.selling_controller.SellingController.process_item_selection` · applies to selling transactions · confidence high

The caller supplies `item_idx`, optionally `reset_item_details` defaulting false and parentfield defaulting to items. Run inherited selection first. If the selected row can be found, request its gross profit calculation. Otherwise stop. [E-CTL-TRADE-401](/kb/rules/e-ctl-trade-4/#e-ctl-trade-401) gives the inherited field changes and refusal.

**Conditions**

- The caller supplies `item_idx`, optionally `reset_item_details` defaulting false and parentfield defaulting to items.

**Evidence** [selling_controller.py L1009–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1009-L1014) `SellingController.process_item_selection`

---

<a id="e-ctl-trade-205"></a>

### E-CTL-TRADE-205 · Line gross profit

`calculation` · trigger `validate; called-by:submitted Sales Order item update; api:process_item_selection` · applies to Sales Order, Quotation · confidence high

Only sales orders and quotations calculate item profit. For each requested row use the current rate divided by `conversion_factor` or one. Subtract `valuation_rate`, multiply by `stock_qty` and round to the item's amount precision. Other types retain prior values. It is also recalculated after an item update on a submitted Sales Order that is not subcontracted, and for the single row just selected on a form.

**Conditions**

- Only sales orders and quotations calculate item profit.

**Formula**

`gross_profit` equals round((rate / factor minus `valuation_rate`) × `stock_qty`, amount precision).

**Evidence** [selling_controller.py L1016–1018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1016-L1018) `SellingController.set_gross_profit`; [selling_controller.py L1020–1029](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1020-L1029) `SellingController.set_item_gross_profit`; [accounts_controller.py L5385–5387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5385-L5387) `update_child_qty_rate`; [selling_controller.py L1012–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1012-L1014) `SellingController.process_item_selection`

---

<a id="e-ctl-trade-206"></a>

### E-CTL-TRADE-206 · Render selling addresses

`defaulting` · trigger `validate` · applies to selling transactions · confidence high

Only populated address links qualify. Render without permission checks from `customer_address` to `address_display`, `shipping_address_name` to `shipping_address`, `company_address` to `company_address_display` and `dispatch_address_name` to `dispatch_address`. Leave missing links alone.

**Conditions**

- Only populated address links qualify.

**Evidence** [selling_controller.py L1031–1043](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1031-L1043) `SellingController.set_customer_address`

---

<a id="e-ctl-trade-207"></a>

### E-CTL-TRADE-207 · Duplicate sale stock

`validation` · trigger `validate; called-by:submitted Sales Order item update` · applies to selling transactions · confidence high

Multiple entries are disabled. Exclude POS invoices and consolidated or debit Sales Invoices. The item master identifies a stock item. Match code, description and warehouse. For invoices also match sales order or fallback delivery and batch or blank. For deliveries match order or fallback invoice and batch or blank. Orders and quotations use a constant blank suffix. The same check runs again when the items of a submitted Sales Order are updated.

**Conditions**

- Multiple entries are disabled. Exclude POS invoices and consolidated or debit Sales Invoices. The item master identifies a stock item.

**Settings**

- Selling Settings.`allow_multiple_items` bypasses duplicate checks.

**Refused when**

- Reject a repeated stock key, naming the item and the switch allowing repeated lines.

**Evidence** [selling_controller.py L1045–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1045-L1101) `SellingController.validate_for_duplicate_items`; [accounts_controller.py L5449–5449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5449-L5449) `update_child_qty_rate`

---

<a id="e-ctl-trade-208"></a>

### E-CTL-TRADE-208 · Duplicate sale services

`validation` · trigger `validate; called-by:submitted Sales Order item update` · applies to selling transactions · confidence high

Multiple entries are disabled. Exclude POS invoices and consolidated or debit Sales Invoices. Stock lookup is false or missing. Match item and description. On invoices include order or fallback delivery. On deliveries include order or fallback invoice. On orders and quotations add nothing. Ignore warehouse and batch. The same check runs again when the items of a submitted Sales Order are updated.

**Conditions**

- Multiple entries are disabled. Exclude POS invoices and consolidated or debit Sales Invoices. Stock lookup is false or missing.

**Settings**

- Selling Settings.`allow_multiple_items` bypasses duplicate checks.

**Refused when**

- Reject a repeated non-stock key and identify the item and setting for permitting repeats.

**Evidence** [selling_controller.py L1045–1097](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1045-L1097) `SellingController.validate_for_duplicate_items`; [selling_controller.py L1102–1106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1102-L1106) `SellingController.validate_for_duplicate_items`; [accounts_controller.py L5449–5449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5449-L5449) `update_child_qty_rate`

---

<a id="e-ctl-trade-209"></a>

### E-CTL-TRADE-209 · Delivery and customer locations

`validation` · trigger `validate` · applies to selling transactions · confidence high

Check regular and packed items with a `target_warehouse`. A target must differ from the delivery warehouse. After checking all rows, warn once if any target exists for a customer outside internal supply, explaining transfer treatment without blocking.

**Conditions**

- Check regular and packed items with a `target_warehouse`.

**Refused when**

- If both warehouses coincide, stop and identify the row and location.

**Evidence** [selling_controller.py L1108–1123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1108-L1123) `SellingController.validate_target_warehouse`

---

<a id="e-ctl-trade-210"></a>

### E-CTL-TRADE-210 · Sales item eligibility

`validation` · trigger `validate` · applies to selling transactions · confidence high

The document contains populated item codes. Look up those codes for an `is_sales_item` flag equal to zero. An empty list bypasses this check.

**Conditions**

- The document contains populated item codes.

**Refused when**

- For any matches refuse the sale and list the items requiring sales eligibility.

**Evidence** [selling_controller.py L1125–1129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1125-L1129) `SellingController.validate_items`; [buying_controller.py L2157–2195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2157-L2195) `validate_item_type`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-211"></a>

### E-CTL-TRADE-211 · Retention location exclusion

`validation` · trigger `validate` · applies to selling transactions · confidence high

Skip returns and companies lacking `sample_retention_warehouse`. Inspect item and packed warehouses. Other warehouses pass.

**Conditions**

- Skip returns and companies lacking `sample_retention_warehouse`.

**Settings**

- Company.`sample_retention_warehouse` defines the excluded warehouse.

**Refused when**

- Stop if a row sells from the retention warehouse and name the row, item and warehouse.

**Evidence** [selling_controller.py L1131–1149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1131-L1149) `SellingController.validate_sample_retention_warehouse`

---

<a id="e-ctl-trade-212"></a>

### E-CTL-TRADE-212 · Required produced serial reservation

`validation` · trigger `on_submit` · applies to selling transactions · confidence high

Stock reservation is enabled and this is not a return. Require an order and `so_detail` flagged `ensure_delivery_based_on_produced_serial_no`. Fetch reserved serials for those order details. Unlinked and unflagged rows do not participate. After ledger processing on submission, use distinct non-null serials by detail from submitted Sales Order reservations based on Serial and Batch. Do not filter by delivery balance, warehouse or reservation status. Sales Invoice reaches this step only with stock updating.

**Conditions**

- Stock reservation is enabled and this is not a return. Require an order and `so_detail` flagged `ensure_delivery_based_on_produced_serial_no`.

**Settings**

- Stock Settings.`enable_stock_reservation` activates enforcement.

**Refused when**

- If a flagged row lacks reserved serials, stop and require reservation of produced units from the order.

**Evidence** [selling_controller.py L1151–1181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1151-L1181) `SellingController.validate_produced_serial_nos_against_reservation`; [selling_controller.py L1199–1206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1199-L1206) `SellingController.validate_produced_serial_nos_against_reservation`; [stock_reservation_entry.py L1223–1247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1223-L1247) `get_sre_reserved_serial_nos_for_voucher_detail_nos`; [delivery_note.py L531–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L531-L536) `DeliveryNote.on_submit`; [sales_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L599) `SalesInvoice.on_submit`

---

<a id="e-ctl-trade-213"></a>

### E-CTL-TRADE-213 · Delivered serial membership

`validation` · trigger `on_submit` · applies to selling transactions · confidence high

Reservation is enabled on a non-return with order and detail, a produced serial delivery flag and reserved serials. Fetch persisted bundles for eligible rows. Use populated serial entries from that bundle, even if the result is empty. Only without a bundle parse the row's direct serials. Require every selected serial to be reserved on that detail. After ledger processing on submission, use distinct non-null serials by detail from submitted Sales Order reservations based on Serial and Batch. Do not filter by delivery balance, warehouse or reservation status. Sales Invoice reaches this step only with stock updating.

**Conditions**

- Reservation is enabled on a non-return with order and detail, a produced serial delivery flag and reserved serials.

**Settings**

- Stock Settings.`enable_stock_reservation` enables this check.

**Refused when**

- Reject unreserved serials and list them with the affected sales order.

**Evidence** [selling_controller.py L1151–1199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1151-L1199) `SellingController.validate_produced_serial_nos_against_reservation`; [selling_controller.py L1208–1220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1208-L1220) `SellingController.validate_produced_serial_nos_against_reservation`; [stock_reservation_entry.py L1223–1247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1223-L1247) `get_sre_reserved_serial_nos_for_voucher_detail_nos`; [delivery_note.py L531–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L531-L536) `DeliveryNote.on_submit`; [sales_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L599) `SalesInvoice.on_submit`

---

<a id="e-ctl-trade-214"></a>

### E-CTL-TRADE-214 · Reservation row identity

`state` · trigger `called-by:SellingController.update_stock_reservation_entries` · applies to selling transactions · confidence high

Returns never update delivered reservations through this method. Exclude items whose names parent packed rows. Append paired components, inheriting the parent's sales order reference and using the order packed row name as `so_detail`. Sales invoices use `sales_order` and other deliveries `against_sales_order`.

**Conditions**

- Returns never update delivered reservations through this method.

**Evidence** [selling_controller.py L1222–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1222-L1244) `SellingController.update_stock_reservation_entries`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-215"></a>

### E-CTL-TRADE-215 · Reservation consumption order

`state` · trigger `on_submit` · applies to selling transactions · confidence high

On submit outside returns each expanded row needs its order and order detail. Fetch submitted Sales Order reservations matching order, detail and warehouse with `delivered_qty` below `reserved_qty`. Sort descending by `reservation_based_on` then ascending creation, putting tracking before quantity. Skip empty results. Share delivered serials and batch quantities across that row's reservations. Start with `stock_qty` or quantity and stop before the next reservation once no positive amount remains.

**Conditions**

- On submit outside returns each expanded row needs its order and order detail.

**Steps**

1. Fetch submitted Sales Order reservations matching order, detail and warehouse with `delivered_qty` below `reserved_qty`. Sort descending by `reservation_based_on` then ascending creation, putting tracking before quantity. Skip empty results.
2. Share delivered serials and batch quantities across that row's reservations. Start with `stock_qty` or quantity and stop before the next reservation once no positive amount remains.

**Porting notes**

- Read and update occur separately without an explicit row lock here.

**Evidence** [selling_controller.py L1230–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1230-L1235) `SellingController.update_stock_reservation_entries`; [selling_controller.py L1245–1282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1245-L1282) `SellingController.update_stock_reservation_entries`

---

<a id="e-ctl-trade-216"></a>

### E-CTL-TRADE-216 · Mark delivered serials

`state` · trigger `on_submit` · applies to Stock Reservation Entry · confidence high

A serial-tracked Serial and Batch reservation is being consumed. For each entry whose serial remains in delivered serials and whose `delivered_qty` is false, store one directly, add one to the reservation increment and remove that serial from the working list. Already counted serials are left for later matching.

**Conditions**

- A serial-tracked Serial and Batch reservation is being consumed.

**Edge cases**

- Serial matching is not capped by the row quantity still to deliver. The remaining quantity is only tested before the next reservation is started.

**Evidence** [selling_controller.py L1282–1291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1282-L1291) `SellingController.update_stock_reservation_entries`

---

<a id="e-ctl-trade-217"></a>

### E-CTL-TRADE-217 · Close batch reservation differences

`calculation` · trigger `on_submit` · applies to Stock Reservation Entry · confidence high

A non-serial Serial and Batch reservation has a positive available delivery for that batch. Take the lesser of outstanding entry units and available batch units. When the gap to outstanding rounded to 9 places is strictly below one unit of Serial and Batch Entry quantity precision, credit the full outstanding amount. Increment and persist entry delivery, accumulating the credited amount. Reduce batch availability by the raw take and increase row demand by the extra credit before subtracting the reservation increment.

**Conditions**

- A non-serial Serial and Batch reservation has a positive available delivery for that batch.

**Steps**

1. Take the lesser of outstanding entry units and available batch units. When the gap to outstanding rounded to 9 places is strictly below one unit of Serial and Batch Entry quantity precision, credit the full outstanding amount.
2. Increment and persist entry delivery, accumulating the credited amount. Reduce batch availability by the raw take and increase row demand by the extra credit before subtracting the reservation increment.

**Edge cases**

- The batch take is limited by the entry and the delivered batch quantity, not by the row quantity still to deliver.

**Formula**

Credited quantity equals `pending_qty` if round(`pending_qty` minus take, 9) is less than 10 raised to negative quantity precision, otherwise take.

**Evidence** [selling_controller.py L1282–1285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1282-L1285) `SellingController.update_stock_reservation_entries`; [selling_controller.py L1292–1304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1292-L1304) `SellingController.update_stock_reservation_entries`; [stock_reservation_entry.py L1393–1397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1393-L1397) `get_qty_up_to_rounding`

---

<a id="e-ctl-trade-218"></a>

### E-CTL-TRADE-218 · Persist reservation delivery

`state` · trigger `on_submit` · applies to Stock Reservation Entry · confidence high

For quantity reservations take at most the lesser of remaining reservation and row demand. Tracking reservations use their accumulated increment. Add the increment to `delivered_qty` and persist directly. Refresh status, bin reservation and voucher reservation without updating voucher modification time. Then reduce row demand by the increment. Even a zero increment reaches these writes. [E-CTL-TRADE-435](/kb/rules/e-ctl-trade-4/#e-ctl-trade-435) describes the quantity pool on cancellation.

**Conditions**

- For quantity reservations take at most the lesser of remaining reservation and row demand. Tracking reservations use their accumulated increment.

**Edge cases**

- The room left in a quantity reservation is `reserved_qty` minus `delivered_qty`. Transferred and consumed quantities are not subtracted here.

**Evidence** [selling_controller.py L1305–1321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1305-L1321) `SellingController.update_stock_reservation_entries`

---

<a id="e-ctl-trade-219"></a>

### E-CTL-TRADE-219 · Other deliveries on cancellation

`state` · trigger `on_cancel` · applies to selling transactions · confidence high

Cancelling a non-return groups rows with order and detail by order, detail and warehouse. Find submitted non-return deliveries and stock-updating sales invoices for those details, excluding this same-type document. Accumulate `stock_qty` by detail and warehouse. Read associated bundle entries, collecting serials and absolute batch quantities. Missing groups start empty. Request restoration separately for each group with the matching other-delivery balance. The history selection can include rows missing the order link. Repeated bundle identifiers attribute tracking to the last group only, as detailed in [E-CTL-TRADE-433](/kb/rules/e-ctl-trade-4/#e-ctl-trade-433) and [E-CTL-TRADE-434](/kb/rules/e-ctl-trade-4/#e-ctl-trade-434).

**Conditions**

- Cancelling a non-return groups rows with order and detail by order, detail and warehouse.

**Steps**

1. Find submitted non-return deliveries and stock-updating sales invoices for those details, excluding this same-type document. Accumulate `stock_qty` by detail and warehouse. Read associated bundle entries, collecting serials and absolute batch quantities. Missing groups start empty.
2. Request restoration separately for each group with the matching other-delivery balance.

**Edge cases**

- The historical query uses main children and bundle entries only.
- Other deliveries are recognised as holding serial or batch units only through their serial and batch bundles. A delivery that records them only in direct row fields adds quantity but holds no tracked units.
- Because packed component rows point at order packed rows and history is read from the main item tables, packed groups normally find no other delivery.

**Evidence** [selling_controller.py L1230–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1230-L1235) `SellingController.update_stock_reservation_entries`; [selling_controller.py L1323–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1323-L1334) `SellingController.update_stock_reservation_entries`; [selling_controller.py L1336–1378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1336-L1378) `SellingController.get_other_deliveries_of_order_rows`

---

<a id="e-ctl-trade-220"></a>

### E-CTL-TRADE-220 · Picked item identity

`validation` · trigger `validate` · applies to selling transactions · confidence high

At least one row references a `pick_list_item`. Fetch referenced item codes in bulk. Missing or empty picked codes bypass comparison.

**Conditions**

- At least one row references a `pick_list_item`.

**Refused when**

- If a populated picked code differs from the delivered code, reject the row and identify the pick list and both items.

**Evidence** [selling_controller.py L1380–1401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1380-L1401) `SellingController.validate_against_pick_list_items`; [delivery_note.py L327–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L327-L328) `DeliveryNote.validate`; [sales_invoice.py L429–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L429-L430) `SalesInvoice.validate`

---

<a id="e-ctl-trade-221"></a>

### E-CTL-TRADE-221 · Duplicate pick allocation

`defaulting` · trigger `called-by:SellingController.set_serial_and_batch_bundle_from_pick_list` · applies to selling transactions · confidence high

Direct fields are off, a pick list and its detail exist, `update_stock` is true or unsupported and the item lacks a bundle. Find a Pick List bundle by voucher, detail and item. If found duplicate outward at the row warehouse without initial saving. Remove prior delivery consumption, save and assign the new name. Otherwise leave the item unchanged. Delivery Note and Sales Invoice validation request this lookup without a bundle state filter. The copy respects no-copy fields, becomes draft with a blank voucher number, uses the current timestamp by default and takes the supplied return reference, absent here.

**Conditions**

- Direct fields are off, a pick list and its detail exist, `update_stock` is true or unsupported and the item lacks a bundle.

**Open questions**

- The code saves the copied bundle even if every entry was removed as already delivered. What the bundle validation then does was not established.

**Evidence** [selling_controller.py L1403–1434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1403-L1434) `SellingController.set_serial_and_batch_bundle_from_pick_list`; [delivery_note.py L327–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L327-L329) `DeliveryNote.validate`; [sales_invoice.py L428–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L428-L431) `SalesInvoice.validate`; [serial_batch_bundle.py L1274–1292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1274-L1292) `SerialBatchCreation.set_other_details`; [serial_batch_bundle.py L1294–1317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1294-L1317) `SerialBatchCreation.duplicate_package`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-222"></a>

### E-CTL-TRADE-222 · Refresh affected picks

`automation` · trigger `on_submit; on_cancel` · applies to Pick List · confidence high

At least one item carries `against_pick_list`. Call the pick status service once for each distinct nonempty pick list. Unlinked rows cause no update. [E-CTL-TRADE-402](/kb/rules/e-ctl-trade-4/#e-ctl-trade-402) gives the update order. Delivery Note calls this on submission and cancellation. Sales Invoice calls it on both only when `update_stock` is set.

**Conditions**

- At least one item carries `against_pick_list`.

**Evidence** [selling_controller.py L1436–1441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1436-L1441) `SellingController.update_pick_list_status`; [delivery_note.py L513–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L513-L513) `DeliveryNote.on_submit`; [delivery_note.py L558–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L558-L558) `DeliveryNote.on_cancel`; [sales_invoice.py L614–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L614-L616) `SalesInvoice.on_submit`; [sales_invoice.py L761–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L761-L764) `SalesInvoice.on_cancel`

---

<a id="e-ctl-trade-223"></a>

### E-CTL-TRADE-223 · Remove delivered picks

`calculation` · trigger `called-by:SellingController.set_serial_and_batch_bundle_from_pick_list` · applies to selling transactions · confidence high

Read moved entries for the pick detail. Serial entries take priority over batches. Remove package serials already delivered. Pool absolute delivered batch quantities only from nonserial entries. Consume that balance across remaining entries in order and remove any rounded zero row. Use submitted Delivery Note Item, Sales Invoice Item and Stock Entry Detail rows linked to this pick detail. With matches, collect entries of submitted, uncancelled outward bundles by voucher detail only. Do not restrict invoice stock flags or eliminate returns.

**Conditions**

- Read moved entries for the pick detail. Serial entries take priority over batches.

**Formula**

New quantity equals round(abs(qty) minus min(remaining delivered batch, abs(qty)), row quantity precision).

**Evidence** [selling_controller.py L1444–1465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1444-L1465) `remove_delivered_entries`; [pick_list.py L2164–2201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2164-L2201) `get_moved_entries`; [selling_controller.py L1431–1432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1431-L1432) `SellingController.set_serial_and_batch_bundle_from_pick_list`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-224"></a>

### E-CTL-TRADE-224 · Learn an income account

`defaulting` · trigger `validate` · applies to selling transactions, Installation Note, Item · confidence high

A coded row has an `income_account` differing from the company's `default_income_account`. Process rows sorted by item code. For an existing company default row fill only a missing account. Otherwise insert a company row with the account. Clear the item cache after either write. Existing populated defaults win. Installation Note validation runs the same learning step on its own items.

**Conditions**

- A coded row has an `income_account` differing from the company's `default_income_account`.

**Settings**

- Company.`default_income_account` is excluded from learning.

**Evidence** [selling_controller.py L1468–1481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1468-L1481) `set_default_income_account_for_item`; [item.py L1733–1746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1733-L1746) `set_item_default`; [installation_note.py L72–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L72-L74) `InstallationNote.validate`

---

<a id="e-ctl-trade-225"></a>

### E-CTL-TRADE-225 · Automatic outward tracking

`defaulting` · trigger `called-by:SellingController.make_packed_item_bundles` · applies to selling transactions · confidence high

The selling controller prepares an unsubmitted serial and batch bundle for an eligible tracked item. It passes the child's item, warehouse and quantity, the parent's type and company, and the combined posting date and time. It identifies the detail by the supplied delivery child when present and by the current child otherwise. Only a positive quantity with parent `docstatus` below 2 selects `Outward`. Every other combination selects `Inward`. The parent number is omitted at `docstatus` 2 or above.

**Conditions**

- The parent must not be a return with a nonempty `packed_items` table.
- The child must have `use_serial_batch_fields` off and neither `serial_no` nor `batch_no` populated.
- Stock Settings must enable `auto_create_serial_and_batch_bundle_for_outward` and the item must have `has_serial_no` or `has_batch_no` enabled. Otherwise the controller exits without preparing a bundle.

**Settings**

- Stock Settings.`auto_create_serial_and_batch_bundle_for_outward` enables creation.

**Edge cases**

- If earlier serial picks are supplied, the allocator receives the exclusions for this item code. Otherwise it receives no serial exclusions. The controller passes the earlier batch picks through as supplied.

**Evidence** [selling_controller.py L1484–1521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1484-L1521) `get_serial_and_batch_bundle`; [selling_controller.py L517–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L517-L519) `SellingController.make_packed_item_bundles`

---

<a id="e-ctl-trade-226"></a>

### E-CTL-TRADE-226 · Persist tracking result

`state` · trigger `called-by:get_serial_and_batch_bundle` · applies to selling transactions · confidence high

After the automatic outward bundle is created for a row, its name is written straight to the row in the database. The row `incoming_rate` is then set from the bundle `avg_rate`, rounded at `incoming_rate` precision. This rate update is skipped for a serialized item whose individual serial valuation (`use_serial_no_wise_valuation`) is off. When the caller passed a list of used serial numbers, the bundle serial numbers are added under the item. When it passed used batch quantities, each batch entry quantity is added, with its sign, under its batch and warehouse. The bundle name is returned.

**Conditions**

- A new bundle has been created for the row.
- The two usage collections are updated only when the caller supplies them.

**Edge cases**

- The bundle is linked and the usage recorded even when the rate update is skipped.

**Evidence** [selling_controller.py L1522–1532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1522-L1532) `get_serial_and_batch_bundle`; [packed_item.py L333–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L333-L337) `set_incoming_rate_from_bundle`; [stock_controller.py L3780–3787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3780-L3787) `add_picked_batches`; [utils.py L571–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L578) `is_serial_no_wise_valuation_disabled`

---

<a id="e-ctl-trade-227"></a>

### E-CTL-TRADE-227 · Reservation cancellation reconciliation

`state` · trigger `on_cancel` · applies to Stock Reservation Entry · confidence high

Select submitted reservations for order, detail and warehouse in Partially Delivered, Delivered, Partially Used or Closed status, oldest first. Stop without matches. Snapshot deliveries and restore each cancelled row. Unless the first row is Packed Item, deduct any excess over other delivery quantity from quantity reservations after rounding to `delivered_qty` precision. Persist only changed reservations. Refresh status, bin and voucher quantities without changing voucher modification time. All modes except Serial and Batch enter the quantity pool and the excess test includes tracked balances as detailed in [E-CTL-TRADE-435](/kb/rules/e-ctl-trade-4/#e-ctl-trade-435) and [E-CTL-TRADE-436](/kb/rules/e-ctl-trade-4/#e-ctl-trade-436).

**Conditions**

- Select submitted reservations for order, detail and warehouse in Partially Delivered, Delivered, Partially Used or Closed status, oldest first. Stop without matches.

**Steps**

1. Snapshot deliveries and restore each cancelled row. Unless the first row is Packed Item, deduct any excess over other delivery quantity from quantity reservations after rounding to `delivered_qty` precision.
2. Persist only changed reservations. Refresh status, bin and voucher quantities without changing voucher modification time.

**Evidence** [selling_controller.py L1535–1573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1535-L1573) `give_back_stock_reservations`

---

<a id="e-ctl-trade-228"></a>

### E-CTL-TRADE-228 · Restoration priority

`state` · trigger `on_cancel` · applies to Stock Reservation Entry · confidence high

Use `stock_qty` or row quantity for each cancelled row. With tracked reservations, copy other deliveries' holdings and first release matching tracked units they do not hold. Release quantity reservations in order, subtracting the lesser of delivered units and nonnegative residual demand. Without tracking this is the only step. Apply any remainder to matching tracked entries again without protecting other holdings.

**Conditions**

- Use `stock_qty` or row quantity for each cancelled row.

**Steps**

1. With tracked reservations, copy other deliveries' holdings and first release matching tracked units they do not hold.
2. Release quantity reservations in order, subtracting the lesser of delivered units and nonnegative residual demand. Without tracking this is the only step.
3. Apply any remainder to matching tracked entries again without protecting other holdings.

**Evidence** [selling_controller.py L1576–1592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1576-L1592) `give_back_row_qty`; [selling_controller.py L1632–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1632-L1638) `give_back_qty`

---

<a id="e-ctl-trade-229"></a>

### E-CTL-TRADE-229 · Release tracked deliveries

`calculation` · trigger `on_cancel` · applies to Stock Reservation Entry · confidence high

Work through reservation entries with remaining demand rounded at Serial and Batch Entry quantity precision. Protect delivered serials also held by other deliveries once each. For batches consume the lesser of held and delivered, snapping to full delivery for a shortfall rounded to 9 places below one quantity precision unit. From free units release one matching serial if free and at least one unit remains. For batches take the minimum of free, matching and remaining units and snap positive takes to the free balance by the same test. Subtract positive snapped releases from child and reservation, persisting the child. Consume serials once and reduce batch and demand by raw takes only.

**Conditions**

- Work through reservation entries with remaining demand rounded at Serial and Batch Entry quantity precision.

**Steps**

1. Protect delivered serials also held by other deliveries once each. For batches consume the lesser of held and delivered, snapping to full delivery for a shortfall rounded to 9 places below one quantity precision unit.
2. From free units release one matching serial if free and at least one unit remains. For batches take the minimum of free, matching and remaining units and snap positive takes to the free balance by the same test.
3. Subtract positive snapped releases from child and reservation, persisting the child. Consume serials once and reduce batch and demand by raw takes only.

**Formula**

Free quantity equals `delivered_qty` minus protected units. Reported release equals total raw takes.

**Evidence** [selling_controller.py L1595–1629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1595-L1629) `give_back_serial_batch`; [selling_controller.py L1641–1656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1641-L1656) `get_held_qty`; [stock_reservation_entry.py L1393–1397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1393-L1397) `get_qty_up_to_rounding`

---

<a id="e-ctl-trade-230"></a>

### E-CTL-TRADE-230 · Delivered tracking source

`calculation` · trigger `called-by:SellingController.update_stock_reservation_entries; called-by:give_back_row_qty; called-by:StockController.update_stock_reservation_entries; called-by:StockController.set_own_serial_batch_usage` · applies to selling transactions · confidence high

Use a populated bundle in preference to direct fields. Collect each entry serial and sum absolute quantities per populated batch, allowing one entry to contribute both. Without a bundle parse direct serials and assign the absolute stock quantity or fallback row quantity to the direct batch. Missing fields yield empty collections. The same reading is used outside sales, when stock entries and subcontracting receipts consume reservations and when a voucher reads its own serial and batch usage during ledger cancellation.

**Conditions**

- Use a populated bundle in preference to direct fields.

**Formula**

Bundle batch consumption equals sum of absolute entry quantities.

**Evidence** [selling_controller.py L1659–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1659-L1684) `get_delivered_serial_batch_for_reservation`; [stock_controller.py L2631–2633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2631-L2633) `StockController.update_stock_reservation_entries`; [stock_controller.py L2728–2733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2728-L2733) `StockController.set_own_serial_batch_usage`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-231"></a>

### E-CTL-TRADE-231 · Status membership

`validation` · trigger `validate of Supplier Quotation, Material Request and Employee` · applies to status-tracked documents · confidence high

The caller supplies the candidate status and permitted options. Accept exact membership without changing the candidate. No fallback status is chosen here. Supplier Quotation, Material Request and Employee validation call this check with their own option lists, setting a missing status to Draft first on the two documents.

**Conditions**

- The caller supplies the candidate status and permitted options.

**Refused when**

- For any other value refuse the operation and enumerate the available options.

**Evidence** [status_updater.py L19–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L19-L21) `validate_status`; [supplier_quotation.py L125–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L125-L132) `SupplierQuotation.validate`; [material_request.py L200–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L200-L207) `MaterialRequest.validate`; [employee.py L121–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L121-L123) `Employee.validate`

---

<a id="e-ctl-trade-232"></a>

### E-CTL-TRADE-232 · Discard state

`state` · trigger `on_discard` · applies to status-tracked documents · confidence high

The document schema contains a status field. Persist Cancelled directly on discard. Without the field do nothing.

**Conditions**

- The document schema contains a status field.

**Evidence** [status_updater.py L207–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L207-L209) `StatusUpdater.on_discard`

---

<a id="e-ctl-trade-233"></a>

### E-CTL-TRADE-233 · Apply a status transition

`state` · trigger `called-by:StatusUpdater.set_status` · applies to status-tracked documents · confidence high

For a new amendment set Draft in memory. Other new documents and existing unmapped types exit without evaluation. For a mapped saved document remember the original, stage any truthy requested status, then derive status. Only a derived difference from the original triggers transition handling. Add a translated Label comment except for Cancelled, Partially Ordered, Ordered, Issued or Transferred. Set in memory and persist only if update is true, touching modification time by default.

**Conditions**

- For a new amendment set Draft in memory. Other new documents and existing unmapped types exit without evaluation.

**Steps**

1. For a mapped saved document remember the original, stage any truthy requested status, then derive status. Only a derived difference from the original triggers transition handling.
2. Add a translated Label comment except for Cancelled, Partially Ordered, Ordered, Issued or Transferred. Set in memory and persist only if update is true, touching modification time by default.

**Edge cases**

- If a staged value computes back to the original, this method does not explicitly restore the in-memory field.
- The label comment is added whenever the derived status changes, even when the caller does not ask for the status to be stored.

**Evidence** [status_updater.py L215–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L215-L234) `StatusUpdater.set_status`

---

<a id="e-ctl-trade-234"></a>

### E-CTL-TRADE-234 · Status precedence

`state` · trigger `called-by:StatusUpdater.get_status` · applies to status-tracked documents · confidence high

Mapped document types have ordered candidate lists. Unmapped types return their existing status value, possibly absent. Scan candidates from last to first. Accept the first unconditional candidate, true restricted expression or successful named document predicate. Expressions see document data, date helpers and database lookup. Return a status mapping, keeping current status when nothing matches.

**Conditions**

- Mapped document types have ordered candidate lists. Unmapped types return their existing status value, possibly absent.

**Porting notes**

- A document-specific override can return additional fields.

**Evidence** [status_updater.py L236–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L236-L281) `StatusUpdater.get_status`

---

<a id="e-ctl-trade-235"></a>

### E-CTL-TRADE-235 · Lead progress

`state` · trigger `called-by:StatusUpdater.get_status` · applies to Lead · confidence high

For a Lead evaluate the following outcomes in descending priority. A linked customer gives Converted. A submitted non-Lost party quotation gives Quotation. A non-Lost party opportunity gives Opportunity. A submitted lost quotation gives Lost Quotation. Without those links reset Opportunity, Quotation or Lost Quotation to Open and otherwise retain the current value. Test existence by `lead_name` on Customer and `party_name` on Opportunity or Quotation. There is no party-type restriction or submission test on opportunities.

**Conditions**

- For a Lead evaluate the following outcomes in descending priority.

**Evidence** [status_updater.py L25–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L25-L31) `<module>`; [status_updater.py L260–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L281) `StatusUpdater.get_status`; [lead.py L250–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L250-L251) `Lead.has_customer`; [lead.py L253–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L253-L254) `Lead.has_opportunity`; [lead.py L256–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L256-L259) `Lead.has_quotation`; [lead.py L261–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L261-L262) `Lead.has_lost_quotation`

---

<a id="e-ctl-trade-236"></a>

### E-CTL-TRADE-236 · Opportunity progress

`state` · trigger `called-by:StatusUpdater.get_status` · applies to Opportunity · confidence high

For an Opportunity preserve Closed before all other decisions. Submitted quotations linked on the header or via `prevdoc_docname` give Converted if Ordered or Partially Ordered, otherwise Quotation if outside Lost, Cancelled and Expired. Without an active quote a submitted header-linked lost quote or existing Lost gives Lost. Reset stale Quotation to Open and otherwise retain the current value. Active and ordered queries select distinct quotation names including header-only matches through a left join.

**Conditions**

- For an Opportunity preserve Closed before all other decisions.

**Evidence** [status_updater.py L32–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L32-L39) `<module>`; [status_updater.py L260–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L281) `StatusUpdater.get_status`; [opportunity.py L429–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L429-L433) `Opportunity.has_active_quotation`; [opportunity.py L435–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L435-L439) `Opportunity.has_ordered_quotation`; [opportunity.py L441–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L441-L456) `Opportunity.get_linked_quotations`; [opportunity.py L458–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L458-L471) `Opportunity.has_lost_quotation`

---

<a id="e-ctl-trade-237"></a>

### E-CTL-TRADE-237 · Customer quotation progress

`state` · trigger `called-by:StatusUpdater.get_status` · applies to Quotation · confidence high

Cancellation wins. Ordering considers submitted children with positive `ordered_qty`. When alternatives occur, group a main option with following alternatives and keep those linked by row and code to submitted sales order items, or the first when none qualify. Keep standalone rows. With any ordered rows choose Ordered if all retained rows have ordered units at least `stock_qty`, otherwise Partially Ordered. Without orders preserve Lost, else choose Open on submission or Draft. Even a row needing zero stock units must have an entry in the positive ordered quantity map to count as fully ordered.

**Conditions**

- Cancellation wins. Ordering considers submitted children with positive `ordered_qty`.

**Steps**

1. When alternatives occur, group a main option with following alternatives and keep those linked by row and code to submitted sales order items, or the first when none qualify. Keep standalone rows.
2. With any ordered rows choose Ordered if all retained rows have ordered units at least `stock_qty`, otherwise Partially Ordered. Without orders preserve Lost, else choose Open on submission or Draft.

**Evidence** [status_updater.py L40–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L40-L47) `<module>`; [status_updater.py L260–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L281) `StatusUpdater.get_status`; [quotation.py L210–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L210-L226) `Quotation.get_ordered_status`; [quotation.py L738–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L738-L746) `get_ordered_items`; [quotation.py L228–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L228-L260) `Quotation.get_valid_items`; [quotation.py L262–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L262-L263) `Quotation.is_fully_ordered`; [quotation.py L265–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L265-L266) `Quotation.is_partially_ordered`

---

<a id="e-ctl-trade-238"></a>

### E-CTL-TRADE-238 · Supplier quotation progress

`state` · trigger `called-by:StatusUpdater.get_status` · applies to Supplier Quotation · confidence high

Cancellation wins. Count submitted children with positive `ordered_qty`. With any such quantities choose Ordered when each row meets `stock_qty`, Partially Ordered otherwise. Next preserve Stopped, then choose Expired for a submitted quotation with `valid_till` strictly before today. Otherwise choose Submitted on submission or Draft. Even a row needing zero stock units must have an entry in the positive ordered quantity map to count as fully ordered.

**Conditions**

- Cancellation wins. Count submitted children with positive `ordered_qty`.

**Evidence** [status_updater.py L48–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L48-L59) `<module>`; [status_updater.py L260–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L281) `StatusUpdater.get_status`; [supplier_quotation.py L183–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L183-L193) `SupplierQuotation.get_ordered_status`; [supplier_quotation.py L415–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L415-L423) `get_ordered_items`; [supplier_quotation.py L195–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L195-L196) `SupplierQuotation.is_fully_ordered`; [supplier_quotation.py L198–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L198-L199) `SupplierQuotation.is_partially_ordered`

---

<a id="e-ctl-trade-239"></a>

### E-CTL-TRADE-239 · Sales order priorities

`state` · trigger `called-by:StatusUpdater.get_status` · applies to Sales Order · confidence high

Preserve On Hold first and Closed unless cancelled. Then choose Cancelled for docstatus 2. Remaining non-submitted orders are Draft. For submitted orders count delivery complete at `per_delivered` at least 100 or with `skip_delivery_note`. Billing completes at `per_billed` at least 100. Choose Completed when both complete. Otherwise Requested `advance_payment_status` gives To Pay. Then choose To Deliver if only billing is complete, To Bill if only delivery is complete or To Deliver and Bill if neither.

**Conditions**

- Preserve On Hold first and Closed unless cancelled. Then choose Cancelled for docstatus 2. Remaining non-submitted orders are Draft.

**Edge cases**

- The On Hold test has no document state condition, so an order still carrying On Hold stays On Hold even after cancellation.

**Evidence** [status_updater.py L60–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L60-L85) `<module>`; [status_updater.py L260–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L281) `StatusUpdater.get_status`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-240"></a>

### E-CTL-TRADE-240 · Purchase order priorities

`state` · trigger `called-by:StatusUpdater.get_status` · applies to Purchase Order · confidence high

Preserve Closed unless cancelled, then On Hold, then choose Cancelled on cancellation, then preserve Delivered. Progress rules require submission. Choose Completed for `per_received` at least 100 and `per_billed` exactly 100. Otherwise Initiated `advance_payment_status` gives To Pay. Below full receipt choose To Receive and Bill for billing below 100 or To Receive at exactly 100. Full receipt with billing below 100 gives To Bill. Unmatched cases including excess billing fall back to Draft.

**Conditions**

- Preserve Closed unless cancelled, then On Hold, then choose Cancelled on cancellation, then preserve Delivered. Progress rules require submission.

**Evidence** [status_updater.py L86–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L86-L109) `<module>`; [status_updater.py L260–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L281) `StatusUpdater.get_status`

---

<a id="e-ctl-trade-241"></a>

### E-CTL-TRADE-241 · Delivery billing state

`state` · trigger `called-by:StatusUpdater.get_status` · applies to Delivery Note · confidence high

Preserve Closed unless cancelled. Cancellation gives Cancelled. Progress requires submission. In priority order choose Return for `is_return` equal to one with zero `per_billed`, Return Issued at exactly 100 `per_returned`, Completed at exactly 100 billed, Partially Billed strictly between zero and 100 or To Bill at zero. Fall back to Draft.

**Conditions**

- Preserve Closed unless cancelled. Cancellation gives Cancelled. Progress requires submission.

**Evidence** [status_updater.py L110–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L110-L119) `<module>`; [status_updater.py L260–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L281) `StatusUpdater.get_status`

---
