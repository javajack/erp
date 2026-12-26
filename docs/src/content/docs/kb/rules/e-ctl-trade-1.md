---
title: "E-CTL-TRADE: rules 001 to 120"
description: "Rule catalogue for Buying, selling, returns and status tracking controllers, part 1 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 5 for [Buying, selling, returns and status tracking controllers](/kb/trade/e-ctl-trade/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-trade-001"></a>

### E-CTL-TRADE-001 · Price field permission levels

`permission` · trigger `called-by:BuyingController.__setup__ (framework set-up of every document class that extends BuyingController)` · applies to buying transactions · confidence high

Buying setup exempts `buying_price_list` and `price_list_currency` from field permission level checks. It sets no other exemption here.

**Evidence** [buying_controller.py L53–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L53-L54) `BuyingController.__setup__`

---

<a id="e-ctl-trade-002"></a>

### E-CTL-TRADE-002 · Buying validation sequence

`validation` · trigger `validate` · applies to buying transactions · confidence high

Purchase Orders, Supplier Quotations, Material Requests, Purchase Receipts and Purchase Invoices run this buying validation through their own validate step. A Request for Quotation does not; its validate only borrows the quantity-not-zero and stock quantity steps. The controller first checks the buying terms template (`tc_name`) and prices standalone debit notes, then runs the inherited validation, then fills a missing `supplier_name` from the Supplier. It then checks item eligibility, refreshes manufacturer part numbers, checks units, derives received and stock quantities, moves tax categories for non-stock documents, checks valuation deductions and warehouses, renders addresses, checks asset returns and recurring dates, and prepares internal transfer bundles. The inherited step already fills missing values (unless the action is update-after-submit), sets internal transfer rates and writes the total in words, so those run before this controller recomputes `received_qty` and `stock_qty`.

**Conditions**

- The document class calls the buying validation through `super().validate()`.
- Inherited default filling requires a set `_action` other than update_after_submit.

**Steps**

1. Validate the terms template for buying, then price standalone debit note rows.
2. Run inherited validation, which includes default filling with `for_validate`, internal transfer pricing through `set_incoming_rate`, taxes and totals, and `set_total_in_words`.
3. Fill the supplier name, then check items, manufacturer part numbers and units.
4. Derive `received_qty`, then stock quantities, then adjust tax categories and check valuation deductions.
5. Check warehouses and source warehouses, render addresses, check asset returns and recurring dates, and create transfer bundles.

**Evidence** [buying_controller.py L56–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L76) `BuyingController.validate`; [accounts_controller.py L316–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L316-L343) `AccountsController.validate`; [accounts_controller.py L364–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L364-L400) `AccountsController.validate`; [request_for_quotation.py L85–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L85-L94) `RequestforQuotation.validate`; [purchase_order.py L218–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L218-L219) `PurchaseOrder.validate`; [supplier_quotation.py L121–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L121-L122) `SupplierQuotation.validate`; [material_request.py L188–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L188-L191) `MaterialRequest.validate`; [purchase_invoice.py L296–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L296-L303) `PurchaseInvoice.validate`; [purchase_receipt.py L287–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L287-L290) `PurchaseReceipt.validate`

---

<a id="e-ctl-trade-003"></a>

### E-CTL-TRADE-003 · Receipt and invoice validations

`validation` · trigger `validate` · applies to Purchase Receipt, Purchase Invoice · confidence high

Purchase invoices undergo the receipt compatibility check, with duplicate checking here only when `update_stock` is off. For receipts and stock-updating invoices, clean return warehouses, check rejection location and quantities, run item and putaway checks, then validate subcontracting. In that branch create material rows only for `is_old_subcontracting_flow` and load landed costs regardless of flow. For both document types including non-stock invoices, establish charge allocation, value items, synchronize accepted packages and set serial and batch bundles in that order. [E-CTL-TRADE-408](/kb/rules/e-ctl-trade-4/#e-ctl-trade-408) and [E-CTL-TRADE-411](/kb/rules/e-ctl-trade-4/#e-ctl-trade-411) through [E-CTL-TRADE-412](/kb/rules/e-ctl-trade-4/#e-ctl-trade-412) detail the inherited writes.

**Conditions**

- The invoice-specific checks run only for Purchase Invoice. Only invoices with `update_stock` off enter the duplicate check here.
- Purchase Receipt and Purchase Invoice with `update_stock` enabled enter the warehouse, item, putaway and subcontracting checks. Only `is_old_subcontracting_flow` requests material creation in this branch.
- The final allocation, valuation, package and bundle steps apply to both document types regardless of stock updating.

**Steps**

1. Purchase invoices undergo the receipt compatibility check, with duplicate checking here only when `update_stock` is off.
2. For receipts and stock-updating invoices, clean return warehouses, check rejection location and quantities, run item and putaway checks, then validate subcontracting.
3. In that branch create material rows only for `is_old_subcontracting_flow` and load landed costs regardless of flow.
4. For both document types including non-stock invoices, establish charge allocation, value items, synchronize accepted packages and set serial and batch bundles in that order.

**Evidence** [buying_controller.py L78–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L78-L100) `BuyingController.validate`

---

<a id="e-ctl-trade-004"></a>

### E-CTL-TRADE-004 · Manufacturer changes

`defaulting` · trigger `validate` · applies to buying transactions · confidence high

A saved predecessor must exist and the row name must match. The new manufacturer must be populated and different, the part number unchanged and the new item, manufacturer and part combination absent from Item Manufacturer. Use the new manufacturer's part number when available. Keep the current value on a failed lookup or when any guard fails. Read a single part number by item and manufacturer with no explicit order.

**Conditions**

- A saved predecessor must exist and the row name must match.
- The new manufacturer must be populated and different, the part number unchanged and the new item, manufacturer and part combination absent from Item Manufacturer.

**Edge cases**

- A document that was never saved keeps every entered part number, because there is no earlier version to compare with.

**Evidence** [buying_controller.py L102–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L102-L128) `BuyingController.set_manufacturer_part_no`; [item_manufacturer.py L89–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L89-L94) `_get_item_manufacturer_part_no`

---

<a id="e-ctl-trade-005"></a>

### E-CTL-TRADE-005 · Load purchase form controls

`defaulting` · trigger `onload` · applies to Purchase Receipt, Purchase Invoice, Supplier Quotation, Material Request, Request for Quotation · confidence high

When a buying form is loaded, the inherited loading runs and then the form receives `backflush_based_on`, the configured subcontract raw material basis. Submitted Purchase Receipts and Purchase Invoices also receive `allow_to_make_qc_after_submission` from the stock setting. A Purchase Order does not get any of this: it replaces the load step with its own, which only sends `can_update_items` and never calls the buying one, so the draft terms display ([E-CTL-TRADE-006](/kb/rules/e-ctl-trade-1/#e-ctl-trade-006)) is also skipped there.

**Conditions**

- The document class has no load step of its own that skips the buying one.

**Settings**

- Buying Settings.`backflush_raw_materials_of_subcontract_based_on` supplies the basis.
- Stock Settings.`allow_to_make_quality_inspection_after_purchase_or_delivery` supplies the inspection flag.

**Evidence** [buying_controller.py L130–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L130-L143) `BuyingController.onload`; [purchase_order.py L209–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L209-L210) `PurchaseOrder.onload`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-006"></a>

### E-CTL-TRADE-006 · Display buying terms

`defaulting` · trigger `onload` · applies to buying transactions · confidence high

On loading a draft that has a company and no terms text, the template name is kept, or else `default_buying_terms` is taken from the Company and written to `tc_name` on the loaded document. The text is rendered only when the cached template exists, is not disabled and is marked for buying. Rendering uses the document as context and needs read permission on the template; a template without text leaves the terms empty. A template syntax or argument error leaves the terms empty and shows an orange alert. A permission error discards the new messages and shows an alert about the permission. A template containing a double underscore attribute access is refused and that refusal is not caught. Purchase Orders do not run this step ([E-CTL-TRADE-005](/kb/rules/e-ctl-trade-1/#e-ctl-trade-005)).

**Conditions**

- The draft has a company and no terms text.

**Settings**

- Company.`default_buying_terms` supplies the fallback.

**Refused when**

- A template whose text contains a dot followed by two underscores is refused as an illegal template while the draft loads.

**Edge cases**

- A disabled or selling-only default template still has its name placed in `tc_name`, with no text.

**Evidence** [buying_controller.py L145–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L145-L150) `BuyingController.onload`; [accounts_controller.py L915–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L915-L935) `AccountsController.set_missing_terms`; [accounts_controller.py L937–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L937-L950) `AccountsController.set_missing_terms_for_display`; [terms_and_conditions.py L45–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L45-L60) `get_terms_and_conditions`

---

<a id="e-ctl-trade-007"></a>

### E-CTL-TRADE-007 · Posting date floor

`validation` · trigger `validate` · applies to Purchase Receipt, Purchase Invoice · confidence high

At least one item references a purchase order. Fetch transaction dates for distinct orders and compare dates without times. Equal dates pass. Report all later orders together. Both Purchase Receipt and Purchase Invoice validate after checking posting time and before inherited validation, including returns.

**Conditions**

- At least one item references a purchase order.

**Refused when**

- If any order date exceeds the posting date, refuse posting and show the offending orders with dates.

**Edge cases**

- Rows without a purchase order are ignored. The order of the listed orders follows an unordered set.

**Evidence** [buying_controller.py L152–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L152-L184) `BuyingController.validate_posting_date_with_po`; [purchase_receipt.py L287–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L287-L290) `PurchaseReceipt.validate`; [purchase_invoice.py L296–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L296-L303) `PurchaseInvoice.validate`

---

<a id="e-ctl-trade-008"></a>

### E-CTL-TRADE-008 · Prepare internal transfer bundles

`integration` · trigger `validate` · applies to Purchase Receipt, Purchase Invoice · confidence high

During validation of a non-return Purchase Receipt, or stock-updating Purchase Invoice, whose `is_internal_supplier` flag is set, serial and batch bundles are copied from the delivering document. The flag alone opens this step; the same-company test is applied only later when the copy direction is chosen. Bundle links are fetched for every `delivery_note_item` (receipt) or `sales_invoice_item` (invoice) reference and then merged with the packed item results, keeping names even when their bundle is empty. Processing stops only when the map has no key at all. Each row then prefers its direct reference over `delivery_note_packed_item`. A row with no accepted bundle and a populated source bundle gets a new accepted bundle. A row that already has an accepted bundle has it resized to the converted accepted quantity, even without a usable delivery match. Independently, a row with a populated source bundle runs rejected material handling with the same prior batch use.

**Conditions**

- The document is not a return, `is_internal_supplier` is set and the document is a Purchase Receipt or a Purchase Invoice with `update_stock`.

**Steps**

1. Return for a return document, a supplier without the internal flag, or a document that receives no stock.
2. Collect source bundle links by delivery or invoice detail name and merge the packed item bundles. Stop if the map has no keys.
3. Read once the batch quantity already taken out of transit by other receipts ([E-CTL-TRADE-011](/kb/rules/e-ctl-trade-1/#e-ctl-trade-011)).
4. For each row create a missing accepted bundle or resize the existing one, then handle the rejected quantity.

**Evidence** [buying_controller.py L186–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L186-L224) `BuyingController.create_package_for_transfer`; [buying_controller.py L290–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L290-L292) `BuyingController.get_delivered_row`; [buying_controller.py L242–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L242-L256) `BuyingController.get_component_packages`; [accounts_controller.py L1839–1843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1843) `AccountsController.is_stock_receipt`; [buying_controller.py L192–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L192-L224) `BuyingController.create_package_for_transfer`

---

<a id="e-ctl-trade-009"></a>

### E-CTL-TRADE-009 · Packed component rate index

`calculation` · trigger `called-by:BuyingController.set_sales_incoming_rate_for_internal_transfer` · applies to buying transactions · confidence high

Purchase rows can reference `delivery_note_packed_item`. Fetch `incoming_rate` by referenced Packed Item name in bulk. Return an empty mapping when no references exist.

**Conditions**

- Purchase rows can reference `delivery_note_packed_item`.

**Formula**

Each packed row key maps to its own `incoming_rate`.

**Evidence** [buying_controller.py L226–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L226-L240) `BuyingController.get_component_incoming_rates`

---

<a id="e-ctl-trade-010"></a>

### E-CTL-TRADE-010 · Accepted package direction

`defaulting` · trigger `called-by:BuyingController.create_package_for_transfer and BuyingController.sync_accepted_packages` · applies to buying transactions · confidence high

A purchase transfer is internal when the supplier is internal and `represents_company` matches company. Only an internal stock receipt counts as rejecting stock here, and only when `rejected_qty` times `conversion_factor`, rounded at the precision of `stock_qty`, is not zero. An internal transfer row without such rejection keeps the package of the in-transit warehouse it came out of: the system requests an unsubmitted outward copy of it at `from_warehouse`. Otherwise return an empty link for zero `stock_qty`, or request an unsubmitted inward package at the accepted warehouse excluding rejected serials. Both requests use converted accepted quantity and exclude prior batch consumption. A stock receipt means a Purchase Receipt or a Purchase Invoice with `update_stock` enabled.

**Conditions**

- A purchase transfer is internal when the supplier is internal and `represents_company` matches company.
- Only an internal stock receipt whose `rejected_qty` does not round to zero in stock units counts as rejecting stock.
- A stock receipt means a Purchase Receipt or a Purchase Invoice with `update_stock` enabled.

**Edge cases**

- The outward transit branch has no zero-quantity skip and excludes no rejected serial numbers.
- The inward branch tests the stored `stock_qty` for zero, while the copied quantity is recomputed from the accepted quantity and the factor.

**Evidence** [buying_controller.py L258–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L258-L288) `BuyingController.make_accepted_package`; [buying_controller.py L1414–1415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1414-L1415) `BuyingController.is_internal_receipt`; [buying_controller.py L1417–1419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1417-L1419) `BuyingController.keeps_transit_package`; [buying_controller.py L1421–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1421-L1423) `BuyingController.has_rejected_stock`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [accounts_controller.py L1839–1843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1843) `AccountsController.is_stock_receipt`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

---

<a id="e-ctl-trade-011"></a>

### E-CTL-TRADE-011 · Prior transit batch consumption

`calculation` · trigger `called-by:BuyingController.create_package_for_transfer and BuyingController.sync_accepted_packages` · applies to buying transactions · confidence high

Only rows with a source warehouse and delivery reference participate. Without any such row the map is empty. Join active stock entries for other vouchers of this type to bundle entries and receiving rows. Restrict item, warehouse and delivery reference independently to the current sets, requiring a batch and null serial. Prefer the original purchase row's reference over the receiving row's, checking delivery before packed reference for receipts and invoice item for invoices. Group by delivered row and batch. Retain only negative net totals as positive consumption.

**Conditions**

- Only rows with a source warehouse and delivery reference participate. Without any such row the map is empty.

**Steps**

1. Join active stock entries for other vouchers of this type to bundle entries and receiving rows. Restrict item, warehouse and delivery reference independently to the current sets, requiring a batch and null serial.
2. Prefer the original purchase row's reference over the receiving row's, checking delivery before packed reference for receipts and invoice item for invoices.
3. Group by delivered row and batch. Retain only negative net totals as positive consumption.

**Porting notes**

- MariaDB forces the item and warehouse posting index. No reservation lock appears in this read.

**Formula**

Excluded quantity equals minus the sum of signed entry quantities when the sum is negative.

**Evidence** [buying_controller.py L294–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L294-L346) `BuyingController.get_received_batch_qty`

---

<a id="e-ctl-trade-012"></a>

### E-CTL-TRADE-012 · Recover original delivery package

`defaulting` · trigger `called-by:BuyingController.sync_accepted_packages` · applies to buying transactions · confidence high

The row has a direct `delivery_note_item` on a receipt or `sales_invoice_item` otherwise. Read that child's `serial_and_batch_bundle`. Missing direct links give no package, even for components.

**Conditions**

- The row has a direct `delivery_note_item` on a receipt or `sales_invoice_item` otherwise.

**Evidence** [buying_controller.py L348–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L348-L355) `BuyingController.get_delivered_package`

---

<a id="e-ctl-trade-013"></a>

### E-CTL-TRADE-013 · Separate rejected batches

`defaulting` · trigger `called-by:BuyingController.create_package_for_transfer` · applies to buying transactions · confidence high

Returns bypass this step. Zero converted rejection requests removal and stops. Resize any selected rejection bundle and retain it if its warehouse matches. With a rejected warehouse, copy inward without submission from the selected bundle or the delivery, taking converted rejection from the end and excluding accepted serials. Exclude earlier batch consumption only for a fresh selection. Mark the copy rejected. Remove the old owned package and assign the replacement, leaving the link empty without a warehouse.

**Conditions**

- Returns bypass this step. Zero converted rejection requests removal and stops.

**Steps**

1. Resize any selected rejection bundle and retain it if its warehouse matches.
2. With a rejected warehouse, copy inward without submission from the selected bundle or the delivery, taking converted rejection from the end and excluding accepted serials. Exclude earlier batch consumption only for a fresh selection. Mark the copy rejected.
3. Remove the old owned package and assign the replacement, leaving the link empty without a warehouse.

**Edge cases**

- The replacement link is written even when the old bundle belonged to another row and was therefore not deleted.
- The header default for the rejected warehouse is applied only later in the same validation ([E-CTL-TRADE-384](/kb/rules/e-ctl-trade-4/#e-ctl-trade-384)), so a row that has none yet gets no rejected bundle at this point and any selected one it owns is removed.
- When the selected bundle is reused as the source, earlier receipts' batch quantities are not deducted again.

**Evidence** [buying_controller.py L357–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L357-L395) `BuyingController.set_rejected_package`; [buying_controller.py L76–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L76-L85) `BuyingController.validate`

---

<a id="e-ctl-trade-014"></a>

### E-CTL-TRADE-014 · Remove owned bundle

`permission` · trigger `called-by:BuyingController.set_rejected_package and BuyingController.resize_package` · applies to buying transactions · confidence high

The selected bundle exists and its `voucher_detail_no` equals this row's name. Clear the row link and force deletion without permission checks. Leave absent or foreign packages untouched.

**Conditions**

- The selected bundle exists and its `voucher_detail_no` equals this row's name.

**Edge cases**

- This helper does not check draft status itself.

**Evidence** [buying_controller.py L397–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L397-L407) `BuyingController.remove_package`

---

<a id="e-ctl-trade-015"></a>

### E-CTL-TRADE-015 · Resize a batch allocation

`state` · trigger `called-by:BuyingController.create_package_for_transfer and BuyingController.set_rejected_package` · applies to buying transactions · confidence high

The document is saved, the previous item exists by name and the converted quantity changed. Request removal for zero quantity. Otherwise replace the quantity and save without permissions only for an owned package having exactly one entry without a serial number. Other entries remain unchanged.

**Conditions**

- The document is saved, the previous item exists by name and the converted quantity changed.

**Evidence** [buying_controller.py L409–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L409-L429) `BuyingController.resize_package`

---

<a id="e-ctl-trade-016"></a>

### E-CTL-TRADE-016 · Mutual serial exclusions

`defaulting` · trigger `called-by:BuyingController.set_rejected_package and BuyingController.make_accepted_package` · applies to buying transactions · confidence high

Accepted serials require an accepted bundle. Rejected serials require nonzero `rejected_qty`. Read populated serial numbers from each respective bundle. Only the rejected side falls back to parsing `rejected_serial_no` when the bundle is absent. Failed prerequisites produce empty lists. Keep a direct list as supplied. Otherwise split text on commas and newlines, trim parts and discard blanks.

**Conditions**

- Accepted serials require an accepted bundle. Rejected serials require nonzero `rejected_qty`.

**Evidence** [buying_controller.py L431–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L431-L439) `BuyingController.get_accepted_serial_nos`; [buying_controller.py L488–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L488-L499) `BuyingController.get_rejected_serial_nos`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [buying_controller.py L280–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L280-L288) `BuyingController.make_accepted_package`; [buying_controller.py L382–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L382-L391) `BuyingController.set_rejected_package`

---

<a id="e-ctl-trade-017"></a>

### E-CTL-TRADE-017 · Rebuild mismatched draft bundles

`state` · trigger `validate` · applies to buying transactions · confidence high

After valuation, a non-return internal supplier stock receipt revisits every row that has an accepted bundle still in draft. The wanted pair is the source warehouse with direction Outward when the row keeps the transit bundle (same-company transfer with no rejected stock), otherwise the accepted warehouse with direction Inward. A bundle that already matches is left alone. When the direction differs, the delivered bundle is the copy source where one is found, otherwise the current bundle. The row gets a new bundle built from that source, excluding batch quantity already received by other receipts, and the old bundle is then force deleted without permission checks and without testing which row owns it.

**Conditions**

- The internal supplier stock receipt is not a return and the linked accepted bundle exists in draft.
- The warehouse or direction must differ from the required outward transit or inward accepted pair.

**Steps**

1. When direction changes prefer the delivered package, otherwise use the current package.
2. Load prior batch consumption once on demand, rebuild the accepted allocation with the delivered row's exclusion, then forcibly delete the replaced package without permission checks.

**Edge cases**

- A row whose stock quantity is zero and needs an inward bundle gets an empty link, and its old bundle is still deleted.
- A missing bundle record or a submitted or cancelled bundle is skipped.
- Quantity changes alone are not handled here; they go through resizing ([E-CTL-TRADE-015](/kb/rules/e-ctl-trade-1/#e-ctl-trade-015)).

**Evidence** [buying_controller.py L441–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L441-L486) `BuyingController.sync_accepted_packages`

---

<a id="e-ctl-trade-018"></a>

### E-CTL-TRADE-018 · Value an unlinked debit note

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

The return updates stock and lacks `return_against`. Only rates at or below zero are replaced. Resolve supplier defaults, buying price currency and exchange first. Request incoming value without requiring a rate, using item, warehouse, posting date and time, bundle, company, voucher and row, with converted signed quantity rounded to `stock_qty` precision. Convert the value to transaction units and currency, round at rate precision and clear percentage discount, amount discount and margin. Leave positive rates unchanged. [E-CTL-TRADE-398](/kb/rules/e-ctl-trade-4/#e-ctl-trade-398) through [E-CTL-TRADE-400](/kb/rules/e-ctl-trade-4/#e-ctl-trade-400) cover valuation selection.

**Conditions**

- The return updates stock and lacks `return_against`. Only rates at or below zero are replaced.

**Steps**

1. Resolve supplier defaults, buying price currency and exchange first.
2. Request incoming value without requiring a rate, using item, warehouse, posting date and time, bundle, company, voucher and row, with converted signed quantity rounded to `stock_qty` precision.
3. Convert the value to transaction units and currency, round at rate precision and clear percentage discount, amount discount and margin. Leave positive rates unchanged.

**Refused when**

- If a positive valuation produces zero after rounding, stop and direct the user to increase rate precision or supply a rate.

**Edge cases**

- Only Purchase Invoice has the `update_stock` field, so a Purchase Receipt return without an original is not repriced here.
- A negative entered rate is replaced too. The step runs before the inherited validation, so it sees the values as entered.

**Formula**

Rate equals `valuation_rate` times `conversion_factor` divided by `exchange_rate`, rounded at rate precision.

**Evidence** [buying_controller.py L501–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L501-L539) `BuyingController.set_rate_for_standalone_debit_note`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`

---

<a id="e-ctl-trade-019"></a>

### E-CTL-TRADE-019 · Debit note exchange fallback

`calculation` · trigger `called-by:BuyingController.set_rate_for_standalone_debit_note` · applies to buying transactions · confidence high

Use document currency first and the supplier's `default_currency` second. Treat an absent currency or company currency as parity. Otherwise take numeric `conversion_rate` with a fallback of one.

**Conditions**

- Use document currency first and the supplier's `default_currency` second.

**Formula**

Exchange divisor equals one at parity, otherwise `conversion_rate` or one.

**Evidence** [buying_controller.py L541–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L541-L546) `BuyingController.get_standalone_debit_note_exchange_rate`

---

<a id="e-ctl-trade-020"></a>

### E-CTL-TRADE-020 · Debit note unit factor

`defaulting` · trigger `called-by:BuyingController.set_rate_for_standalone_debit_note` · applies to buying transactions · confidence high

Read stock and purchase units from the cached item, using empty defaults if unavailable. When the unit is absent choose `purchase_uom` then `stock_uom` and replace even an existing factor through a strict lookup. Return one for the stock unit. Otherwise prefer a nonzero row factor over another lookup. [E-CTL-TRADE-413](/kb/rules/e-ctl-trade-4/#e-ctl-trade-413) limits strict refusal to stock items and explains the fallback.

**Conditions**

- Read stock and purchase units from the cached item, using empty defaults if unavailable.

**Refused when**

- A missing or zero result in strict mode for a stock item requires a conversion for the given unit and item.

**Edge cases**

- A row without an item code and without a unit ends with a factor of one. The chosen unit and factor are written onto the row.

**Evidence** [buying_controller.py L549–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L549-L567) `BuyingController.get_standalone_debit_note_conversion_factor`; [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`

---

<a id="e-ctl-trade-021"></a>

### E-CTL-TRADE-021 · Purchase party defaults

`defaulting` · trigger `validate (inherited default filling, unless the action is update_after_submit); mapping of a Purchase Order into a Purchase Receipt or Purchase Invoice; Purchase Invoice set_missing_values through its own override` · applies to buying transactions · confidence high

Purchase default filling first runs the inherited step, which by itself only sets today's posting or transaction date in test mode. It then takes a supplier from item defaults if empty and sets the buying price list currency. With a supplier, the party details for that supplier are fetched for the company, document type, `supplier_address`, `shipping_address`, `dispatch_address`, `billing_address` and `contact_person`; a returned value is written only where the field is currently null and the value is not null, so empty strings and zeros are kept. Contact fields are then refreshed only when `contact_person` changed, and only those the client did not send. Finally item details are filled for every row with the validation flag.

**Conditions**

- The party lookup requires a supplier. It suppresses the payment terms template when `ignore_default_payment_terms_template` is set and passes on the `ignore_permissions` flag.

**Steps**

1. Select supplier and buying currency.
2. With a supplier, fill gaps from party details using company, document type, supplier, shipping, dispatch and billing addresses and contact. Forward the permission bypass and suppress terms template lookup when `ignore_default_payment_terms_template` is set. Refresh contact details.
3. Always request missing item details with the validation flag.

**Refused when**

- The party lookup refuses a user without permission on the supplier when permissions are not ignored.

**Porting notes**

- The party lookup and item detail lookup are owned by other modules; only their inputs are stated here.

**Evidence** [buying_controller.py L569–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L569-L594) `BuyingController.set_missing_values`; [accounts_controller.py L316–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L316-L343) `AccountsController.validate`; [accounts_controller.py L1010–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1010-L1015) `AccountsController.set_missing_values`; [document.py L2430–2443](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2430-L2443) `Document.update_if_missing`; [transaction_base.py L354–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L354-L361) `TransactionBase.set_contact_details`; [party.py L164–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L164-L167) `_get_party_details`; [purchase_order.py L888–890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L888-L890) `set_missing_values`

---

<a id="e-ctl-trade-022"></a>

### E-CTL-TRADE-022 · Purchase charge defaults

`defaulting` · trigger `called-by:BuyingController.set_missing_values` · applies to buying transactions · confidence high

After party and item defaults, a Purchase Receipt, or any document with `update_stock` set, recalculates its returned Actual valuation charges ([E-CTL-TRADE-390](/kb/rules/e-ctl-trade-4/#e-ctl-trade-390)). Independently, when the document has a taxes table, names a `taxes_and_charges` template, has no tax rows yet and is not being filled during validation, every row of the Purchase Taxes and Charges Template is appended in template order without its identity and system fields.

**Conditions**

- Template rows are added only when `for_validate` is false and the taxes table is empty.

**Evidence** [buying_controller.py L596–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L596-L605) `BuyingController.set_missing_values`; [accounts_controller.py L3939–3959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3939-L3959) `_get_taxes_and_charges`

---

<a id="e-ctl-trade-023"></a>

### E-CTL-TRADE-023 · Posting date exchange rate on mapped purchase documents

`defaulting` · trigger `called-by:make_purchase_receipt and make_purchase_invoice (mapping a Purchase Order, before default filling)` · applies to buying transactions · confidence high

When a Purchase Order is mapped into a Purchase Receipt or Purchase Invoice, the mapped exchange rate is replaced if the document has a currency, Buying Settings enables `use_transaction_date_exchange_rate` and no row already references a purchase receipt or invoice. The document flag of the same name is set to 1 and `conversion_rate` becomes the buying quote to company currency on `posting_date`. Equal currencies give 1. Otherwise a stored record for the direction is used, then the inverse of an opposite record, then a pegged or external provider rate. The result can be zero when the provider is disabled or the lookup fails, and that zero is still written.

**Conditions**

- Currency is set, Buying Settings enables `use_transaction_date_exchange_rate` and no row references a purchase receipt or invoice.

**Settings**

- Buying Settings.`use_transaction_date_exchange_rate` enables replacement.

**Refused when**

- A currency code that does not exist is refused.
- A missing transaction date for the lookup is refused.
- A provider fetch by a user who is not a system user is refused with a permission error, which is not swallowed.

**Edge cases**

- When the failure is not a permission error, the user is shown a message asking for a manual exchange record and the rate becomes zero.

**Evidence** [buying_controller.py L607–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L607-L619) `BuyingController.set_transaction_date_exchange_rate`; [purchase_order.py L888–890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L888-L890) `set_missing_values`; [utils.py L105–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L105-L137) `get_exchange_rate`; [utils.py L146–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L146-L157) `get_exchange_rate`; [utils.py L201–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L201-L210) `get_exchange_rate`

---

<a id="e-ctl-trade-024"></a>

### E-CTL-TRADE-024 · First supplier default

`defaulting` · trigger `called-by:BuyingController.set_missing_values and BuyingController.set_rate_for_standalone_debit_note` · applies to buying transactions · confidence high

The supplier field exists and is empty. Scan rows in order. Look up `default_supplier` for item and company, then for its group and company when absent. Stop at the first hit, leaving supplier empty if none exists.

**Conditions**

- The supplier field exists and is empty.

**Edge cases**

- Only the item's own Item Group is consulted, not parent groups or the brand.

**Evidence** [buying_controller.py L621–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L621-L634) `BuyingController.set_supplier_from_item_default`; [buying_controller.py L502–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L502-L505) `BuyingController.set_rate_for_standalone_debit_note`; [buying_controller.py L570–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L570-L573) `BuyingController.set_missing_values`

---

<a id="e-ctl-trade-025"></a>

### E-CTL-TRADE-025 · Move service taxes to total

`defaulting` · trigger `validate` · applies to buying transactions · confidence high

The document supports taxes and has neither stock nor asset items. Only purchase orders, invoices and receipts contribute rows marked `is_fixed_asset` to the asset list. Switch Valuation and Valuation and Total categories to Total. Notify once when a category changed. Other categories stay as entered. The stock set contains only Item names among the distinct row codes with `is_stock_item` equal to one. No codes give an empty set.

**Conditions**

- The document supports taxes and has neither stock nor asset items. Only purchase orders, invoices and receipts contribute rows marked `is_fixed_asset` to the asset list.

**Evidence** [buying_controller.py L636–639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L636-L639) `BuyingController.validate_stock_or_nonstock_items`; [buying_controller.py L674–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L674-L683) `BuyingController.update_tax_category`; [buying_controller.py L772–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L772-L776) `BuyingController.get_asset_items`; [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `AccountsController.get_stock_items`

---

<a id="e-ctl-trade-026"></a>

### E-CTL-TRADE-026 · Valuation deduction eligibility

`validation` · trigger `validate` · applies to buying transactions · confidence high

At least one tax has category Valuation and `add_deduct_tax` set to Deduct. Compare only those rows with the allowed source account heads. Other deductions bypass this test.

**Conditions**

- At least one tax has category Valuation and `add_deduct_tax` set to Deduct.

**Refused when**

- Reject a deduction whose account is outside the allowed set and identify the row and incompatible category.

**Evidence** [buying_controller.py L641–644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L641-L644) `BuyingController.validate_deduct_with_valuation_taxes`; [accounts_controller.py L4075–4076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4075-L4076) `is_deduct_with_valuation`; [accounts_controller.py L4079–4093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4079-L4093) `validate_deduct_with_valuation_category`

---

<a id="e-ctl-trade-027"></a>

### E-CTL-TRADE-027 · Inherited deduction accounts

`validation` · trigger `called-by:BuyingController.validate_deduct_with_valuation_taxes` · applies to buying transactions · confidence high

When validation finds a Valuation deduction, it requests allowed heads. That lookup first gathers source names. Collect distinct nonempty purchase order, receipt, invoice and supplier quotation references plus `amended_from`, `return_against` and the Auto Repeat `reference_document` if linked. With no names allow nothing. Otherwise allow distinct account heads on Purchase Taxes and Charges matching those parents, nonzero docstatus, Valuation category and Deduct direction.

**Conditions**

- A Valuation tax specifies Deduct. Query heads only for a nonempty source set.

**Edge cases**

- Cancelled rows qualify and the query omits a parent type constraint.

**Evidence** [buying_controller.py L646–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L646-L652) `BuyingController.get_deduct_with_valuation_source_names`; [buying_controller.py L654–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L654-L672) `BuyingController.get_deduct_with_valuation_heads_from_source`; [buying_controller.py L641–644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L641-L644) `BuyingController.validate_deduct_with_valuation_taxes`; [accounts_controller.py L4075–4076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4075-L4076) `is_deduct_with_valuation`

**Audit** round 1 (before the re-read): inaccurate

---

<a id="e-ctl-trade-028"></a>

### E-CTL-TRADE-028 · Document-level asset block

`validation` · trigger `validate` · applies to Purchase Receipt, Purchase Invoice · confidence high

Only purchase receipt and invoice returns qualify. A submitted asset must reference the original purchase, and `return_against` must be present for the block. For a receipt or stock-updating invoice where every fixed asset row references its original detail, test only assets missing the detail link. Otherwise test all submitted assets of that purchase. After passing, check remaining assets by detail.

**Conditions**

- Only purchase receipt and invoice returns qualify. A submitted asset must reference the original purchase, and `return_against` must be present for the block.

**Refused when**

- If a submitted asset matches this scope, stop and require cancellation of the linked assets.

**Edge cases**

- An empty set of fixed asset rows satisfies the all-rows test.

**Evidence** [buying_controller.py L685–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L685-L706) `BuyingController.validate_asset_return`

---

<a id="e-ctl-trade-029"></a>

### E-CTL-TRADE-029 · Asset capacity after return

`validation` · trigger `called-by:BuyingController.validate_assets_left_after_return` · applies to Purchase Receipt, Purchase Invoice · confidence high

Skip non-stock-updating invoices and rows without both a fixed asset flag and original detail. Stop if no details remain. Group absolute returned quantities by original receipt or invoice row, remembering the first reporting row. Subtract other submitted returns of the same document type and current returns from original quantity. Compare against grouped `asset_quantity` for assets with docstatus below 2. The grouping helper excludes a named asset only when supplied.

**Conditions**

- Skip non-stock-updating invoices and rows without both a fixed asset flag and original detail. Stop if no details remain.

**Steps**

1. Group absolute returned quantities by original receipt or invoice row, remembering the first reporting row.
2. Subtract other submitted returns of the same document type and current returns from original quantity.
3. Compare against grouped `asset_quantity` for assets with docstatus below 2. The grouping helper excludes a named asset only when supplied.

**Refused when**

- If linked asset quantity exceeds retained quantity, identify the item and counts and require removal of surplus drafts or cancellation of surplus submitted assets.

**Edge cases**

- Earlier submitted returns are counted by original detail row without testing whether they moved stock, so a value-only invoice return with a quantity against the row also reduces the retained quantity.
- The asset count and the row quantity are compared as stored, with no unit conversion, and only a strictly greater asset count refuses.

**Porting notes**

- The aggregate reads show no lock against simultaneous returns.

**Formula**

Retained quantity equals original quantity minus summed absolute earlier and current returned quantities.

**Evidence** [buying_controller.py L708–733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L708-L733) `BuyingController.validate_assets_left_after_return`; [buying_controller.py L735–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L735-L742) `BuyingController.get_returned_asset_qty`; [buying_controller.py L744–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L744-L770) `BuyingController.get_qty_kept_after_return`; [buying_controller.py L2203–2213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2203-L2213) `get_linked_asset_qty`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-030"></a>

### E-CTL-TRADE-030 · Distinct receiving warehouse

`validation` · trigger `validate` · applies to buying transactions · confidence high

An item specifies `from_warehouse`. Compare it with the receiving warehouse. A missing source skips this comparison.

**Conditions**

- An item specifies `from_warehouse`.

**Refused when**

- When the two warehouses match, refuse the row and identify both warehouse fields.

**Evidence** [buying_controller.py L778–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L778-L787) `BuyingController.validate_from_warehouse`

---

<a id="e-ctl-trade-031"></a>

### E-CTL-TRADE-031 · Subcontract source conflict

`validation` · trigger `validate` · applies to buying transactions · confidence high

The buyer marks the document `is_subcontracted`. No item may also supply `from_warehouse`. An empty source passes.

**Conditions**

- The buyer marks the document `is_subcontracted`.

**Refused when**

- Refuse a populated source on a subcontract and tell the user the supplier warehouse selection conflicts with supplying material.

**Evidence** [buying_controller.py L789–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L789-L794) `BuyingController.validate_from_warehouse`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-032"></a>

### E-CTL-TRADE-032 · Address text

`defaulting` · trigger `validate` · applies to buying transactions · confidence high

A supplier, shipping, dispatch or billing address is selected. Render each selected address without checking permissions into its matching display field, using `address_display` for the supplier. Missing selections leave display text untouched.

**Conditions**

- A supplier, shipping, dispatch or billing address is selected.

**Evidence** [buying_controller.py L796–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L796-L808) `BuyingController.set_supplier_address`

---

<a id="e-ctl-trade-033"></a>

### E-CTL-TRADE-033 · Expense and contra resolution

`validation` · trigger `called-by:BuyingController.set_gl_entry_for_purchase_expense, which resolves the accounts through get_validated_purchase_expense_details and get_purchase_expense_account` · applies to buying transactions · confidence high

Resolve both accounts for the item and company before preparing an expense pair. Start with item defaults. Replace the pair with group and then brand defaults while `purchase_expense_account` is missing. Fill each remaining gap independently from Company and check `purchase_expense_account` before `purchase_expense_contra_account`.

**Conditions**

- Resolve both accounts for the item and company before preparing an expense pair.

**Steps**

1. Start with item defaults. Replace the pair with group and then brand defaults while `purchase_expense_account` is missing.
2. Fill each remaining gap independently from Company and check `purchase_expense_account` before `purchase_expense_contra_account`.

**Refused when**

- If either remains missing, require the named account in company or item defaults.

**Edge cases**

- The group lookup reads only the item's direct Item Group and the brand lookup only its brand. A contra account set on the item is discarded whenever the item has no expense account, because the pair is then replaced even when the group or brand has no row for the company.

**Porting notes**

- The item and company lookup uses request caching.

**Evidence** [buying_controller.py L810–826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L810-L826) `BuyingController.get_validated_purchase_expense_details`; [buying_controller.py L2216–2241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2216-L2241) `get_purchase_expense_account`; [item_group.py L90–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L90-L100) `get_item_group_defaults`; [brand.py L34–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.py#L34-L45) `get_brand_defaults`; [item.py L1720–1730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1720-L1730) `get_item_defaults`

---

<a id="e-ctl-trade-034"></a>

### E-CTL-TRADE-034 · Purchase expense pair

`posting` · trigger `on_submit GL generation of Purchase Receipt and stock-updating Purchase Invoice (E-CTL-TRADE-394)` · applies to Purchase Receipt, Purchase Invoice · confidence high

For Purchase Receipts and stock-updating Purchase Invoices with expense booking enabled, skip nonstock items. Resolve and validate both accounts under [E-CTL-TRADE-033](/kb/rules/e-ctl-trade-1/#e-ctl-trade-033) before checking value. Skip an empty details result. Round valuation times signed stock quantity and any landed cost separately at base amount precision under [E-CTL-TRADE-407](/kb/rules/e-ctl-trade-4/#e-ctl-trade-407), then subtract landed cost without rounding again. Skip zero, otherwise append an expense debit and matching contra credit with reciprocal accounts, row cost center and item remarks. The builder passes the item but drops the supplied currency, which [E-CTL-TRADE-395](/kb/rules/e-ctl-trade-4/#e-ctl-trade-395) resolves again.

**Conditions**

- The integer expense switch is enabled, the invoice updates stock where applicable and the item is stock. Account validation precedes the nonzero amount test.

**Settings**

- Accounts Settings.`book_stock_expense_gl_entries` enables this pair.

**Refused when**

- If either remains missing, require the named account in company or item defaults.

**Edge cases**

- Only the accepted `stock_qty` is multiplied by the rate, so the value of rejected quantity is not part of this pair.
- Return rows produce negative amounts in the same two columns.
- The difference of the two rounded values is not rounded again before the zero test.
- The details lookup always returns both keys, so its empty-result skip never fires.

**Formula**

Expense equals round(`valuation_rate` × `stock_qty`) minus round(`landed_cost_voucher_amount`) at `base_amount` precision.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Purchase expense | Purchase expense contra | Signed base expense after landed cost exclusion. | Voucher-wide cancellation swaps debit and credit under E-CTL-TRADE-396. |

**Evidence** [buying_controller.py L828–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L828-L881) `BuyingController.set_gl_entry_for_purchase_expense`; [stock_controller.py L2473–2518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2473-L2518) `StockController.add_gl_entry`; [buying_controller.py L810–826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L810-L826) `BuyingController.get_validated_purchase_expense_details`; [general_ledger.py L824–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L824-L846) `make_reverse_gl_entries`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-ctl-trade-035"></a>

### E-CTL-TRADE-035 · Words for purchase totals

`defaulting` · trigger `validate (inherited validation) and Update Items on a submitted order or quotation` · applies to buying transactions · confidence high

Each output field must exist. Its matching rounded total must exist and rounding must be enabled to use that total. Spell the absolute rounded amount or else absolute grand total. Use company currency for `base_in_words` and document currency for `in_words`. Returns therefore lose their sign. Read `disable_rounded_total` from the transaction whenever that field exists and otherwise from Global Defaults.

**Conditions**

- Each output field must exist. Its matching rounded total must exist and rounding must be enabled to use that total.

**Settings**

- Global Defaults supplies `disable_rounded_total` only without a document field.

**Evidence** [buying_controller.py L883–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L883-L899) `BuyingController.set_total_in_words`; [accounts_controller.py L3409–3413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3409-L3413) `AccountsController.is_rounded_total_disabled`; [accounts_controller.py L397–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L397-L400) `AccountsController.validate`; [accounts_controller.py L5380–5383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5380-L5383) `update_child_qty_rate`

---

<a id="e-ctl-trade-036"></a>

### E-CTL-TRADE-036 · Tax remainder in item valuation

`calculation` · trigger `validate (Purchase Receipt and Purchase Invoice) and the revaluation paths of E-CTL-TRADE-503 and E-CTL-TRADE-504` · applies to Purchase Receipt, Purchase Invoice · confidence high

Purchase Receipt and Purchase Invoice validation, even without invoice stock updating, precomputes all shares. Uncoded rows and rows with neither accepted nor rejected units get zero valuation without consuming net tax. Precompute charge shares and net-total taxes. For the row whose zero-based position equals maximum item index minus one, take the net-tax balance. For every other qualifying row calculate its share and reduce that balance. Give non-stock, non-asset items zero valuation even though they consumed a share. For stock and asset rows combine the share with indexed charges and round to `item_tax_amount` precision. The maximum index defaults to one.

**Conditions**

- Validation is for Purchase Receipt or Purchase Invoice. Sharing requires a code and a truthy accepted or rejected quantity. Only stock and asset codes receive the tax write.

**Edge cases**

- A skipped final position receives no rounding remainder.
- The last-position row takes whatever net-total tax is left, so it ignores its own item tax rates, including a not-applicable mark, and can absorb rounding differences.
- When the last-position row is a non-stock item, the remainder it takes is lost because that row is valued at zero.
- A non-stock row keeps whatever `item_tax_amount` it already held.

**Formula**

Item tax equals the rounded sum of the net-tax share and indexed charges, defaulting missing charges to zero.

**Evidence** [buying_controller.py L902–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L944) `BuyingController.update_valuation_rate`; [buying_controller.py L96–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L96-L98) `BuyingController.validate`; [buying_controller.py L986–987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L986-L987) `BuyingController.update_valuation_rate`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-ctl-trade-037"></a>

### E-CTL-TRADE-037 · Purchase valuation numerator and units

`calculation` · trigger `validate (Purchase Receipt and Purchase Invoice) and the revaluation paths of E-CTL-TRADE-503 and E-CTL-TRADE-504` · applies to buying transactions · confidence high

Only coded stock or asset rows with accepted or rejected quantity reach the amount calculation. Round row floats except `conversion_factor`, replacing zero factor from the item unit or one. Use `base_net_amount` unless `sales_incoming_rate` is nonzero. Then use converted accepted quantity rounded at `stock_qty` precision times that rate divided by factor, substituting rejected quantity only on internal receipts accepting zero. If the result is zero and rejection valuation is enabled with rejected quantity, use rejected quantity times `base_net_rate`. Divide costs using valued stock quantity, then converted rounded rejected quantity, then unrounded converted accepted quantity as successive fallbacks. The rounding pass writes each Currency, Float and Percent field except the factor at its own precision under [E-CTL-TRADE-407](/kb/rules/e-ctl-trade-4/#e-ctl-trade-407) before the zero-factor repair in [E-CTL-TRADE-413](/kb/rules/e-ctl-trade-4/#e-ctl-trade-413).

**Conditions**

- Only coded stock or asset rows with accepted or rejected quantity reach the amount calculation.

**Steps**

1. Round row floats except `conversion_factor`, replacing zero factor from the item unit or one.
2. Use `base_net_amount` unless `sales_incoming_rate` is nonzero. Then use converted accepted quantity rounded at `stock_qty` precision times that rate divided by factor, substituting rejected quantity only on internal receipts accepting zero.
3. If the result is zero and rejection valuation is enabled with rejected quantity, use rejected quantity times `base_net_rate`. Divide costs using valued stock quantity, then converted rounded rejected quantity, then unrounded converted accepted quantity as successive fallbacks.

**Settings**

- Buying Settings.`set_valuation_rate_for_rejected_materials` enables the zero-amount fallback.

**Formula**

Transit value equals round(quantity × `conversion_factor`, `stock_qty` precision) × `sales_incoming_rate` / `conversion_factor`.

**Evidence** [buying_controller.py L927–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L927-L928) `BuyingController.update_valuation_rate`; [buying_controller.py L935–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L935-L938) `BuyingController.update_valuation_rate`; [buying_controller.py L946–969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L946-L969) `BuyingController.update_valuation_rate`; [buying_controller.py L1408–1412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1408-L1412) `BuyingController.get_internal_transfer_qty`; [buying_controller.py L2276–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2276-L2278) `get_transit_amount`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [document.py L2056–2080](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2056-L2080) `Document.round_floats_in`; [buying_controller.py L1414–1415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1414-L1415) `BuyingController.is_internal_receipt`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [accounts_controller.py L1839–1843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1843) `AccountsController.is_stock_receipt`

---

<a id="e-ctl-trade-038"></a>

### E-CTL-TRADE-038 · Cost per valued stock unit

`calculation` · trigger `validate (Purchase Receipt and Purchase Invoice) and the revaluation paths of E-CTL-TRADE-503 and E-CTL-TRADE-504` · applies to buying transactions · confidence high

Coded stock and asset rows with accepted or rejected quantity are valued. Other rows receive zero. For `is_old_subcontracting_flow` fetch supplied material cost by row with `reset_outgoing_rate` defaulting true. Otherwise use `amount_difference_with_purchase_invoice`. Add the selected adjustment, item tax and landed cost to the valuation amount before division. Invoke the regional valuation extension after all rows. Its base implementation does nothing. Store the supplied cost in `rm_supp_cost` before dividing.

**Conditions**

- Coded stock and asset rows with accepted or rejected quantity are valued. Other rows receive zero.

**Edge cases**

- There is no zero-divisor guard or explicit rounding of the quotient: a coded stock row whose valued, rejected and unrounded quantities are all zero would divide by zero.
- The regional extension is replaced for Indian companies ([E-CTL-TRADE-501](/kb/rules/e-ctl-trade-5/#e-ctl-trade-501)).

**Formula**

`valuation_rate` equals (`net_rate` + `item_tax_amount` + `landed_cost_voucher_amount` + selected adjustment) / `qty_in_stock_uom`.

**Evidence** [buying_controller.py L902–910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L910) `BuyingController.update_valuation_rate`; [buying_controller.py L926–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L926-L928) `BuyingController.update_valuation_rate`; [buying_controller.py L935–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L935-L938) `BuyingController.update_valuation_rate`; [buying_controller.py L965–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L965-L989) `BuyingController.update_valuation_rate`; [buying_controller.py L2199–2200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2199-L2200) `update_regional_item_valuation_rate`

---

<a id="e-ctl-trade-039"></a>

### E-CTL-TRADE-039 · Previous-row allocation flags

`defaulting` · trigger `validate (Purchase Receipt and Purchase Invoice only, not orders)` · applies to buying transactions · confidence high

Only On Previous Row Amount and On Previous Row Total charges qualify. For a linked return, index original purchase taxes of the same parent type by charge type and account. Take their `allocate_by_item_wise_tax` flag where matched, otherwise default to one. Assign zero to other charge types and convert all flags to integers.

**Conditions**

- Only On Previous Row Amount and On Previous Row Total charges qualify.

**Edge cases**

- Repeated keys take the last fetched flag.
- The flag is rewritten on every validation, so a non-return draft saved before the flag existed switches to item-wise allocation; revaluation paths that skip validation use the stored flag.

**Evidence** [buying_controller.py L991–1000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L991-L1000) `BuyingController.set_allocate_by_item_wise_tax`; [buying_controller.py L1002–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1002-L1015) `BuyingController.get_original_previous_row_split`; [buying_controller.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L49-L49) `<module>`; [buying_controller.py L96–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L96-L98) `BuyingController.validate`

---

<a id="e-ctl-trade-040"></a>

### E-CTL-TRADE-040 · Rejected unit value

`calculation` · trigger `called-by:BuyingController.update_stock_ledger (rows with nonzero rejected quantity)` · applies to buying transactions · confidence high

A linked receipt or invoice detail with `from_warehouse` qualifies automatically. Otherwise rejection valuation must be enabled and an invoice must also bill rejection. Return zero when ineligible. For internal transfers or zero accepted quantity use the row valuation. Otherwise divide base net unit rate by the unit factor, substituting one for an absent or zero factor.

**Conditions**

- A linked receipt or invoice detail with `from_warehouse` qualifies automatically. Otherwise rejection valuation must be enabled and an invoice must also bill rejection.

**Settings**

- Buying Settings.`set_valuation_rate_for_rejected_materials` enables ordinary rejection value.
- Buying Settings.`bill_for_rejected_quantity_in_purchase_invoice` is also required on ordinary invoices.

**Formula**

External mixed-row rejection rate equals `base_net_rate` / (`conversion_factor` or one).

**Evidence** [buying_controller.py L1017–1024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1017-L1024) `BuyingController.get_rejected_valuation_rate`; [buying_settings.py L77–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L94) `is_rejected_material_valued`; [buying_settings.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L96-L100) `is_material_from_in_transit_warehouse`; [buying_controller.py L1794–1795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1794-L1795) `BuyingController.update_stock_ledger`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-041"></a>

### E-CTL-TRADE-041 · Billed stock denominator

`calculation` · trigger `called-by:BuyingController.update_valuation_rate and ReturnChargesService.get_returned_base_share` · applies to buying transactions · confidence high

Include rejection only for nonzero rejected quantity on stock-updating purchase invoices outside same-company internal supply when both billing and rejection valuation are enabled. Convert accepted and eligible rejected quantities separately at `stock_qty` precision and add. Otherwise use converted accepted quantity alone.

**Conditions**

- Include rejection only for nonzero rejected quantity on stock-updating purchase invoices outside same-company internal supply when both billing and rejection valuation are enabled.

**Settings**

- Buying Settings.`bill_for_rejected_quantity_in_purchase_invoice` and `set_valuation_rate_for_rejected_materials` jointly govern inclusion.

**Formula**

Valued units equal round(qty × `conversion_factor`) plus eligible round(`rejected_qty` × `conversion_factor`).

**Evidence** [buying_controller.py L1026–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1026-L1032) `BuyingController.get_valued_stock_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_settings.py L103–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L103-L116) `bills_rejected_quantity`; [buying_settings.py L77–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L94) `is_rejected_material_valued`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-042"></a>

### E-CTL-TRADE-042 · Classify capital costs

`calculation` · trigger `called-by:BuyingController.update_valuation_rate` · applies to buying transactions · confidence high

Only Valuation and Valuation and Total tax categories participate. Negate `base_tax_amount_after_discount_amount` for Deduct and keep its sign otherwise. Accumulate On Net Total amounts and remember account and sign. Keep Actual charges flagged `allocate_full_amount_to_stock_items` individually for stock and assets. Put remaining charges without item-wise allocation individually in the all-item pool.

**Conditions**

- Only Valuation and Valuation and Total tax categories participate.

**Steps**

1. Negate `base_tax_amount_after_discount_amount` for Deduct and keep its sign otherwise.
2. Accumulate On Net Total amounts and remember account and sign. Keep Actual charges flagged `allocate_full_amount_to_stock_items` individually for stock and assets. Put remaining charges without item-wise allocation individually in the all-item pool.

**Edge cases**

- The full-amount flag is honoured only on Actual charges. Previous-row charges without the item-wise flag go into the all-item pool.

**Formula**

Signed base charge equals `base_tax_amount_after_discount_amount` times minus one for deduction or one otherwise.

**Evidence** [buying_controller.py L1034–1059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1034-L1059) `BuyingController.get_tax_details`

---

<a id="e-ctl-trade-043"></a>

### E-CTL-TRADE-043 · Net-total tax by account

`calculation` · trigger `called-by:BuyingController.update_valuation_rate` · applies to buying transactions · confidence high

The item has a serialized `item_tax_rate` map. Missing maps contribute zero. For every tax account use its mapped percentage, defaulting to zero and skipping N/A. Apply the signed percentage to `base_net_amount`, or to quantity times `sales_incoming_rate` when that rate is set. Sum without rounding here.

**Conditions**

- The item has a serialized `item_tax_rate` map. Missing maps contribute zero.

**Edge cases**

- The server fills each row's `item_tax_rate` during totals calculation with every document tax row's rate by account head, leaving out rows added by item tax templates, then overrides it with the item tax template of the same company. Two tax rows on one account therefore share one rate, the later one.
- Unlike the capitalized amounts, this share is computed from rates and net amounts, not from the calculated tax amount. For transfer rows the basis is the unrounded `qty` times the incoming rate.

**Formula**

Tax equals the sum of basis × rate / 100 × multiplier.

**Evidence** [buying_controller.py L1061–1076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1061-L1076) `BuyingController.get_item_tax_amount`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`; [taxes_and_totals.py L188–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L188-L194) `calculate_taxes_and_totals.update_item_tax_map`; [get_item_details.py L1114–1129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1114-L1129) `_get_item_tax_map`

---

<a id="e-ctl-trade-044"></a>

### E-CTL-TRADE-044 · Accumulate charge shares

`calculation` · trigger `called-by:BuyingController.update_valuation_rate` · applies to buying transactions · confidence high

Only coded items enter proportional pools. Item-wise taxes must have a valuation category. Spread each general charge separately over all coded rows, then each restricted charge over coded stock and asset rows. Add indexed tax amounts for On Item Quantity or for previous row amount or total charges with `allocate_by_item_wise_tax` and nonzero discounted base tax.

**Conditions**

- Only coded items enter proportional pools. Item-wise taxes must have a valuation category.

**Steps**

1. Spread each general charge separately over all coded rows, then each restricted charge over coded stock and asset rows.
2. Add indexed tax amounts for On Item Quantity or for previous row amount or total charges with `allocate_by_item_wise_tax` and nonzero discounted base tax.

**Formula**

Each index receives the sum of its individual proportional and item-wise amounts.

**Evidence** [buying_controller.py L1078–1102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1078-L1102) `BuyingController.distribute_actual_tax_amount`; [buying_controller.py L2244–2254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2244-L2254) `is_valued_by_item_wise_tax`; [buying_controller.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L49-L49) `<module>`

---

<a id="e-ctl-trade-045"></a>

### E-CTL-TRADE-045 · Resolve signed item tax

`calculation` · trigger `called-by:BuyingController.update_valuation_rate` · applies to buying transactions · confidence high

Use live details if `_item_wise_tax_details` is populated, otherwise saved details. For live rows match tax index and map item index to numeric amount. For saved rows match `tax_row` to tax name, translate `item_row` through item names and store amounts by index. Missing saved details give an empty map.

**Conditions**

- Use live details if `_item_wise_tax_details` is populated, otherwise saved details.

**Formula**

The last matching amount at each index wins.

**Evidence** [buying_controller.py L1104–1119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1104-L1119) `BuyingController.get_item_wise_tax_amounts`

---

<a id="e-ctl-trade-046"></a>

### E-CTL-TRADE-046 · Allocate a single charge

`calculation` · trigger `called-by:BuyingController._spread_charge_over_items` · applies to buying transactions · confidence high

The charge and item set must be nonempty and either net amount or fallback quantity must have a nonzero sum. Use signed `base_net_amount` by index. Switch to chargeable quantities only if the total vanishes. Skip zero bases. Round each share at that row's `item_tax_amount` precision, subtract it from the remainder and give the final nonzero participant the rounded balance. Add every rounded share including the final residual to the existing row index total or zero for a new key. Valuation shares one map across charges. Capitalization and return apportionment each begin a fresh map per charge.

**Conditions**

- The charge and item set must be nonempty and either net amount or fallback quantity must have a nonzero sum.

**Steps**

1. Use signed `base_net_amount` by row index. Switch to chargeable quantities only if the total is zero.
2. Skip zero weights. Round each share at that row's `item_tax_amount` precision, subtract it from the remainder and give the final nonzero participant the rounded remainder.
3. Add every share, including the last, to the amount already held for that row index, starting at zero, without rounding the accumulated total.

**Edge cases**

- A restricted charge on a document with no coded stock or asset row is not allocated anywhere.
- Zero charges, empty participants and a zero fallback total leave the shared result untouched.
- A negative charge from a deduction is allocated with the same proportions.

**Formula**

Multiply the quotient of signed row basis and total basis by the charge before rounding. Round the remainder after subtracting the preceding rounded shares for the last nonzero row.

**Evidence** [buying_controller.py L1121–1147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1121-L1147) `BuyingController._spread_charge_over_items`; [buying_controller.py L1090–1102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1090-L1102) `BuyingController.distribute_actual_tax_amount`; [buying_controller.py L1198–1204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1198-L1204) `BuyingController.get_capitalized_valuation_tax`; [return_charges.py L55–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/services/return_charges.py#L55-L64) `ReturnChargesService.get_returned_base_share`; [buying_controller.py L1093–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1093-L1101) `BuyingController.distribute_actual_tax_amount`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-ctl-trade-047"></a>

### E-CTL-TRADE-047 · Fallback weight for rejection

`calculation` · trigger `called-by:BuyingController._spread_charge_over_items (only when the net amounts total zero)` · applies to Purchase Receipt · confidence high

Only Purchase Receipts outside same-company internal transfers with rejection valuation enabled substitute for zero accepted quantity. Other rows keep accepted quantities. For returns, find linked original rows that accepted quantity or had zero `item_tax_amount`. Leave these at zero. Otherwise use `rejected_qty` for a row accepting nothing.

**Conditions**

- The document is a Purchase Receipt outside same-company internal transfers with rejection valuation enabled and zero acceptance. Exclude uncharged original details on returns.

**Settings**

- Buying Settings.`set_valuation_rate_for_rejected_materials` enables substitution.

**Edge cases**

- A return row without an original receipt detail is treated as eligible and weighted by its own rejected quantity.

**Formula**

Eligible zero-acceptance weight equals `rejected_qty`, otherwise qty.

**Evidence** [buying_controller.py L1149–1165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1149-L1165) `BuyingController.get_chargeable_qty`; [buying_controller.py L1167–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1167-L1174) `BuyingController.get_uncharged_receipt_rows`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [buying_controller.py L1128–1130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1128-L1130) `BuyingController._spread_charge_over_items`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-048"></a>

### E-CTL-TRADE-048 · Capitalized share by tax

`calculation` · trigger `called-by:PurchaseReceipt and PurchaseInvoice tax GL posting` · applies to buying transactions · confidence high

Only valuation categories with nonzero signed discounted base amounts enter the result. Index coded stock and asset rows. For item-wise taxes sum only their indexed charges. For Actual without `allocate_full_amount_to_stock_items` spread over all coded rows and sum only stock and asset shares. Otherwise retain the entire signed amount by tax name.

**Conditions**

- Only valuation categories with nonzero signed discounted base amounts enter the result.

**Edge cases**

- For net-total charges and previous-row charges without the item-wise flag the whole signed amount is returned as capitalized, although item valuation gives non-stock rows their share and discards it ([E-CTL-TRADE-036](/kb/rules/e-ctl-trade-1/#e-ctl-trade-036), [E-CTL-TRADE-044](/kb/rules/e-ctl-trade-1/#e-ctl-trade-044)). The two can differ on mixed documents.
- No rounding is applied to the returned amounts.

**Formula**

Base amount starts at `base_tax_amount_after_discount_amount` negated for Deduct. Restricted sums replace it.

**Evidence** [buying_controller.py L1176–1208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1176-L1208) `BuyingController.get_capitalized_valuation_tax`; [purchase_receipt.py L907–907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L907-L907) `PurchaseReceipt.make_tax_gl_entries`; [purchase_invoice.py L1812–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1812-L1812) `PurchaseInvoice.make_tax_gl_entries`

---

<a id="e-ctl-trade-049"></a>

### E-CTL-TRADE-049 · Internal transfer rate on purchase documents

`defaulting` · trigger `validate (called by the inherited validation, before totals are calculated and before this controller derives received and stock quantities)` · applies to Purchase Receipt, Purchase Invoice · confidence high

This step acts on Purchase Receipts and on Purchase Invoices with `update_stock`, and only for an internal transfer, meaning an internal supplier that represents the buying company. For a return it refreshes each row's `sales_incoming_rate` ([E-CTL-TRADE-050](/kb/rules/e-ctl-trade-1/#e-ctl-trade-050)) and stops without touching prices. Otherwise it refreshes the rates and, unless arms-length pricing is allowed, sets `discount_percentage`, `discount_amount` and `margin_rate_or_amount` to zero on every row. Where `rate` differs from `sales_incoming_rate` it overwrites `rate` with it and alerts for that row. Other purchases are left unchanged, including any old `sales_incoming_rate`.

**Conditions**

- The document is a Purchase Receipt or a Purchase Invoice with `update_stock`.
- The supplier is internal and `represents_company` equals the company.

**Settings**

- Stock Settings.`allow_internal_transfer_at_arms_length_price` preserves entered prices.

**Edge cases**

- The rate comparison is exact, with no rounding tolerance.

**Evidence** [buying_controller.py L1210–1253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1210-L1253) `BuyingController.set_incoming_rate`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [accounts_controller.py L341–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L341-L345) `AccountsController.validate`

---

<a id="e-ctl-trade-050"></a>

### E-CTL-TRADE-050 · Linked sales rate priority

`calculation` · trigger `called-by:BuyingController.set_incoming_rate and the valuation recalculation of a repost (E-CTL-TRADE-503)` · applies to Purchase Receipt, Purchase Invoice · confidence high

For every row, a return whose row links to an original purchase row copies that original row's `sales_incoming_rate` unchanged. Otherwise a row whose `delivery_note_packed_item` has a fetched component rate uses it. Otherwise a row with a direct reference (the delivery note row for receipts, the sales invoice row for invoices) reads the delivering row's `incoming_rate` when `is_internal_supplier` is set, or its `rate` if not. Component and direct rates are multiplied by the row's `conversion_factor`, or one. Rows with no link are priced from the source warehouse ([E-CTL-TRADE-051](/kb/rules/e-ctl-trade-1/#e-ctl-trade-051)).

**Conditions**

- Each row is matched in this order: original purchase detail on a return, mapped packed component, direct delivery or sales invoice detail.

**Edge cases**

- Both callers require the internal supplier flag, so reading the delivering row's selling `rate` is not reached from them.

**Formula**

Converted price equals source rate × (`conversion_factor` or one).

**Evidence** [buying_controller.py L1255–1276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1255-L1276) `BuyingController.set_sales_incoming_rate_for_internal_transfer`; [buying_controller.py L1300–1305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1300-L1305) `BuyingController.set_sales_incoming_rate_for_internal_transfer`; [buying_controller.py L1214–1231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1214-L1231) `BuyingController.set_incoming_rate`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [buying_controller.py L1220–1231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1220-L1231) `BuyingController.set_incoming_rate`

---

<a id="e-ctl-trade-051"></a>

### E-CTL-TRADE-051 · Unlinked transit rate

`calculation` · trigger `called-by:BuyingController.set_sales_incoming_rate_for_internal_transfer` · applies to Purchase Receipt, Purchase Invoice · confidence high

A transfer row with no original return detail, no mapped packed component and no delivery or sales invoice reference is priced from stock. The system asks for the incoming value of the item at `from_warehouse` for minus the row's `stock_qty`, on the posting date (or transaction date) and posting time (or the current time), passing the row's bundle, company, voucher, row and `allow_zero_valuation`. A missing rate is not refused. The result times `conversion_factor`, or one, becomes `sales_incoming_rate`. A negative return quantity therefore asks for positive units.

**Conditions**

- The supplier is internal and represents this company on a receipt or stock-updating invoice.
- There is no applicable original return row, mapped packed component or direct sales reference.

**Edge cases**

- On the validation path the `stock_qty` used is the value on the document before this validation recomputes it ([E-CTL-TRADE-056](/kb/rules/e-ctl-trade-1/#e-ctl-trade-056)).

**Formula**

`sales_incoming_rate` equals `outgoing_rate` × (`conversion_factor` or one).

**Evidence** [buying_controller.py L1265–1299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1265-L1299) `BuyingController.set_sales_incoming_rate_for_internal_transfer`; [buying_controller.py L1214–1231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1214-L1231) `BuyingController.set_incoming_rate`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [buying_controller.py L1260–1264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1260-L1264) `BuyingController.set_sales_incoming_rate_for_internal_transfer`; [accounts_controller.py L343–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L343-L343) `AccountsController.validate`; [buying_controller.py L60–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L60-L68) `BuyingController.validate`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-ctl-trade-052"></a>

### E-CTL-TRADE-052 · Legacy supplier warehouse

`validation` · trigger `called-by:BuyingController.validate_for_subcontracting` · applies to buying transactions · confidence high

Both `is_subcontracted` and `is_old_subcontracting_flow` are true on a purchase receipt or invoice. Require `supplier_warehouse`. Other document types bypass this requirement. In buying validation this check runs on receipts and stock-updating invoices.

**Conditions**

- The purchase is a receipt or a stock-updating invoice.
- Both `is_subcontracted` and `is_old_subcontracting_flow` are true on a purchase receipt or invoice.

**Refused when**

- Stop when the warehouse is absent and identify the required supplier location field.

**Evidence** [buying_controller.py L1307–1315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1307-L1315) `BuyingController.validate_for_subcontracting`; [buying_controller.py L83–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L91) `BuyingController.validate`

---

<a id="e-ctl-trade-053"></a>

### E-CTL-TRADE-053 · Bills of material on legacy subcontract rows

`validation` · trigger `called-by:BuyingController.validate_for_subcontracting` · applies to buying transactions · confidence high

For a subcontracted document using the old flow, the step intends to require a bill of material on each row whose item is subcontracted, but the test compares the row object itself with a list of Item names. It can therefore never match, so this step refuses no missing `bom`. In every other case (not subcontracted, or not the old flow) the step clears any `bom` on every row. A Purchase Order enforces bills of material separately in its own validation, for all rows of an old-flow order.

**Conditions**

- A Purchase Order, Purchase Receipt or stock-updating Purchase Invoice runs the step.

**Refused when**

- The written refusal asks for a bill of material on a subcontracted item row, but its condition compares a row with item names and never holds.

**Porting notes**

- Decide deliberately whether to reproduce the ineffective check or the evident intent.

**Evidence** [buying_controller.py L1307–1308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1307-L1308) `BuyingController.validate_for_subcontracting`; [buying_controller.py L1316–1322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1316-L1322) `BuyingController.validate_for_subcontracting`; [buying_controller.py L1332–1335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1332-L1335) `BuyingController.validate_for_subcontracting`; [buying_controller.py L83–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L91) `BuyingController.validate`; [purchase_order.py L218–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L218-L234) `PurchaseOrder.validate`; [subcontracting_controller.py L1949–1959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1949-L1959) `SubcontractingController.sub_contracted_items`; [purchase_order.py L239–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L239-L241) `PurchaseOrder.validate`; [purchase_order.py L408–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L408-L415) `PurchaseOrder.validate_bom_for_subcontracting_items`

---

<a id="e-ctl-trade-054"></a>

### E-CTL-TRADE-054 · Reserve raw materials

`validation` · trigger `validate (Purchase Order only)` · applies to Purchase Order · confidence high

A subcontracted purchase order uses the old flow. Every supplied material row needs `reserve_warehouse`. Other document types exit before this check. Purchase Order validation calls this after previous-document checks.

**Conditions**

- A subcontracted purchase order uses the old flow.

**Refused when**

- Refuse a missing reservation warehouse and name the raw material.

**Edge cases**

- The Purchase Order runs this check before it rebuilds the raw material rows in the same validation, so rows are checked as they stood on entry and newly created rows are first checked on the next validation.

**Evidence** [buying_controller.py L1307–1308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1307-L1308) `BuyingController.validate_for_subcontracting`; [buying_controller.py L1323–1331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1323-L1331) `BuyingController.validate_for_subcontracting`; [purchase_order.py L218–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L218-L234) `PurchaseOrder.validate`; [purchase_order.py L232–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L232-L241) `PurchaseOrder.validate`

---

<a id="e-ctl-trade-055"></a>

### E-CTL-TRADE-055 · Conversion requirement

`validation` · trigger `validate (buying documents and Request for Quotation) and Update Items on a submitted order` · applies to buying transactions · confidence high

The child supports `stock_qty` and has an item code. Require a truthy conversion factor. Rows without an item code bypass the requirement.

**Conditions**

- The child supports `stock_qty` and has an item code.

**Refused when**

- When the factor is missing or zero, stop and identify the row and required factor.

**Evidence** [buying_controller.py L1337–1354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1337-L1354) `BuyingController.set_qty_as_per_stock_uom`; [request_for_quotation.py L92–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L92-L92) `RequestforQuotation.validate`; [accounts_controller.py L5380–5381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5380-L5381) `update_child_qty_rate`

---

<a id="e-ctl-trade-056"></a>

### E-CTL-TRADE-056 · Purchase unit conversion

`calculation` · trigger `validate (buying documents and Request for Quotation) and Update Items on a submitted order` · applies to buying transactions · confidence high

The row supports `stock_qty`. Received units are computed for purchase receipts supporting `received_stock_qty`. Multiply accepted quantity by the numeric factor. Multiply received quantity by the factor first rounded to its own precision. If editing stock quantities is enabled or the stock unit requires integers, round stock quantity and any populated supported received stock quantity at their own precisions. Otherwise retain products.

**Conditions**

- The row supports `stock_qty`. Received units are computed for purchase receipts supporting `received_stock_qty`.

**Settings**

- Stock Settings.`allow_to_edit_stock_uom_qty_for_purchase` enables result rounding.

**Edge cases**

- A row without item code and without factor gets a `stock_qty` of zero.
- Rows of a unit that must be whole are identified from the UOM records marked as whole-number.

**Formula**

`stock_qty` equals qty × `conversion_factor`. `received_stock_qty` equals `received_qty` × rounded `conversion_factor` before optional result rounding.

**Evidence** [buying_controller.py L1337–1344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1337-L1344) `BuyingController.set_qty_as_per_stock_uom`; [buying_controller.py L1354–1365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1354-L1365) `BuyingController.set_qty_as_per_stock_uom`; [request_for_quotation.py L92–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L92-L92) `RequestforQuotation.validate`; [accounts_controller.py L5380–5381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5380-L5381) `update_child_qty_rate`; [transaction_base.py L770–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L770-L778) `get_whole_number_uoms`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-057"></a>

### E-CTL-TRADE-057 · Unused rejection location

`defaulting` · trigger `validate` · applies to buying transactions · confidence high

A return row has zero `rejected_qty` and a `rejected_warehouse`. Clear that warehouse link. Other return rows and ordinary purchases keep their locations. In buying validation this check runs on receipts and stock-updating invoices.

**Conditions**

- The purchase is a receipt or a stock-updating invoice.
- A return row has zero `rejected_qty` and a `rejected_warehouse`.

**Evidence** [buying_controller.py L1367–1370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1367-L1370) `BuyingController.validate_purchase_return`; [buying_controller.py L83–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L91) `BuyingController.validate`

---

<a id="e-ctl-trade-058"></a>

### E-CTL-TRADE-058 · Derive received total

`defaulting` · trigger `validate` · applies to buying transactions · confidence high

The document is a purchase receipt or updates stock. The received quantity is zero and either accepted or rejected quantity is nonzero. Set `received_qty` to the rounded sum. Never replace an existing nonzero total.

**Conditions**

- The document is a purchase receipt or updates stock. The received quantity is zero and either accepted or rejected quantity is nonzero.

**Edge cases**

- In the browser, changing accepted or rejected quantity on a receipt or stock-updating invoice always recomputes `received_qty` as their rounded sum, and `received_stock_qty` as the rounded factor times that sum, replacing any entered total. A non-return with a negative quantity only shows a message and skips the recomputation.

**Formula**

`received_qty` equals round(qty + `rejected_qty`, `received_qty` precision).

**Evidence** [buying_controller.py L1372–1378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1372-L1378) `BuyingController.set_received_qty`; [buying.js L231–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L231-L262) `<module>`

---

<a id="e-ctl-trade-059"></a>

### E-CTL-TRADE-059 · Negative purchase quantities

`validation` · trigger `validate` · applies to buying transactions · confidence high

The purchase is not a return. Check received, accepted and rejected quantities in that order. Zero is allowed by this test. In buying validation this check runs on receipts and stock-updating invoices.

**Conditions**

- The purchase is a receipt or a stock-updating invoice.
- The purchase is not a return.

**Refused when**

- Stop at a negative quantity and identify the row, item and offending quantity field.

**Evidence** [buying_controller.py L1381–1383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1381-L1383) `BuyingController.validate_accepted_rejected_qty`; [buying_controller.py L1393–1406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1393-L1406) `BuyingController.validate_negative_quantity`; [buying_controller.py L83–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L91) `BuyingController.validate`

---

<a id="e-ctl-trade-060"></a>

### E-CTL-TRADE-060 · Receipt conservation

`validation` · trigger `validate` · applies to buying transactions · confidence high

The row reaches the quantity comparison. Compare the accepted plus rejected sum and the received quantity after rounding both to `received_qty` precision. A rounding-only difference passes. In buying validation this check runs on receipts and stock-updating invoices. Returns still undergo the comparison.

**Conditions**

- The purchase is a receipt or a stock-updating invoice.
- The row reaches the quantity comparison.

**Refused when**

- Raise QtyMismatchError for a difference and identify the item whose accepted and rejected units do not reconcile.

**Formula**

round(qty + `rejected_qty`) must equal round(`received_qty`).

**Evidence** [buying_controller.py L1385–1391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1385-L1391) `BuyingController.validate_accepted_rejected_qty`; [buying_controller.py L83–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L91) `BuyingController.validate`

---

<a id="e-ctl-trade-061"></a>

### E-CTL-TRADE-061 · Accepted return cap

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to buying transactions · confidence high

Ordinary purchases and bundled returns use converted quantity rounded at `stock_qty` precision. Only unbundled returns consult prior movements. On cancellation reuse the active negative warehouse movement for the row. Otherwise use ordinary conversion if no remainder record exists. Add signed unrounded conversion to the remaining raw quantity. When this rounds to zero or less, take all remaining posted units with negative sign. Otherwise limit the negative conversion to available units. Update posted remainder at stock precision. If the cancellation finds no active movement of the expected sign, the accepted quantity is zero.

**Conditions**

- Ordinary purchases and bundled returns use converted quantity rounded at `stock_qty` precision. Only unbundled returns consult prior movements.

**Steps**

1. On cancellation reuse the active negative warehouse movement for the row, giving zero when none exists. Otherwise use ordinary conversion if no remainder record exists.
2. Add signed unrounded conversion to the remaining raw quantity. When this rounds to zero or less, take all remaining posted units with negative sign. Otherwise limit the negative conversion to available units. Update posted remainder at stock precision.

**Formula**

Partial take equals max(rounded signed conversion, negative posted remainder).

**Evidence** [buying_controller.py L1425–1432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1425-L1432) `BuyingController.get_accepted_stock_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [stock_controller.py L1449–1462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1449-L1462) `StockController.get_return_stock_qty`; [stock_controller.py L1464–1477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1464-L1477) `StockController.take_from_row_left_to_return`; [stock_controller.py L1544–1557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1544-L1557) `StockController.get_posted_return_qty`; [stock_controller.py L1563–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1563-L1565) `StockController.get_stock_qty_sign`

---

<a id="e-ctl-trade-062"></a>

### E-CTL-TRADE-062 · Remaining return movement

`calculation` · trigger `called-by:get_posted_stock_qty_by_row` · applies to buying transactions · confidence high

An original row reference and an active original posting are required. Fetch submitted original and linked details excluding other rows of this return from the linked selection. Use the selected warehouse for stock receipts and all original, linked and earlier matching delivery warehouses otherwise. Sum uncancelled `actual_qty` by voucher detail for these warehouses. Round the signed sum at stock precision with a floor of zero. Count raw converted accepted and applicable rejected units only from stock-moving documents. Replay earlier matching current rows in scope, consuming their share if posting or adjusting raw units alone otherwise.

**Conditions**

- An original row reference and an active original posting are required.

**Steps**

1. Fetch submitted original and linked details excluding other rows of this return from the linked selection. Use the selected warehouse for stock receipts and all original, linked and earlier matching delivery warehouses otherwise.
2. Sum uncancelled `actual_qty` by voucher detail for these warehouses. Round the signed sum at stock precision with a floor of zero. Count raw converted accepted and applicable rejected units only from stock-moving documents.
3. Replay earlier matching current rows in scope, consuming their share if posting or adjusting raw units alone otherwise.

**Formula**

Posted balance before replay equals max(0, rounded movement sum × sign), with positive sign for stock receipts and negative otherwise.

**Evidence** [buying_controller.py L2262–2273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2262-L2273) `get_posted_stock_qty_by_row`; [stock_controller.py L1479–1542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1479-L1542) `StockController.get_row_left_to_return`; [stock_controller.py L1563–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1563-L1565) `StockController.get_stock_qty_sign`

---

<a id="e-ctl-trade-063"></a>

### E-CTL-TRADE-063 · Transit quantity cap

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to buying transactions · confidence high

Only internal stock receipts without either package and with `purchase_receipt_item` on returns or `delivery_note_item` otherwise are capped. Start with received stock units. On cancellation negate the matching active posted quantity, falling back to computed quantity. On repost negate the first matching cancelled movement if present. In both cases look outward for purchases and inward for returns. Otherwise apply only a positive remaining limit. Zero, absent or negative limits leave quantity unchanged. Both lookups use the source warehouse and row detail, ordering by earliest creation and taking one entry of the requested direction and cancellation state.

**Conditions**

- Only internal stock receipts without either package and with `purchase_receipt_item` on returns or `delivery_note_item` otherwise are capped.

**Steps**

1. Start with received stock units. On cancellation negate the matching active posted quantity, falling back to computed quantity. On repost negate the first matching cancelled movement if present. In both cases look outward for purchases and inward for returns.
2. Otherwise apply only a positive remaining limit. Zero, absent or negative limits leave quantity unchanged.

**Formula**

For receipts use min(quantity, remaining transit). For returns use max(quantity, negative remaining return capacity).

**Evidence** [buying_controller.py L1434–1456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1434-L1456) `BuyingController.get_source_warehouse_qty`; [buying_controller.py L1458–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1458-L1467) `BuyingController.is_capped_in_transit`; [buying_controller.py L1556–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1556-L1569) `BuyingController.get_posted_qty`

---

<a id="e-ctl-trade-064"></a>

### E-CTL-TRADE-064 · Returnable transit quantity

`calculation` · trigger `called-by:BuyingController.get_qty_left_to_return` · applies to buying transactions · confidence high

The row references a purchase receipt detail. In the source warehouse count only active negative movements of the original and active positive movements of its other return rows excluding this document. Ignore opposite directions, including rejection kept there.

**Conditions**

- The row references a purchase receipt detail.

**Formula**

Remaining units equal minus the signed movement sum rounded at `stock_qty` precision.

**Evidence** [buying_controller.py L1469–1496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1469-L1496) `BuyingController.get_qty_left_to_return`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-065"></a>

### E-CTL-TRADE-065 · Partial receipt rounding allowance

`calculation` · trigger `called-by:BuyingController.get_qty_left_in_transit` · applies to buying transactions · confidence high

Take the earliest-created active positive stock entry for the delivery detail in the source warehouse. Without one there is no cap. Gather receipt detail names with that delivery link outside this parent regardless of status. Select submitted receipt details whose own name or original receipt detail belongs to that set. Sum their unrounded accepted plus rejected conversions and add this row’s unrounded conversion of the combined quantities. If that total rounded at stock quantity precision exceeds the selected movement, return no cap. Otherwise add the signed active movements for those selected receipt details in the source warehouse to the delivery quantity and round once at stock precision. Empty history contributes zero.

**Conditions**

- An ordinary capped row has a positive active delivery movement. Apply only a strictly positive remainder.

**Formula**

Transit remainder equals round(`delivered_qty` + `taken_qty`) when rounded cumulative receipt does not exceed delivery.

**Evidence** [buying_controller.py L1498–1511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1498-L1511) `BuyingController.get_qty_left_in_transit`; [buying_controller.py L1513–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1513-L1554) `BuyingController.get_other_receipts_of_delivered_row`; [buying_controller.py L1556–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1556-L1569) `BuyingController.get_posted_qty`; [buying_controller.py L1455–1456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1455-L1456) `BuyingController.get_source_warehouse_qty`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-ctl-trade-066"></a>

### E-CTL-TRADE-066 · Original directional movement

`calculation` · trigger `called-by:BuyingController.get_posted_qty` · applies to buying transactions · confidence high

Match voucher detail, warehouse and cancellation flag, defaulting to active entries. Choose the earliest creation strictly below zero for outward or strictly above zero for inward. This preserves the original among later cancelled reversals.

**Conditions**

- Match voucher detail, warehouse and cancellation flag, defaulting to active entries.

**Formula**

Use `actual_qty` from the first matching entry.

**Evidence** [buying_controller.py L1556–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1556-L1569) `BuyingController.get_posted_qty`

---

<a id="e-ctl-trade-067"></a>

### E-CTL-TRADE-067 · Stock leaving source

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to buying transactions · confidence high

Only internal receipts with nonzero converted rejected units may include rejection. An accepted bundle without a rejected bundle also prevents inclusion. Return the supplied accepted stock quantity when excluded. Otherwise convert the combined quantity and round once at `stock_qty` precision.

**Conditions**

- Only internal receipts with nonzero converted rejected units may include rejection. An accepted bundle without a rejected bundle also prevents inclusion.

**Formula**

Combined units equal round((qty + `rejected_qty`) × `conversion_factor`).

**Evidence** [buying_controller.py L1571–1579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1571-L1579) `BuyingController.get_received_stock_qty`; [buying_controller.py L1421–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1421-L1423) `BuyingController.has_rejected_stock`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

---

<a id="e-ctl-trade-068"></a>

### E-CTL-TRADE-068 · Accepted warehouse tracking

`defaulting` · trigger `called-by:BuyingController.update_stock_ledger` · applies to buying transactions · confidence high

A non-return internal transfer outside cancellation requires a target package unless it has rejected stock. All other cases keep the row bundle. For landed-cost processing reuse a submitted active bundle matching detail and item warehouse if found. Otherwise return an empty link without a row bundle, or copy that bundle to the requested warehouse defaulting to the item warehouse with the supplied direction.

**Conditions**

- A non-return internal transfer outside cancellation requires a target package unless it has rejected stock. All other cases keep the row bundle.

**Evidence** [buying_controller.py L1581–1594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1581-L1594) `BuyingController.get_accepted_warehouse_package`; [buying_controller.py L1822–1846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1822-L1846) `BuyingController.get_package_for_target_warehouse`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-069"></a>

### E-CTL-TRADE-069 · Combine source tracking

`defaulting` · trigger `called-by:BuyingController.update_stock_ledger` · applies to buying transactions · confidence high

An internal receipt has a rejected bundle. Otherwise keep the supplied bundle. Prefer a submitted uncancelled source bundle matching voucher type, name, detail and `from_warehouse`. Otherwise create an outward source copy from rejection alone if no accepted bundle exists, or combine both with `total_qty` set to source quantity.

**Conditions**

- An internal receipt has a rejected bundle. Otherwise keep the supplied bundle.

**Evidence** [buying_controller.py L1615–1633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1615-L1633) `BuyingController.get_source_warehouse_package`; [buying_controller.py L1635–1647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1635-L1647) `BuyingController.get_package_of_source_warehouse`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-070"></a>

### E-CTL-TRADE-070 · Return tracking into transit

`defaulting` · trigger `called-by:BuyingController.update_stock_ledger` · applies to buying transactions · confidence high

An internal transfer is being returned. Other transactions retain the supplied package. Reuse an active submitted source package for that voucher and detail. Otherwise make an inward target copy to `from_warehouse` if no rejected package exists. With rejection create an inward combination at source quantity, using rejection alone as primary when acceptance has no package.

**Conditions**

- An internal transfer is being returned. Other transactions retain the supplied package.

**Evidence** [buying_controller.py L1603–1613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1603-L1613) `BuyingController.get_source_warehouse_reversal_package`; [buying_controller.py L1635–1647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1635-L1647) `BuyingController.get_package_of_source_warehouse`; [buying_controller.py L1649–1661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1649-L1661) `BuyingController.get_returned_source_package`

---

<a id="e-ctl-trade-071"></a>

### E-CTL-TRADE-071 · Purchase movements for capacity checks

`calculation` · trigger `called-by:validate_putaway_capacity` · applies to buying transactions · confidence high

For every item row, stock item or not, report acceptance at the row warehouse even when its quantity is zero. Report a nonzero rejection at the rejected warehouse in converted units. Add a negative received movement if `from_warehouse` exists. This listing does not apply the transit cap. The Putaway Rule capacity check, skipped when no rule is enabled, nets these movements by item and warehouse, ignores rows without a warehouse and tests only positive net quantities.

**Conditions**

- The capacity check needs at least one Putaway Rule that is not disabled.

**Refused when**

- Refuse the voucher when a net incoming quantity exceeds the free capacity of its putaway rule.

**Formula**

Source movement equals minus the result of `get_received_stock_qty`.

**Evidence** [buying_controller.py L1663–1677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1663-L1677) `BuyingController.get_stock_movements`; [putaway_rule.py L533–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L533-L551) `validate_putaway_capacity`

---

<a id="e-ctl-trade-072"></a>

### E-CTL-TRADE-072 · Source issue before acceptance

`posting` · trigger `called-by:BuyingController.update_stock_ledger` · applies to buying transactions · confidence high

The item is stock and computed source units are nonzero. Require an accepted warehouse unless the computed accepted stock units are zero. After order and reservation updates, put a source movement first when a source exists on ordinary submission or return cancellation. Start with the row bundle except on internal return cancellation, where one detail and source warehouse ledger match supplies it without a cancellation filter. Apply [E-CTL-TRADE-069](/kb/rules/e-ctl-trade-1/#e-ctl-trade-069), negate source units and set the row rate as outgoing with recalculation and dependency on this detail. Apply dimensions after overrides and copy populated direct serial and batch fields on cancellation. After the closing check in [E-CTL-TRADE-419](/kb/rules/e-ctl-trade-4/#e-ctl-trade-419), exclude the boundary revaluation itself and refuse dated Standard Cost entries earlier than the latest submitted effective date or its linked revaluation timestamp. At equality reject cancellation only when the active original for this voucher and detail predates that revaluation by creation time. On cancellation check submitted non-recreating reposts, block an in-progress match and skip and cancel a queued match, mark active voucher entries cancelled, refresh future detection and negate prepared units. Recover a missing outgoing rate for a negative result or incoming rate for a positive result from the newest creation matching voucher type, number, detail and item across warehouses and cancellation states. Use absolute value change per unit or zero for missing or zero units, clearing the opposite rate on recovery. Skip zero movements.

**Conditions**

- The item is stock and computed source units are nonzero. Require an accepted warehouse unless the computed accepted stock units are zero.
- A source warehouse is set on an ordinary submission or a return cancellation.

**Refused when**

- Reject an earlier standard cost posting, including an earlier original at a cancellation tie, and identify the effective cost boundary.
- An in-progress valuation repost prevents cancellation until it completes.

**Formula**

Prepared `actual_qty` equals negative `source_qty`.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Receiving flow | Source warehouse | Negative source units at row rate before recalculation. | After E-CTL-TRADE-419 and E-CTL-TRADE-420, invert the movement and recover missing directional cost from the newest matching detail and item, zero when unavailable. |

**Evidence** [buying_controller.py L1679–1721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1679-L1721) `BuyingController.update_stock_ledger`; [stock_controller.py L1567–1602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1567-L1602) `StockController.get_sl_entries`; [stock_ledger.py L279–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L279-L306) `make_sl_entries`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_ledger.py L175–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L175-L194) `validate_standard_cost_posting_date`; [stock_ledger.py L197–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L197-L215) `is_before_standard_cost_boundary`; [stock_ledger.py L218–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L218-L240) `get_standard_cost_boundary`; [stock_ledger.py L243–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L243-L257) `throw_standard_cost_backdated_error`; [stock_ledger.py L401–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L401-L426) `validate_cancellation`; [stock_ledger.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L429-L435) `set_as_cancel`; [utils.py L761–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L761-L773) `get_incoming_outgoing_rate_for_cancel`; [stock_ledger.py L275–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L275-L288) `make_sl_entries`; [buying_controller.py L1425–1432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1425-L1432) `BuyingController.get_accepted_stock_qty`; [buying_controller.py L1438–1456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1438-L1456) `BuyingController.get_source_warehouse_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_controller.py L1615–1633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1615-L1633) `BuyingController.get_source_warehouse_package`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-ctl-trade-073"></a>

### E-CTL-TRADE-073 · Accepted warehouse movement

`posting` · trigger `called-by:BuyingController.update_stock_ledger` · applies to buying transactions · confidence high

The item is stock and computed source units are nonzero. Require an accepted warehouse unless the computed accepted stock units are zero. Prepare signed accepted units with inward tracking, outward on cancellation. Normal receipts use `valuation_rate` and request recalculation for a source warehouse or subcontract with a bill or `fg_item`. Returns force the row bundle and recalculation, mark a dependency if sourced, and use zero outgoing value when serial-wise valuation is disabled or the return rate otherwise. After the closing check in [E-CTL-TRADE-419](/kb/rules/e-ctl-trade-4/#e-ctl-trade-419), apply the standard cost date and cancellation creation tests of [E-CTL-TRADE-420](/kb/rules/e-ctl-trade-4/#e-ctl-trade-420). On cancellation check submitted non-recreating reposts, block an in-progress match and skip and cancel a queued match, mark active voucher entries cancelled, refresh future detection and negate prepared units. Recover a missing outgoing rate for a negative result or incoming rate for a positive result from the newest creation matching voucher type, number, detail and item across warehouses and cancellation states. Use absolute value change per unit or zero for missing or zero units, clearing the opposite rate on recovery. Skip zero movements.

**Conditions**

- The item is stock and computed source units are nonzero. Require an accepted warehouse unless the computed accepted stock units are zero.

**Refused when**

- Reject an earlier standard cost posting, including an earlier original at a cancellation tie, and identify the effective cost boundary.
- An in-progress valuation repost prevents cancellation until it completes.

**Formula**

Prepared `actual_qty` equals signed accepted stock units.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Accepted warehouse on receipt | Accepted warehouse on return | Signed accepted units valued at receipt or return rate. | After E-CTL-TRADE-419 and E-CTL-TRADE-420, invert the movement and recover missing directional cost from the newest matching detail and item, zero when unavailable. |

**Evidence** [buying_controller.py L1683–1694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1683-L1694) `BuyingController.update_stock_ledger`; [buying_controller.py L1723–1762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1723-L1762) `BuyingController.update_stock_ledger`; [stock_controller.py L1567–1602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1567-L1602) `StockController.get_sl_entries`; [stock_ledger.py L279–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L279-L306) `make_sl_entries`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_ledger.py L175–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L175-L194) `validate_standard_cost_posting_date`; [stock_ledger.py L197–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L197-L215) `is_before_standard_cost_boundary`; [stock_ledger.py L218–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L218-L240) `get_standard_cost_boundary`; [stock_ledger.py L243–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L243-L257) `throw_standard_cost_backdated_error`; [stock_ledger.py L401–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L401-L426) `validate_cancellation`; [stock_ledger.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L429-L435) `set_as_cancel`; [utils.py L761–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L761-L773) `get_incoming_outgoing_rate_for_cancel`; [stock_ledger.py L275–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L275-L288) `make_sl_entries`; [buying_controller.py L1425–1432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1425-L1432) `BuyingController.get_accepted_stock_qty`; [buying_controller.py L1438–1456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1438-L1456) `BuyingController.get_source_warehouse_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

---

<a id="e-ctl-trade-074"></a>

### E-CTL-TRADE-074 · Deferred source reversal

`posting` · trigger `called-by:BuyingController.update_stock_ledger` · applies to buying transactions · confidence high

The item is stock and computed source units are nonzero. Require an accepted warehouse unless the computed accepted stock units are zero. Defer an existing source on ordinary cancellation or return submission until after any rejected movement. Start without a bundle except on internal cancellation, where one active ledger match by detail uses the source warehouse if rejection has a bundle or the accepted warehouse otherwise. Apply [E-CTL-TRADE-070](/kb/rules/e-ctl-trade-1/#e-ctl-trade-070), request recalculation and assign the return cost as incoming for internal returns. After the closing check in [E-CTL-TRADE-419](/kb/rules/e-ctl-trade-4/#e-ctl-trade-419), exclude the boundary revaluation itself and refuse dated Standard Cost entries earlier than the latest submitted effective date or its linked revaluation timestamp. At equality reject cancellation only when the active original for this voucher and detail predates that revaluation by creation time. On cancellation check submitted non-recreating reposts, block an in-progress match and skip and cancel a queued match, mark active voucher entries cancelled, refresh future detection and negate prepared units. Recover a missing outgoing rate for a negative result or incoming rate for a positive result from the newest creation matching voucher type, number, detail and item across warehouses and cancellation states. Use absolute value change per unit or zero for missing or zero units, clearing the opposite rate on recovery. Skip zero movements.

**Conditions**

- The item is stock and computed source units are nonzero. Require an accepted warehouse unless the computed accepted stock units are zero.
- A source exists on ordinary cancellation or return submission.

**Refused when**

- Reject an earlier standard cost posting, including an earlier original at a cancellation tie, and identify the effective cost boundary.
- An in-progress valuation repost prevents cancellation until it completes.

**Formula**

Prepared units equal minus `source_qty`.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Source warehouse on return | Transfer flow | Opposite signed source units with rate recalculation. | After E-CTL-TRADE-419 and E-CTL-TRADE-420, invert the movement and recover missing directional cost from the newest matching detail and item, zero when unavailable. |

**Evidence** [buying_controller.py L1683–1694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1683-L1694) `BuyingController.update_stock_ledger`; [buying_controller.py L1764–1792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1764-L1792) `BuyingController.update_stock_ledger`; [buying_controller.py L1810–1811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1810-L1811) `BuyingController.update_stock_ledger`; [buying_controller.py L1596–1601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1596-L1601) `BuyingController.get_submitted_package`; [stock_ledger.py L279–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L279-L306) `make_sl_entries`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_ledger.py L175–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L175-L194) `validate_standard_cost_posting_date`; [stock_ledger.py L197–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L197-L215) `is_before_standard_cost_boundary`; [stock_ledger.py L218–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L218-L240) `get_standard_cost_boundary`; [stock_ledger.py L243–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L243-L257) `throw_standard_cost_backdated_error`; [stock_ledger.py L401–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L401-L426) `validate_cancellation`; [stock_ledger.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L429-L435) `set_as_cancel`; [utils.py L761–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L761-L773) `get_incoming_outgoing_rate_for_cancel`; [stock_ledger.py L275–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L275-L288) `make_sl_entries`; [buying_controller.py L1425–1432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1425-L1432) `BuyingController.get_accepted_stock_qty`; [buying_controller.py L1438–1456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1438-L1456) `BuyingController.get_source_warehouse_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_controller.py L1603–1613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1603-L1613) `BuyingController.get_source_warehouse_reversal_package`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-ctl-trade-075"></a>

### E-CTL-TRADE-075 · Rejected movement and batch submission

`posting` · trigger `called-by:BuyingController.update_stock_ledger` · applies to buying transactions · confidence high

Every stock row with nonzero `rejected_qty` qualifies independently of the accepted movement. Send converted rejected units to `rejected_warehouse` using the rejection bundle. Apply the rejected value as outgoing on returns or incoming otherwise and zero the opposite rate. After any deferred source entry and all items, append supplier warehouse entries only for the old subcontract flow. Submit with `allow_negative_stock` and `via_landed_cost_voucher` defaulting false, then update batches and validate reservations. [E-CTL-TRADE-393](/kb/rules/e-ctl-trade-4/#e-ctl-trade-393) defines the supplier movement. Unlike the accepted quantity, a returned rejection is not limited to what the original row posted, and no rate recalculation is requested for the rejected movement.

**Conditions**

- Every stock row with nonzero `rejected_qty` qualifies independently of the accepted movement.

**Steps**

1. Send converted rejected units to `rejected_warehouse` using the rejection bundle. Apply the rejected value as outgoing on returns or incoming otherwise and zero the opposite rate.
2. After any deferred source entry and all items, append supplier warehouse entries only for the old subcontract flow. Submit with `allow_negative_stock` and `via_landed_cost_voucher` defaulting false, then update batches and validate reservations.

**Formula**

Prepared rejection equals `get_stock_qty` applied to `rejected_qty`.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Rejected warehouse for receipts | Rejected warehouse for returns | Converted rejection at rejected value. | Cancel flips the quantity and fills missing directional rates. |

**Evidence** [buying_controller.py L1683–1689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1683-L1689) `BuyingController.update_stock_ledger`; [buying_controller.py L1794–1808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1794-L1808) `BuyingController.update_stock_ledger`; [buying_controller.py L1810–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1810-L1820) `BuyingController.update_stock_ledger`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_ledger.py L279–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L279-L306) `make_sl_entries`

---

<a id="e-ctl-trade-076"></a>

### E-CTL-TRADE-076 · Stock entry context and cancellation

`posting` · trigger `called-by:BuyingController.update_stock_ledger` · applies to buying transactions · confidence high

The controller builds entries from document and child data. A nonempty batch uses its first entry's cancellation flag. Attach fiscal year, posting timestamp, voucher, detail, stock unit, company, row or header project and cancellation state. Apply movement overrides then inventory dimensions and legacy serial or batch fields on cancellation. After creating nonzero movements, repost stock items with bin reserved stock, update bins, check future dimension balances after the batch and invalidate future detection again. After the closing check in [E-CTL-TRADE-419](/kb/rules/e-ctl-trade-4/#e-ctl-trade-419), exclude the boundary revaluation itself and refuse dated Standard Cost entries earlier than the latest submitted effective date or its linked revaluation timestamp. At equality reject cancellation only when the active original for this voucher and detail predates that revaluation by creation time. On cancellation check submitted non-recreating reposts, block an in-progress match and skip and cancel a queued match, mark active voucher entries cancelled, refresh future detection and negate prepared units. Recover a missing outgoing rate for a negative result or incoming rate for a positive result from the newest creation matching voucher type, number, detail and item across warehouses and cancellation states. Use absolute value change per unit or zero for missing or zero units, clearing the opposite rate on recovery. Skip zero movements.

**Conditions**

- The controller builds entries from document and child data. A nonempty batch uses its first entry's cancellation flag.

**Refused when**

- Reject an earlier standard cost posting, including an earlier original at a cancellation tie, and identify the effective cost boundary.
- An in-progress valuation repost prevents cancellation until it completes.

**Formula**

Cancelled movement equals negative prepared `actual_qty`.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Destination | Origin | Stock units with directional rate recovery. | After E-CTL-TRADE-419 and E-CTL-TRADE-420, invert the movement and recover missing directional cost from the newest matching detail and item, zero when unavailable. |

**Evidence** [buying_controller.py L1683–1694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1683-L1694) `BuyingController.update_stock_ledger`; [buying_controller.py L1727–1735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1727-L1735) `BuyingController.update_stock_ledger`; [stock_controller.py L1567–1602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1567-L1602) `StockController.get_sl_entries`; [stock_ledger.py L275–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L275-L328) `make_sl_entries`; [stock_ledger.py L175–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L175-L194) `validate_standard_cost_posting_date`; [stock_ledger.py L197–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L197-L215) `is_before_standard_cost_boundary`; [stock_ledger.py L218–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L218-L240) `get_standard_cost_boundary`; [stock_ledger.py L243–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L243-L257) `throw_standard_cost_backdated_error`; [stock_ledger.py L401–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L401-L426) `validate_cancellation`; [stock_ledger.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L429-L435) `set_as_cancel`; [utils.py L761–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L761-L773) `get_incoming_outgoing_rate_for_cancel`; [stock_ledger.py L329–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L329-L335) `make_sl_entries`; [stock_ledger.py L338–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L338-L345) `validate_future_dimension_balances`; [stock_ledger.py L348–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L348-L350) `run_pending_dimension_checks`; [stock_ledger.py L360–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L360-L387) `repost_current_voucher`

---

<a id="e-ctl-trade-077"></a>

### E-CTL-TRADE-077 · Order hold check

`validation` · trigger `called-by:BuyingController.check_purchase_order_on_hold_or_close` · applies to Purchase Order · confidence high

Returns bypass this check. Otherwise delegate purchase order hold and closure checks using the supplied reference field and optional exclusion field. Purchase Receipt runs it with `purchase_order` during validation and again on cancellation. Purchase Invoice does the same but excludes rows that carry `purchase_receipt`. [E-CTL-TRADE-388](/kb/rules/e-ctl-trade-4/#e-ctl-trade-388) defines the refusal.

**Conditions**

- The current document is not a return.

**Evidence** [buying_controller.py L1848–1854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1848-L1854) `BuyingController.check_purchase_order_on_hold_or_close`; [purchase_receipt.py L302–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L302-L302) `PurchaseReceipt.validate`; [purchase_receipt.py L422–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L422-L425) `PurchaseReceipt.on_cancel`; [purchase_invoice.py L322–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L322-L322) `PurchaseInvoice.validate`; [purchase_invoice.py L2103–2103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2103-L2103) `PurchaseInvoice.on_cancel`

---

<a id="e-ctl-trade-078"></a>

### E-CTL-TRADE-078 · Ordered and subcontract reservations

`state` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Order · confidence high

Purchase receipt rows need `purchase_order`. Invoice rows also need `po_detail`. Group receipt detail links or invoice order detail links by order. Load each order lazily. For eligible orders update ordered quantity for those rows, then refresh subcontract reservations only under `is_old_subcontracting_flow`. Receipt lists can include a blank detail. The order filters by membership and updates each distinct coded stock item and populated warehouse once, excluding supplier deliveries. Only orders themselves using the old flow refresh reservations, for each supplied material with a code at its reserve warehouse.

**Conditions**

- Purchase receipt rows need `purchase_order`. Invoice rows also need `po_detail`.

**Refused when**

- Reject a cancelled order even on return, or a closed order outside a return, identifying the unavailable order.

**Evidence** [buying_controller.py L1856–1880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1856-L1880) `BuyingController.update_ordered_and_reserved_qty`; [purchase_order.py L508–521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L508-L521) `PurchaseOrder.update_ordered_qty`; [purchase_order.py L771–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L771-L776) `PurchaseOrder.update_reserved_qty_for_subcontract`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-079"></a>

### E-CTL-TRADE-079 · Purchase submission

`automation` · trigger `on_submit` · applies to Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

Skip returns entirely. For receipts and invoices process fixed assets first. For orders, receipts and invoices then invoke `update_last_purchase_rate` with `is_submit` set to one. [E-CTL-TRADE-389](/kb/rules/e-ctl-trade-4/#e-ctl-trade-389) defines the historical rate selection.

**Conditions**

- Skip returns entirely.

**Evidence** [buying_controller.py L1882–1890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1882-L1890) `BuyingController.on_submit`

---

<a id="e-ctl-trade-080"></a>

### E-CTL-TRADE-080 · Purchase cancellation

`automation` · trigger `on_cancel` · applies to Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

Run inherited cancellation first and stop here for returns. For Purchase Order, Purchase Receipt and Purchase Invoice request last-price refresh in cancellation mode, excluding internal suppliers, disabled updates and free rows under [E-CTL-TRADE-389](/kb/rules/e-ctl-trade-4/#e-ctl-trade-389). Only receipts and stock-updating invoices attempt force deletion of one Asset Movement by document reference. All receipts and invoices, including invoices without stock updating, then request asset cleanup with the matching purchase link and deletion enabled under [E-CTL-TRADE-087](/kb/rules/e-ctl-trade-1/#e-ctl-trade-087) and [E-CTL-TRADE-088](/kb/rules/e-ctl-trade-1/#e-ctl-trade-088).

**Conditions**

- The local work excludes returns. Movement deletion excludes non-stock invoices, while both receipt and invoice paths request asset cleanup.

**Evidence** [buying_controller.py L1892–1905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1892-L1905) `BuyingController.on_cancel`; [buying_controller.py L2095–2100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2095-L2100) `BuyingController.delete_linked_asset`; [utils.py L15–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L15-L27) `update_last_purchase_rate`

**Audit** round 1 (before the re-read): inaccurate

---

<a id="e-ctl-trade-081"></a>

### E-CTL-TRADE-081 · Budget controller selection

`validation` · trigger `called-by:BuyingController.validate_budget` · applies to buying transactions · confidence high

When Accounts Settings disables `use_legacy_budget_controller`, the buying controller sends the whole document to `BudgetValidation` regardless of its status. When the setting is enabled, only submitted documents undergo validation. For each item the legacy check receives the item's fields supplemented by the parent's document type, company and posting date. It uses the scheduled date (`schedule_date`) for Material Request and the transaction date (`transaction_date`) otherwise. Purchase Order calls this on submission after ordered quantity refresh and during item editing. Material Request submission calls it only for Purchase requests if any submitted budget applies to material requests, without limiting that existence test to the company.

**Conditions**

- The whole-document path runs when `use_legacy_budget_controller` is off.
- The per-item path requires the setting to be on and the parent's `docstatus` to equal 1. Other statuses bypass that path.

**Settings**

- Accounts Settings.`use_legacy_budget_controller` selects per-item validation.

**Evidence** [buying_controller.py L1907–1929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1907-L1929) `BuyingController.validate_budget`; [purchase_order.py L573–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L573-L587) `PurchaseOrder.on_submit`; [accounts_controller.py L5401–5405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5401-L5405) `update_child_qty_rate`; [material_request.py L379–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L379-L388) `MaterialRequest.on_submit`

---

<a id="e-ctl-trade-082"></a>

### E-CTL-TRADE-082 · Automatic asset count

`automation` · trigger `on_submit` · applies to Asset · confidence high

Skip invoices without stock updates, and do nothing unless some line item is a fixed asset item. Rows are selected by their own `is_fixed_asset` flag. Automatic creation requires `auto_create_assets` and a naming series. Bulk load item creation, grouping and naming options. Use dimensions including project and cost center. Create one grouped record for a grouped item. Otherwise create one record per unit of the row quantity in the purchase unit, truncating any fraction and not converting to stock units. Flag manual creation when automation is off. The submit caller excludes returns. An ungrouped nonpositive integer count produces no assets, while grouping always calls creation once.

**Conditions**

- Skip invoices without stock updates. Fixed asset items must exist. Automatic creation requires `auto_create_assets` and a naming series.

**Settings**

- Item.`auto_create_assets` enables automatic creation and `is_grouped_asset` chooses one combined record.

**Refused when**

- For an automatic item missing `asset_naming_series` stop and identify the row needing a series.

**Evidence** [buying_controller.py L1931–1937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1931-L1937) `BuyingController.process_fixed_asset`; [buying_controller.py L1939–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1939-L1961) `BuyingController.auto_make_assets`; [buying_controller.py L1986–1999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1986-L1999) `BuyingController.auto_make_assets`; [buying_controller.py L2145–2154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2145-L2154) `get_asset_item_details`; [buying_controller.py L1882–1887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1882-L1887) `BuyingController.on_submit`

---

<a id="e-ctl-trade-083"></a>

### E-CTL-TRADE-083 · Asset creation feedback

`automation` · trigger `on_submit` · applies to Asset · confidence high

Each fixed asset item contributes a message. Show only counts above 5 created records. For smaller counts include links with singular wording for one. Manual creation sets the alert flag for the entire accumulated set, which is displayed with a green indicator.

**Conditions**

- Each fixed asset item contributes a message.

**Edge cases**

- An automatically created ungrouped row whose quantity truncates to zero creates nothing but still adds the plural success message with an empty link list.

**Evidence** [buying_controller.py L1962–1985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1962-L1985) `BuyingController.auto_make_assets`; [buying_controller.py L1992–2001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1992-L2001) `BuyingController.auto_make_assets`

---

<a id="e-ctl-trade-084"></a>

### E-CTL-TRADE-084 · Draft asset basis

`calculation` · trigger `on_submit` · applies to Asset · confidence high

Asset creation requires `asset_location`. Grouping defaults off. Use full row quantity for a grouped asset and one otherwise. Set both purchase values to converted valuation cost. Use item name, category and series with AST fallback, supplier, company, location, posting date and corresponding receipt or invoice and child links. Start in Draft with depreciation calculation off.

**Conditions**

- Asset creation requires `asset_location`. Grouping defaults off.

**Refused when**

- Refuse a missing location and request it for the specified asset row.

**Formula**

`purchase_amount` and `net_purchase_amount` equal `valuation_rate` × (`conversion_factor` or one) × `asset_quantity`.

**Evidence** [buying_controller.py L2003–2038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2003-L2038) `BuyingController.make_asset`

---

<a id="e-ctl-trade-085"></a>

### E-CTL-TRADE-085 · Asset dimensions and insert

`automation` · trigger `on_submit` · applies to Asset · confidence high

Each supplied accounting dimension is filled only if absent on the new asset. Prefer the row value, then the document value, then the company default. Suppress validation and mandatory checks, populate missing values and insert directly. Return the asset name.

**Conditions**

- Each supplied accounting dimension is filled only if absent on the new asset.

**Porting notes**

- Direct insertion bypasses the ordinary save path.

**Evidence** [buying_controller.py L2040–2051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2040-L2051) `BuyingController.make_asset`

---

<a id="e-ctl-trade-086"></a>

### E-CTL-TRADE-086 · Reference movement removal

`state` · trigger `on_cancel` · applies to Asset Movement · confidence high

Skip invoices without `update_stock`. Look up one Asset Movement by `reference_name` equal to this document and force deletion by the resulting name. When none matches, the empty name makes the deletion a no-op. Only one matching movement is taken. Force skips link checks but the framework still refuses to delete a submitted record, so a submitted movement blocks the cancellation.

**Conditions**

- Skip invoices without `update_stock`.

**Refused when**

- A submitted record cannot be deleted and must be cancelled first.

**Evidence** [buying_controller.py L2095–2100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2095-L2100) `BuyingController.delete_linked_asset`; [delete_doc.py L88–92](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L88-L92) `delete_doc`; [delete_doc.py L306–324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L306-L324) `check_permission_and_not_submitted`

---

<a id="e-ctl-trade-087"></a>

### E-CTL-TRADE-087 · Delete automatic assets

`state` · trigger `on_cancel` · applies to Asset · confidence high

For each fixed asset item match assets by purchase link and item code, whatever their state. When the caller requests deletion and the item currently enables `auto_create_assets`, force delete every movement joined through a movement item for the asset, including movements that also carry other assets, then force delete the asset. Skip the remaining state checks for this branch. The framework still refuses to delete a submitted record even with force, so a submitted asset or movement makes the cancellation fail.

**Conditions**

- For each fixed asset item match assets by purchase link and item code. The caller requests deletion and the item currently enables `auto_create_assets`.

**Refused when**

- A submitted record cannot be deleted and must be cancelled first.

**Edge cases**

- Selection is not restricted by asset state or individual purchase detail.

**Evidence** [buying_controller.py L2053–2073](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2053-L2073) `BuyingController.update_fixed_asset`; [delete_doc.py L306–324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L306-L324) `check_permission_and_not_submitted`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-088"></a>

### E-CTL-TRADE-088 · Detach other assets

`state` · trigger `on_cancel` · applies to Asset · confidence high

The matched fixed asset is outside automatic deletion. The cancellation branch requires parent docstatus equal to 2. On cancellation skip cancelled assets and clear purchase link and supplier on drafts. Otherwise save remaining assets with mandatory and post-submit validation disabled, also suppressing normal validation for drafts.

**Conditions**

- The matched fixed asset is outside automatic deletion. The cancellation branch requires parent docstatus equal to 2.

**Refused when**

- When cancellation requests deletion of a submitted asset outside automatic deletion, block cancellation until that asset is cancelled.

**Edge cases**

- Only the document link and supplier are cleared on a draft asset; its row-level purchase link stays.

**Evidence** [buying_controller.py L2053–2061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2053-L2061) `BuyingController.update_fixed_asset`; [buying_controller.py L2075–2093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2075-L2093) `BuyingController.update_fixed_asset`

---

<a id="e-ctl-trade-089"></a>

### E-CTL-TRADE-089 · Purchase schedule floor

`validation` · trigger `validate` · applies to buying transactions · confidence high

Purchase Order validation and Material Request validation run this, and Material Request runs it again before an update after submission. Nothing happens without items. When any item date exists it replaces the header date with the earliest such date. Fill empty row dates from the resulting header. With a transaction date, compare each scheduled calendar date against it. Equality passes.

**Conditions**

- Items exist. When any item date exists it replaces the header date with the earliest such date.

**Refused when**

- Reject a row scheduled earlier than the transaction and identify the date fields.
- If neither header nor rows yield a date, require a schedule date.

**Evidence** [buying_controller.py L2102–2132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2102-L2132) `BuyingController.validate_schedule_date`; [purchase_order.py L218–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L218-L224) `PurchaseOrder.validate`; [material_request.py L190–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L190-L193) `MaterialRequest.validate`; [material_request.py L321–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L321-L322) `MaterialRequest.before_update_after_submit`

---

<a id="e-ctl-trade-090"></a>

### E-CTL-TRADE-090 · Purchasable item flags

`validation` · trigger `validate` · applies to buying transactions · confidence high

Skip Material Request and documents with no item codes. Query supplied codes for a zero `is_sub_contracted_item` flag in the old flow or zero `is_purchase_item` otherwise. Only records returned by that query fail. Adding rows to a submitted order through the item update action runs the same helper on the new rows only, with `is_sales_item` for Sales Order and Quotation and `is_purchase_item` for every other parent, even under the old subcontracting flow. Selling validation reuses the helper with `is_sales_item`.

**Conditions**

- Skip Material Request and documents with no item codes.

**Refused when**

- Stop for one or more disabled items, listing them and explaining which item capability to enable.

**Evidence** [buying_controller.py L2134–2142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2134-L2142) `BuyingController.validate_items`; [buying_controller.py L2157–2195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2157-L2195) `validate_item_type`; [accounts_controller.py L5009–5019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5009-L5019) `update_child_qty_rate.validate_new_item_types`; [selling_controller.py L1125–1129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1125-L1129) `SellingController.validate_items`; [buying_controller.py L64–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L64-L64) `BuyingController.validate`

---

<a id="e-ctl-trade-091"></a>

### E-CTL-TRADE-091 · Purchase stock progress basis

`calculation` · trigger `called-by:get_stock_qty_status_args` · applies to buying transactions · confidence high

The caller's `round_total` defaults true. With stock quantity editing disabled sum `stock_qty`. With editing enabled sum raw converted quantities and pass `round_total` as the target precision option. Purchase Order uses it for ordered progress on Material Request and Supplier Quotation rows and on packed Sales Order rows. For the Sales Order item update it passes the selling stock quantity editing setting as `round_total`, so editable purchase units with that selling setting off sum without rounding. A subcontracted order uses the returned source field for rows without `fg_item` and `fg_item_qty` otherwise.

**Conditions**

- The caller's `round_total` defaults true.

**Settings**

- Stock Settings.`allow_to_edit_stock_uom_qty_for_purchase` changes the aggregation basis.
- Stock Settings `allow_to_edit_stock_uom_qty_for_sales` decides rounding of the Sales Order item total.

**Formula**

Editable source equals qty × `conversion_factor`.

**Evidence** [buying_controller.py L2281–2287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2281-L2287) `get_stock_qty_status_args`; [purchase_order.py L181–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L181-L207) `PurchaseOrder.__init__`; [purchase_order.py L533–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L533-L538) `PurchaseOrder.update_prevdoc_status`; [purchase_order.py L642–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L642-L665) `PurchaseOrder.get_sales_order_status_updater`

---

<a id="e-ctl-trade-092"></a>

### E-CTL-TRADE-092 · Receipt and return progress rounding

`calculation` · trigger `called-by:StatusUpdater._update_children` · applies to buying transactions · confidence high

For Material Request progress combine submitted Purchase Receipt and stock-updating Purchase Invoice detail quantities for the linked request row before rounding. The current source child controls rounding through stock quantity editability or its stock unit’s whole-number requirement. For a Purchase Receipt return updating its original receipt detail, use negative converted received quantities and additionally round for a source item marked stock or fixed asset. When selected, round the combined value once at the target field precision. Otherwise leave it unrounded.

**Conditions**

- A current source child matches the configured source type and has a populated join field. Only a receipt return installs the original receipt return configuration.

**Settings**

- Stock Settings `allow_to_edit_stock_uom_qty_for_purchase` or the source UOM’s `must_be_whole_number` enables rounding.

**Formula**

Receipt source equals qty × `conversion_factor`. Returned source equals negative `received_qty` × `conversion_factor`.

**Evidence** [buying_controller.py L2290–2293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2290-L2293) `get_received_stock_qty_status_args`; [buying_controller.py L2296–2301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2296-L2301) `rounds_stock_qty`; [buying_controller.py L2304–2310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2304-L2310) `get_returned_stock_qty_status_args`; [buying_controller.py L2313–2318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2313-L2318) `rounds_received_stock_qty`; [purchase_receipt.py L192–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L192-L208) `PurchaseReceipt.__init__`; [purchase_receipt.py L243–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L243-L247) `PurchaseReceipt.update_prevdoc_status`; [purchase_receipt.py L266–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L266-L276) `PurchaseReceipt.get_return_status_updaters`; [purchase_invoice.py L899–901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L899-L901) `PurchaseInvoice.update_status_updater_args`; [purchase_invoice.py L921–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L921-L938) `PurchaseInvoice.update_status_updater_args`; [status_updater.py L657–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L657-L714) `StatusUpdater._update_children`

**Audit** round 1 (before the re-read): inaccurate

---

<a id="e-ctl-trade-093"></a>

### E-CTL-TRADE-093 · Scope of return checks

`validation` · trigger `called-by:validate_return` · applies to sales and purchase returns · confidence high

The document exposes `is_return`, sets it and supplies `return_against`. Validate the original first, then returned items, then warehouse stock. Standalone returns skip all three through this entry point. Accounts validation calls this inside the currency-field branch after tax and advance calculation. Subcontracting Receipt calls it after previous-document validation and before its supplier warehouse check.

**Conditions**

- The document exposes `is_return`, sets it and supplies `return_against`.

**Evidence** [sales_and_purchase_return.py L39–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L39-L47) `validate_return`; [accounts_controller.py L355–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L355-L364) `AccountsController.validate`; [subcontracting_receipt.py L216–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L216-L218) `SubcontractingReceipt.validate`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-094"></a>

### E-CTL-TRADE-094 · Moved stock detection

`validation` · trigger `called-by:validate_return` · applies to Purchase Receipt, Purchase Invoice · confidence high

Only submitted receipts and submitted stock-updating purchase invoices qualify. Rows need negative accepted quantity, item and warehouse, stock classification, no serial or batch tracking and FIFO or LIFO valuation. Load original accepted and rejected warehouses. Match a referenced row by name, or all rows of the item without a reference. Record the current index as moved only when at least one original warehouse exists and the current one is outside that list. Read all original items by parent without status filter or explicit ordering. The valuation method is the item's own, else the company default.

**Conditions**

- Only submitted receipts and submitted stock-updating purchase invoices qualify. Rows need negative accepted quantity, item and warehouse, stock classification, no serial or batch tracking and FIFO or LIFO valuation.

**Evidence** [sales_and_purchase_return.py L50–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L50-L61) `validate_return_warehouse_stock`; [sales_and_purchase_return.py L88–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L88-L101) `get_moved_rows`; [sales_and_purchase_return.py L112–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L112-L141) `get_receipt_warehouses_if_moved`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`

---

<a id="e-ctl-trade-095"></a>

### E-CTL-TRADE-095 · Moved stock at original price

`validation` · trigger `called-by:validate_return` · applies to Purchase Receipt, Purchase Invoice · confidence high

Only submitted purchase receipts or stock-updating invoices with moved rows participate. Include every negative row sharing a moved item and warehouse. Process unmoved rows first, preserving relative order. For each item, warehouse and commercially rounded return rate at 9 places, initialize one balance from the prior ledger queue at posting timestamp by summing quantities with equally rounded matching rates. Empty queues supply zero. Deduct absolute converted quantity rounded at `stock_qty` precision. Use one for stock unit or missing factor. Test the rounded remainder only on moved rows. Take one active entry at or before posting for the item and warehouse, newest timestamp then creation first. Commercial rounding follows [E-CTL-TRADE-407](/kb/rules/e-ctl-trade-4/#e-ctl-trade-407).

**Conditions**

- Only submitted purchase receipts or stock-updating invoices with moved rows participate. Include every negative row sharing a moved item and warehouse.

**Steps**

1. Process unmoved rows first, preserving relative order. For each item, warehouse and commercially rounded return rate at 9 places, initialize one balance from the prior ledger queue at posting timestamp by summing quantities with equally rounded matching rates. Empty queues supply zero.
2. Deduct absolute converted quantity rounded at `stock_qty` precision. Use one for stock unit or missing factor. Test the rounded remainder only on moved rows.

**Refused when**

- For a negative moved-row balance, refuse the warehouse, show the company-currency receipt rate and direct the user to the first original warehouse.

**Porting notes**

- The local balance prevents double use within one validation, without an explicit inter-document lock.

**Formula**

Balance equals matching queue units minus cumulative absolute rounded conversions.

**Evidence** [sales_and_purchase_return.py L50–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L50-L85) `validate_return_warehouse_stock`; [sales_and_purchase_return.py L104–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L104-L109) `get_rows_taking_moved_stock`; [sales_and_purchase_return.py L144–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L144-L156) `get_qty_held_at_rate`; [valuation.py L269–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L269-L271) `round_rate`; [stock_ledger.py L2843–2847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2843-L2847) `get_previous_sle`; [stock_ledger.py L2863–2930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2863-L2930) `get_stock_ledger_entries`

---

<a id="e-ctl-trade-096"></a>

### E-CTL-TRADE-096 · Original existence

`validation` · trigger `called-by:validate_return` · applies to sales and purchase returns · confidence high

A linked return names an original. Look up the reference within the same document type. Load it only if it exists.

**Conditions**

- A linked return names an original.

**Refused when**

- Refuse a nonexistent original and identify the invalid return reference.

**Evidence** [sales_and_purchase_return.py L159–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L159-L163) `validate_return_against`

---

<a id="e-ctl-trade-097"></a>

### E-CTL-TRADE-097 · Return party equality

`validation` · trigger `called-by:validate_return` · applies to sales and purchase returns · confidence high

The original was loaded. Compare customer on Sales Invoice and Delivery Note. Compare supplier on every other type. Equal values pass even when both are missing.

**Conditions**

- The original was loaded.

**Refused when**

- Block different parties and identify both values and the original.

**Edge cases**

- Point of sale invoices and subcontracting receipts fall on the supplier side, so a point of sale return never compares the customer.

**Evidence** [sales_and_purchase_return.py L165–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L165-L177) `validate_return_against`

---

<a id="e-ctl-trade-098"></a>

### E-CTL-TRADE-098 · Return timestamp floor

`validation` · trigger `called-by:validate_return` · applies to sales and purchase returns · confidence high

The original is submitted and company and party match. Treat a missing time on either side as midnight. Compare combined timestamps and permit equality. This block makes no separate refusal for a different company or unsubmitted original.

**Conditions**

- The original is submitted and company and party match.
- Missing times count as midnight.

**Refused when**

- Block a return earlier than the original and show the original timestamp.

**Evidence** [sales_and_purchase_return.py L179–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L179-L194) `validate_return_against`

---

<a id="e-ctl-trade-099"></a>

### E-CTL-TRADE-099 · Return currency

`validation` · trigger `called-by:validate_return` · applies to sales and purchase returns · confidence high

The original is submitted and company and party match. Require the exact original currency. The comparison is skipped outside this branch.

**Conditions**

- The original is submitted and company and party match.

**Refused when**

- If currencies differ, reject the return and identify the required currency.

**Evidence** [sales_and_purchase_return.py L179–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L179-L183) `validate_return_against`; [sales_and_purchase_return.py L196–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L196-L201) `validate_return_against`

---

<a id="e-ctl-trade-100"></a>

### E-CTL-TRADE-100 · Return exchange rate

`validation` · trigger `called-by:validate_return` · applies to sales and purchase returns · confidence high

The original is submitted and company and party match. Compare `conversion_rate` directly without precision adjustment. No rate check occurs outside this branch.

**Conditions**

- The original is submitted and company and party match.

**Refused when**

- If conversion rates differ, reject the return and show the original rate.

**Evidence** [sales_and_purchase_return.py L179–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L179-L183) `validate_return_against`; [sales_and_purchase_return.py L203–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L203-L209) `validate_return_against`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-101"></a>

### E-CTL-TRADE-101 · Stock credit constraint

`validation` · trigger `called-by:validate_return` · applies to Sales Invoice · confidence high

Company and party match a submitted original Sales Invoice and the return requests `update_stock`. Allow stock updates only if the original also moved stock. A return may leave stock updating off.

**Conditions**

- Company and party match a submitted original Sales Invoice and the return requests `update_stock`.

**Refused when**

- If only the return updates stock, refuse it because delivery did not occur through that invoice.

**Evidence** [sales_and_purchase_return.py L179–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L179-L183) `validate_return_against`; [sales_and_purchase_return.py L211–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L211-L217) `validate_return_against`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-102"></a>

### E-CTL-TRADE-102 · Index original quantities and prices

`calculation` · trigger `called-by:validate_return` · applies to sales and purchase returns · confidence high

All original child rows qualify. Delivery notes and sales invoices also contribute packed components. Group by item and named detail. Also index delivery rows by item alone. Packed rows contribute quantity directly as stock units to the item key. Accumulate quantities and converted stock units, keeping the initial factor and highest stock-unit price starting from zero. Include received and rejected quantities on purchase invoices and purchase or subcontracting receipts. Collect parsed serials and append batch numbers when present. The main query omits both on purchase invoices. Neither original query filters by status or limits or orders the result. The packed query filters only by parent name. Serial parsing keeps lists or trims comma and newline separated text and drops empty elements.

**Conditions**

- All original child rows qualify. Delivery notes and sales invoices also contribute packed components.

**Steps**

1. Group by item and named detail. Also index delivery rows by item alone. Packed rows contribute quantity directly as stock units to the item key.
2. Accumulate quantities and converted stock units, keeping the initial factor and highest stock-unit price starting from zero. Include received and rejected quantities on purchase invoices and purchase or subcontracting receipts.
3. Collect parsed serials and append batch numbers when present. The main query omits both on purchase invoices.

**Formula**

Original stock units equal qty × (`conversion_factor` or one). Stock unit price equals rate divided by that same factor.

**Evidence** [sales_and_purchase_return.py L220–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L220-L247) `validate_returned_items`; [sales_and_purchase_return.py L539–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L539-L577) `get_ref_item_dict`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

---

<a id="e-ctl-trade-103"></a>

### E-CTL-TRADE-103 · Reference requirements

`validation` · trigger `called-by:validate_return` · applies to sales and purchase returns · confidence high

An item code exists and either quantity or numeric `received_qty` is nonpositive. Use item and the normalized type's item reference when populated on purchase receipts, purchase invoices, sales or POS invoices and subcontracting receipts. Delivery notes use item and `dn_detail` when present. Otherwise use item alone. On a match check quantities, check delivery totals where applicable and accumulate the row. For missing unlinked non-delivery items issue a warning and skip those checks.

**Conditions**

- An item code exists and either quantity or numeric `received_qty` is nonpositive.

**Steps**

1. Use item and the normalized type's item reference when populated on purchase receipts, purchase invoices, sales or POS invoices and subcontracting receipts. Delivery notes use item and `dn_detail` when present. Otherwise use item alone.
2. On a match check quantities, check delivery totals where applicable and accumulate the row. For missing unlinked non-delivery items issue a warning and skip those checks.

**Refused when**

- Refuse a missing key for delivery notes or an explicitly linked listed type, identifying the item absent from the original.

**Edge cases**

- Sales documents have no received quantity column, so every coded sales row, including a positive one, takes this path.
- A purchase row with positive quantity and positive received quantity is not matched or quantity checked at all.
- After the warning for an unmatched unlinked row the price ceiling still reads the matched original of the previous row; if no earlier row matched, the value is undefined and validation fails with a program error.

**Evidence** [sales_and_purchase_return.py L256–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L256-L282) `validate_returned_items`; [sales_and_purchase_return.py L27–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L27-L33) `<module>`

---

<a id="e-ctl-trade-104"></a>

### E-CTL-TRADE-104 · Sales return price ceiling

`validation` · trigger `called-by:validate_return` · applies to Delivery Note, Sales Invoice · confidence high

A coded row with nonpositive quantity or `received_qty` matches an original with nonzero `stock_uom_rate`. The type is Delivery Note or Sales Invoice and valuation is not Moving Average. Compare the return rate with the original stock price converted to return units. Round both at row rate precision. Equality and lower prices pass.

**Conditions**

- A coded row with nonpositive quantity or `received_qty` matches an original with nonzero `stock_uom_rate`. The type is Delivery Note or Sales Invoice and valuation is not Moving Average.

**Refused when**

- If the rounded return price exceeds the ceiling, reject the row and identify the original price source.

**Edge cases**

- Point of sale returns are not subject to the ceiling.
- An unmatched unlinked row that only warned is compared with the previous matched row's original price.

**Formula**

Ceiling equals round(`stock_uom_rate` × (`conversion_factor` or one), rate precision).

**Evidence** [sales_and_purchase_return.py L269–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L269-L270) `validate_returned_items`; [sales_and_purchase_return.py L277–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L277-L278) `validate_returned_items`; [sales_and_purchase_return.py L284–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L284-L297) `validate_returned_items`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-105"></a>

### E-CTL-TRADE-105 · Return location

`validation` · trigger `called-by:validate_return` · applies to sales and purchase returns · confidence high

A coded row with nonpositive quantity or `received_qty` that is a stock item needs a row warehouse, whether it matched the original or only raised the missing item warning. Purchase and sales invoices without `update_stock` are exempt. This test does not demand a warehouse for service items.

**Conditions**

- A coded row has nonpositive quantity or `received_qty` and is a stock item. Purchase and sales invoices without `update_stock` are exempt.

**Refused when**

- Refuse an applicable stock row without its warehouse and request that field.

**Evidence** [sales_and_purchase_return.py L251–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L251-L254) `validate_returned_items`; [sales_and_purchase_return.py L269–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L269-L270) `validate_returned_items`; [sales_and_purchase_return.py L277–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L277-L278) `validate_returned_items`; [sales_and_purchase_return.py L299–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L299-L304) `validate_returned_items`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-106"></a>

### E-CTL-TRADE-106 · Evidence of a return

`validation` · trigger `called-by:validate_return` · applies to sales and purchase returns · confidence high

For coded rows with nonpositive quantity or `received_qty`, Purchase Invoice, Purchase Receipt, Subcontracting Receipt, Sales Invoice, POS Invoice and Delivery Note require a negative quantity, `received_qty` or `rejected_qty`. Other types count such rows directly. In the alternative branch a named item counts on purchase invoices and purchase or subcontracting receipts only for negative quantity. On other types any named item reaching that branch counts. After success check delivery bundle components.

**Conditions**

- For coded rows with nonpositive quantity or `received_qty`, the listed purchase, subcontracting, sales, POS and delivery documents require a negative quantity, `received_qty` or `rejected_qty`. Other types count such rows directly.

**Refused when**

- If no row counts, reject the document and request a negative quantity.

**Evidence** [sales_and_purchase_return.py L269–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L269-L269) `validate_returned_items`; [sales_and_purchase_return.py L306–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L306-L333) `validate_returned_items`

---

<a id="e-ctl-trade-107"></a>

### E-CTL-TRADE-107 · Bundle component limit

`validation` · trigger `called-by:validate_returned_items` · applies to Delivery Note · confidence high

Only Delivery Note returns run this check. Consider negative coded rows belonging to enabled product bundles. Skip components absent from the original item index. Cache component definitions per bundle and match packed order rows. Use component quantity times conversion unless a recorded order ratio exists and the recomputed order quantity rounded at packed quantity precision differs from the ordered packed quantity, in which case use that ratio. Multiply by absolute converted bundle units, rounded at `stock_qty` precision only with editable sales stock units. Add to accumulated component units and compare both totals at row stock precision. [E-CTL-TRADE-404](/kb/rules/e-ctl-trade-4/#e-ctl-trade-404) explains how to pair components from split deliveries. Read enabled bundle components by child index. With no supplied stock unit here a populated component unit invokes [E-CTL-TRADE-413](/kb/rules/e-ctl-trade-4/#e-ctl-trade-413), otherwise use one. The remaining amount in the refusal is the pre-addition balance rounded at the return row’s stock precision.

**Conditions**

- Only Delivery Note returns. Consider negative coded rows belonging to enabled product bundles and skip components absent from the original item index.

**Steps**

1. Cache component definitions per bundle and match packed order rows. Use component quantity times conversion unless a recorded order ratio exists and the recomputed order quantity rounded at packed quantity precision differs from the ordered packed quantity, in which case use that ratio.
2. Multiply by absolute converted bundle units, rounded at `stock_qty` precision only with editable sales stock units. Add to accumulated component units and compare both totals at row stock precision.

**Settings**

- Stock Settings.`allow_to_edit_stock_uom_qty_for_sales` controls stored bundle rounding.

**Refused when**

- On excess raise StockOverReturnError with bundle, component and previous remaining quantity in its stock unit.

**Formula**

New component consumption equals previous `stock_qty` plus `bundle_stock_qty` × `component_stock_qty`.

**Evidence** [sales_and_purchase_return.py L336–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L336-L392) `validate_returned_bundle_components`; [sales_and_purchase_return.py L531–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L531-L536) `get_stored_stock_qty`; [packed_item.py L409–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L409-L413) `get_component_stock_qty_per_unit`; [packed_item.py L416–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L416-L426) `get_ordered_qty_per_unit`; [packed_item.py L250–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L250-L267) `get_product_bundle_items`; [packed_item.py L429–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L429-L433) `get_component_conversion_factor`; [sales_and_purchase_return.py L332–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L332-L333) `validate_returned_items`

---

<a id="e-ctl-trade-108"></a>

### E-CTL-TRADE-108 · Quantity columns to check

`validation` · trigger `called-by:validate_returned_items` · applies to sales and purchase returns · confidence high

All matched rows check `stock_qty`. Purchase and subcontracting receipts and purchase invoices updating stock also track the split. Check `received_qty` in the split and `rejected_qty` unless `return_qty_from_rejected_warehouse` is set. For that flag on purchase or subcontracting receipts compare prior `rejected_qty` for every tested column. Otherwise read prior amounts by column.

**Conditions**

- All matched rows check `stock_qty`. Purchase and subcontracting receipts and purchase invoices updating stock also track the split.

**Evidence** [sales_and_purchase_return.py L395–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L395-L415) `validate_quantity`; [sales_and_purchase_return.py L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L36-L36) `<module>`; [sales_and_purchase_return.py L425–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L425-L432) `validate_quantity`

---

<a id="e-ctl-trade-109"></a>

### E-CTL-TRADE-109 · Comparison unit and precision

`calculation` · trigger `called-by:validate_returned_items` · applies to sales and purchase returns · confidence high

A purchase or sales invoice without stock update is billed in its row unit. A Delivery Note checked at item key uses stock units. Use the row factor for a row-billed invoice, one for that delivery item key, otherwise the lesser of factor and one. Default an absent or zero factor to one. Obtain company-currency `stock_qty` precision only with `update_stock` and unit divisor one, otherwise quantity precision.

**Conditions**

- A purchase or sales invoice without stock update is billed in its row unit. A Delivery Note checked at item key uses stock units.

**Formula**

Unit divisor equals `conversion_factor` for row billing, one for delivery totals, or min(`conversion_factor`, 1).

**Evidence** [sales_and_purchase_return.py L413–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L413-L423) `validate_quantity`; [sales_and_purchase_return.py L479–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L479-L490) `get_return_check_uom_factor`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-110"></a>

### E-CTL-TRADE-110 · Normalize return quantities

`calculation` · trigger `called-by:validate_returned_items` · applies to sales and purchase returns · confidence high

Use the chosen prior column with a default of zero. Special handling applies when `return_qty_from_rejected_warehouse` is set. For ordinary stock compare reference stock units to converted quantity, replacing negative conversions with negative counted units. Count absolute conversion, rounded to `stock_qty` precision only for an unlinked Delivery Note with editable sales stock units. For flagged rejection compare original rejected quantity times its factor against each converted current column, using quantity for stock. Otherwise convert each split column on its own side. Divide reference, previous and current units by the same comparison divisor. For current main quantity use a false factor as one. For split and reference products the factor default of one applies only to an absent key. The flagged non-stock column product uses the supplied values directly before numeric conversion.

**Conditions**

- Use the chosen prior column with a default of zero. Special handling applies when `return_qty_from_rejected_warehouse` is set.

**Steps**

1. For ordinary stock compare reference stock units to converted quantity, replacing negative conversions with negative counted units. Count absolute conversion, rounded to `stock_qty` precision only for an unlinked Delivery Note with editable sales stock units.
2. For flagged rejection compare original rejected quantity times its factor against each converted current column, using quantity for stock. Otherwise convert each split column on its own side. Divide reference, previous and current units by the same comparison divisor.

**Settings**

- Stock Settings.`allow_to_edit_stock_uom_qty_for_sales` enables stored rounding.

**Formula**

Comparable amount equals stock units / `uom_factor`.

**Evidence** [sales_and_purchase_return.py L433–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L433-L453) `validate_quantity`; [sales_and_purchase_return.py L523–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L523-L528) `get_counted_stock_qty`; [sales_and_purchase_return.py L531–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L531-L536) `get_stored_stock_qty`

---

<a id="e-ctl-trade-111"></a>

### E-CTL-TRADE-111 · Floor row-unit billing limit

`calculation` · trigger `called-by:validate_returned_items` · applies to sales and purchase returns · confidence high

Only `bills_in_row_uom` uses downward rounding. Scale the reference by ten to the integer precision, round the product to 6 decimal places to suppress noise, floor and divide back. Otherwise round normally to field precision. Deduct prior returns and round the remainder at field precision.

**Conditions**

- Only `bills_in_row_uom` uses downward rounding.

**Formula**

`max_returnable_qty` equals round(`billed_qty` minus `returned_qty`, `field_precision`).

**Evidence** [sales_and_purchase_return.py L454–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L454-L460) `validate_quantity`; [sales_and_purchase_return.py L493–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L493-L496) `round_down`

---

<a id="e-ctl-trade-112"></a>

### E-CTL-TRADE-112 · Return sign

`validation` · trigger `called-by:validate_returned_items` · applies to sales and purchase returns · confidence high

The reference or current comparison quantity is nonzero. A current quantity of zero or less passes this test. Test the sign before testing availability.

**Conditions**

- The reference or current comparison quantity is nonzero.

**Refused when**

- If the current value is positive, reject it and request a negative value for that column.

**Evidence** [sales_and_purchase_return.py L463–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L463-L465) `validate_quantity`

---

<a id="e-ctl-trade-113"></a>

### E-CTL-TRADE-113 · Already exhausted row

`validation` · trigger `called-by:validate_returned_items` · applies to sales and purchase returns · confidence high

The reference or current amount is nonzero, the current amount is nonpositive and both row quantity and `rejected_qty` are zero. Compare rounded prior returns against billed quantity. A zero row with capacity remaining escapes this refusal.

**Conditions**

- The reference or current amount is nonzero, the current amount is nonpositive and both row quantity and `rejected_qty` are zero.

**Refused when**

- If prior returns meet or exceed billing, raise StockOverReturnError and say the item was already returned.

**Evidence** [sales_and_purchase_return.py L410–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L410-L411) `validate_quantity`; [sales_and_purchase_return.py L463–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L463-L464) `validate_quantity`; [sales_and_purchase_return.py L466–469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L466-L469) `validate_quantity`

---

<a id="e-ctl-trade-114"></a>

### E-CTL-TRADE-114 · Cumulative return maximum

`validation` · trigger `called-by:validate_returned_items` · applies to sales and purchase returns · confidence high

The reference or current amount is nonzero and the row passes sign and exhaustion checks. Add absolute current comparison quantity to prior returns, then round at field precision. Equality with billed quantity passes.

**Conditions**

- The reference or current amount is nonzero and the row passes sign and exhaustion checks.

**Refused when**

- When rounded consumption exceeds billing raise StockOverReturnError with row, item and remaining maximum.

**Formula**

Maximum equals round(`billed_qty` minus `returned_qty`, `field_precision`).

**Evidence** [sales_and_purchase_return.py L460–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L460-L464) `validate_quantity`; [sales_and_purchase_return.py L470–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L470-L476) `validate_quantity`

---

<a id="e-ctl-trade-115"></a>

### E-CTL-TRADE-115 · Consume validated quantities

`calculation` · trigger `called-by:validate_returned_items` · applies to sales and purchase returns · confidence high

A validated row consumes its own key. Delivery details with a composite key must first pass and consume the item-wide limit too. Add absolute transaction quantity, absolute converted stock units and absolute received and rejected quantities times factor, defaulting factor to one. Unlinked delivery stock uses stored units. For flagged purchase or subcontracting receipt returns from rejection, move the counted stock share into rejection and count zero accepted stock. Unlinked delivery units are the absolute product rounded only when sales stock quantity editing is enabled. A linked delivery still uses raw conversion for its item-wide check.

**Conditions**

- A validated row consumes its own key. Delivery details with a composite key must first pass and consume the item-wide limit too.

**Formula**

New rejected total equals previous rejection plus absolute `rejected_qty` × factor plus any redirected stock units.

**Evidence** [sales_and_purchase_return.py L499–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L499-L504) `validate_delivery_note_item_qty`; [sales_and_purchase_return.py L507–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L507-L520) `add_returned_row`; [sales_and_purchase_return.py L523–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L523-L528) `get_counted_stock_qty`; [sales_and_purchase_return.py L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L36-L36) `<module>`; [sales_and_purchase_return.py L531–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L531-L536) `get_stored_stock_qty`

---

<a id="e-ctl-trade-116"></a>

### E-CTL-TRADE-116 · Historical return totals

`calculation` · trigger `called-by:validate_returned_items and SubcontractingReceipt.set_remaining_secondary_qty` · applies to sales and purchase returns · confidence high

The system totals what earlier returns already took back. It reads submitted returns (`is_return`) of the same type whose `return_against` is this original, groups their rows by `item_code` and by the link to the original row (`<type>_item` for the types in `ROW_REFERENCE_DOCTYPES`, otherwise `dn_detail`), and sums absolute quantities. Stock quantity is absolute `qty` times `conversion_factor`, except that a `Delivery Note` row without `dn_detail` counts its stored absolute `stock_qty`. For `Purchase Invoice`, `Purchase Receipt` and `Subcontracting Receipt` it also sums absolute `rejected_qty` and `received_qty` times the factor. On the two receipt types a row flagged `return_qty_from_rejected_warehouse` moves its stock quantity into the rejected total and counts zero accepted stock. Each result is stored under the pair of item and link, even when the link is empty.

**Conditions**

- Only submitted return documents of the same type against the same original are read.
- Rejected and received totals are computed only for the three purchase-side types.
- On the subcontracting side the caller uses these totals only for rows that return the last finished goods.

**Edge cases**

- The current document is not excluded by name; only its not-yet-submitted status keeps it out.
- Non-purchase types get no received or rejected totals.

**Formula**

Consumed stock quantity = sum of abs(`qty`) × `conversion_factor`, with the Delivery Note and rejected-warehouse exceptions above.

**Evidence** [sales_and_purchase_return.py L585–622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L585-L622) `get_already_returned_items`; [sales_and_purchase_return.py L580–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L580-L582) `get_return_reference_field`; [sales_and_purchase_return.py L27–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L27-L36) `<module>`; [sales_and_purchase_return.py L630–643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L630-L643) `get_already_returned_items`; [subcontracting_receipt.py L655–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L655-L666) `SubcontractingReceipt.set_remaining_secondary_qty`

---

<a id="e-ctl-trade-117"></a>

### E-CTL-TRADE-117 · Historical component totals

`calculation` · trigger `called-by:validate_returned_items` · applies to Delivery Note · confidence high

Delivery Note history adds a second index by item code. Combine ordinary returned quantities with packed rows belonging to submitted delivery returns for this original. Group packed rows by item, treating absolute packed quantity as both quantity and stock units.

**Conditions**

- Delivery Note history adds a second index by item code.

**Formula**

Item totals equal ordinary totals plus sums of absolute packed quantities.

**Evidence** [sales_and_purchase_return.py L623–628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L623-L628) `get_already_returned_items`; [sales_and_purchase_return.py L646–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L646-L666) `get_returned_packed_items`

---

<a id="e-ctl-trade-118"></a>

### E-CTL-TRADE-118 · Returned quantities by warehouse

`calculation` · trigger `called-by:get_returned_qty_map_for_purchase_flow` · applies to sales and purchase returns · confidence high

Match submitted returns of the type, original and supplier. Restrict purchase and subcontracting receipts to their respective detail links. Create counters for populated accepted and rejection warehouses. Add absolute accepted quantity and stored stock units to the former, absolute rejection and absolute converted rejection to the latter. Also track absolute transaction quantity times factor for each side. Subcontracting receipts omit stored stock units from selection.

**Conditions**

- Match submitted returns of the type, original and supplier. Restrict purchase and subcontracting receipts to their respective detail links.

**Edge cases**

- If both warehouses coincide, both contributions enter one bucket.
- A missing `conversion_factor` is not defaulted to one here, so such a row adds zero stock units to `qty_in_stock_uom`.
- Returns booked in a warehouse other than the original accepted or rejected one get their own bucket, which the mapping in [E-CTL-TRADE-131](/kb/rules/e-ctl-trade-2/#e-ctl-trade-131) does not read.

**Formula**

`qty_in_stock_uom` equals the sum of absolute side quantities times `conversion_factor`.

**Evidence** [sales_and_purchase_return.py L669–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L669-L728) `get_returned_qty_map_for_purchase_flow`

---

<a id="e-ctl-trade-119"></a>

### E-CTL-TRADE-119 · Returned quantities by detail

`calculation` · trigger `called-by:make_return_doc.update_item, api get_invoice_item_returned_qty, is_invoice_returnable` · applies to sales and purchase returns · confidence high

Filter submitted returns by original and detail using `dn_detail` for delivery, otherwise normalized child type. Match supplier for purchase invoices and purchase or subcontracting receipts, customer otherwise. Return the first aggregate row. Sum absolute quantity and its raw conversion, plus absolute `stock_qty` except on subcontracting receipts. Add absolute rejection and its raw conversion for supplier types and absolute `received_stock_qty` for purchase receipts.

**Conditions**

- Filter submitted returns by original and detail using `dn_detail` for delivery, otherwise normalized child type. Match supplier for purchase invoices and purchase or subcontracting receipts, customer otherwise.

**Edge cases**

- With no matching returns the single result row has empty sums.
- The two invoice endpoints pass only sales and POS invoices.

**Formula**

Each converted total sums absolute transaction quantities multiplied by their own `conversion_factor`.

**Evidence** [sales_and_purchase_return.py L731–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L731-L739) `get_returned_qty_map_for_row`; [sales_and_purchase_return.py L740–745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L740-L745) `get_returned_qty_map_for_row.sum_in_stock_uom`; [sales_and_purchase_return.py L747–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L747-L781) `get_returned_qty_map_for_row`; [sales_and_purchase_return.py L1924–1925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1924-L1925) `get_invoice_item_returned_qty`; [sales_and_purchase_return.py L1942–1943](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1942-L1943) `is_invoice_returnable`

---

<a id="e-ctl-trade-120"></a>

### E-CTL-TRADE-120 · Remaining quantity in a usable unit

`calculation` · trigger `called-by:make_return_doc.update_item` · applies to sales and purchase returns · confidence high

For each requested field compute stock units remaining. An absent unit or the stock unit always fits. For another unit, divide remaining units by factor defaulting to one and round at quantity precision. Reject a fractional fit for whole-number units and require the reconverted result to match at `stock_qty` precision. If any field fails, switch the entire row to stock units. Negate remaining units divided by the resulting factor and rounded at each destination field's precision. The balance calculation defaults the source field to quantity. Neither it nor assignment clamps negative remainders. The switch itself divides prices by the original factor without a zero guard.

**Conditions**

- For each requested field compute stock units remaining. An absent unit or the stock unit always fits.

**Steps**

1. For another unit, divide remaining units by factor defaulting to one and round at quantity precision. Reject a fractional fit for whole-number units and require the reconverted result to match at `stock_qty` precision.
2. If any field fails, switch the entire row to stock units. Negate remaining units divided by the resulting factor and rounded at each destination field's precision.

**Settings**

- UOM.`must_be_whole_number` prevents fractional fits.

**Formula**

Remaining stock equals original field × (`conversion_factor` or one) minus previously converted returns.

**Evidence** [sales_and_purchase_return.py L784–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L784-L787) `get_stock_qty_left_to_return`; [sales_and_purchase_return.py L790–797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L790-L797) `set_qty_left_to_return`; [sales_and_purchase_return.py L800–812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L800-L812) `fits_in_uom`; [sales_and_purchase_return.py L815–825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L815-L825) `map_in_stock_uom`

---
