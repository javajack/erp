---
title: "E-CTL-STOCK: rules 001 to 120"
description: "Rule catalogue for Stock and subcontracting controllers, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Stock and subcontracting controllers](/kb/inventory/e-ctl-stock/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-stock-001"></a>

### E-CTL-STOCK-001 · Secondary output exemption

`validation` · trigger `called-by:StockController.validate_inspection` · applies to Stock Entry, Subcontracting Receipt · confidence high

A row is exempt from inspection as a secondary output only when it carries a secondary item type (`secondary_item_type`) or a `valuation_type`. A marked row on a Subcontracting Receipt is always exempt. A marked row on a Stock Entry is exempt only when the purpose is Manufacture, Repack or Disassemble. Rows on every other document type, and unmarked rows, get no exemption. The inspection check skips an exempt row even when the Item itself or the Stock Entry purpose would otherwise require an inspection.

**Conditions**

- The row has a secondary category (`secondary_item_type`) or valuation method (`valuation_type`).

**Evidence** [stock_controller.py L91–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L91-L99) `is_inspection_exempt_secondary_row`; [stock_controller.py L88–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L88-L88) `<module>`; [stock_controller.py L2091–2104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2091-L2104) `StockController.validate_inspection`

---

<a id="e-ctl-stock-002"></a>

### E-CTL-STOCK-002 · Inspection direction by purpose

`validation` · trigger `called-by:StockController.validate_inspection, client` · applies to Stock Entry · confidence high

For a Stock Entry row, a secondary row (one with `secondary_item_type` or `valuation_type`) never requires inspection when the purpose is Manufacture, Repack or Disassemble. Otherwise Manufacture requires inspection only on the finished item row (`is_finished_item`). Material Receipt, Repack, Receive from Customer and Subcontracting Return require it when the row has a target warehouse. Material Issue, Material Transfer, Material Transfer for Manufacture, Send to Subcontractor, Subcontracting Delivery and Disassemble require it when the row has a source warehouse that differs from the target warehouse. All other purposes require none. The browser form applies the same purpose lists and the same row test.

**Conditions**

- The caller tests a row of a Stock Entry.

**Evidence** [stock_controller.py L102–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L102-L112) `stock_entry_row_requires_inspection`; [stock_controller.py L65–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L65-L70) `<module>`; [stock_controller.py L78–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L78-L88) `<module>`; [transaction.js L7–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L7-L39) `<module>`

---

<a id="e-ctl-stock-003"></a>

### E-CTL-STOCK-003 · Stock validation order

`automation` · trigger `validate` · applies to Sales Invoice, POS Invoice, Delivery Note, Sales Order, Quotation, Purchase Invoice, Purchase Receipt, Purchase Order, Supplier Quotation, Request for Quotation, Material Request · confidence high

Saving or submitting a selling or buying document runs the inherited accounts validation and then, in this order: the duplicate bundle check (drafts only), the quality inspection check (non-returns only), the bundle warehouse check, the serial and batch check, serial text cleaning, the customer provided item check, the conversion factor reset, the stock unit rate calculation, the internal transfer check and the mandatory inventory dimension check. The conversion factor is reset before the stock unit rate divides by it. Stock Entry, Stock Reconciliation, Subcontracting Order, Subcontracting Receipt, Subcontracting Inward Order and Asset Capitalization do not run this sequence: they override validation without calling it and call only the individual checks they need.

**Conditions**

- The document type inherits this validation through the selling or buying controller.
- Duplicate bundle checks run only when `docstatus` is 0 and inspection runs only when `is_return` is falsy.

**Steps**

1. In draft, check bundles separately in items, packed items and supplied items.
2. Run inspection unless returning goods. Check bundle warehouses and serialized batches, then clean serial values.
3. Validate customer supplied goods, reset conversion and set stock unit rates. Validate internal transfer and finally required inventory dimensions.

**Evidence** [stock_controller.py L141–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L159) `StockController.validate`; [subcontracting_controller.py L81–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L93) `SubcontractingController.validate`; [stock_entry.py L367–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L367-L445) `StockEntry.validate`; [stock_reconciliation.py L80–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L80-L116) `StockReconciliation.validate`; [asset_capitalization.py L92–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L92-L108) `AssetCapitalization.validate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-004"></a>

### E-CTL-STOCK-004 · Bundle company ownership

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice, Delivery Note, Sales Order, Quotation, Purchase Invoice, Purchase Receipt, Purchase Order, Supplier Quotation, Request for Quotation, Material Request, Stock Entry · confidence high

For each row in the main item table, the controller looks up the bundle named in `serial_and_batch_bundle` and in `rejected_serial_and_batch_bundle`, reusing a lookup for a bundle it has already read in this pass. When a found bundle belongs to a company other than the voucher company, saving is refused. A link whose record does not exist causes no refusal here. Packed and supplied rows are not examined. Selling and buying documents run this from the shared validation, and Stock Entry calls it from its own validation.

**Conditions**

- A normal or rejected item bundle is set and its record exists.

**Refused when**

- When either company differs, refuse and identify the row, companies and bundle.

**Evidence** [stock_controller.py L165–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L165-L190) `StockController.validate_warehouse_of_sabb`; [stock_entry.py L367–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L367-L445) `StockEntry.validate`

---

<a id="e-ctl-stock-005"></a>

### E-CTL-STOCK-005 · Outgoing warehouse agreement

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice, Delivery Note, Sales Order, Quotation, Purchase Invoice, Purchase Receipt, Purchase Order, Supplier Quotation, Request for Quotation, Material Request, Stock Entry · confidence high

For each main item row with a main bundle whose direction is Outward, the bundle warehouse must equal the row warehouse, or the source warehouse (`s_warehouse`) when the row has no `warehouse`. The check is skipped for internal transfers. An internal transfer is a Sales Invoice, Delivery Note or Sales Order with `is_internal_customer`, or a Purchase Invoice, Purchase Receipt or Purchase Order with `is_internal_supplier`, whose `represents_company` equals the voucher company; no other document type counts. The rejected bundle is not compared.

**Conditions**

- The main bundle resolves, the transfer is not internal and the bundle direction is Outward.

**Refused when**

- If the warehouses differ, stop and identify both warehouses, row and bundle.

**Evidence** [stock_controller.py L192–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L192-L205) `StockController.validate_warehouse_of_sabb`; [stock_controller.py L165–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L165-L172) `StockController.validate_warehouse_of_sabb`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

---

<a id="e-ctl-stock-006"></a>

### E-CTL-STOCK-006 · Recheck replacement serials

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice, Delivery Note, Sales Order, Quotation, Purchase Invoice, Purchase Receipt, Purchase Order, Supplier Quotation, Request for Quotation, Material Request, Stock Entry · confidence high

Find the first previous row with the current index. If it exists and its bundle differs, ask the new bundle to validate serial status. Skip that check on unchanged or unmatched rows. Read nonempty serial identifiers from the new bundle entries and query those Serial No names whose warehouse differs from the bundle warehouse. There is no separate status predicate.

**Conditions**

- A main outward bundle exists on a noninternal transaction other than Stock Reconciliation. It tracks serials and the saved snapshot has items.

**Refused when**

- If that query returns names, stop and list the serials unavailable for issue.

**Evidence** [stock_controller.py L192–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L192-L199) `StockController.validate_warehouse_of_sabb`; [stock_controller.py L207–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L207-L214) `StockController.validate_warehouse_of_sabb`; [serial_and_batch_bundle.py L169–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L169-L186) `SerialandBatchBundle.validate_serial_no_status`

---

<a id="e-ctl-stock-007"></a>

### E-CTL-STOCK-007 · Normalize identical units

`defaulting` · trigger `validate` · applies to Sales Invoice, POS Invoice, Delivery Note, Sales Order, Quotation, Purchase Invoice, Purchase Receipt, Purchase Order, Supplier Quotation, Request for Quotation, Material Request · confidence high

For every main item row whose transaction unit equals its stock unit, a `conversion_factor` other than 1.0 (including a missing one) is overwritten with 1.0 and a non-blocking alert names the item and the units. Rows with differing units, rows already at 1.0 and packed or supplied rows are left unchanged. This runs from the shared selling and buying validation, not from Stock Entry or Stock Reconciliation validation.

**Conditions**

- The transaction and stock units match and the conversion factor differs from 1.0.

**Evidence** [stock_controller.py L216–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L216-L228) `StockController.reset_conversion_factor`; [stock_controller.py L155–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L155-L157) `StockController.validate`

---

<a id="e-ctl-stock-008"></a>

### E-CTL-STOCK-008 · Warn about unapproved zero rates

`validation` · trigger `on_update` · applies to Purchase Invoice, Sales Invoice, Delivery Note, Purchase Receipt, Stock Entry, Stock Reconciliation · confidence high

After every save or submit of a Purchase Invoice, Sales Invoice, Delivery Note, Purchase Receipt, Stock Entry or Stock Reconciliation, each main item row that qualifies raises an orange, non-blocking warning naming the row, the item and the zero valuation option. A row qualifies when it has no `allow_zero_valuation_rate` permission (the value equals 0), the cached Item is a stock item, and either `valuation_rate` equals 0 or `incoming_rate` equals 0 while the document updates stock. `update_stock` is read with a default of 1, so documents without that field count as updating stock, while an invoice with it off is still warned on a zero `valuation_rate`. A missing rate is not equal to zero, and a row type without the permission field is never warned.

**Conditions**

- The item is stocked and `allow_zero_valuation_rate` equals 0. Either valuation is zero or incoming rate is zero with `update_stock` enabled (default 1).

**Evidence** [stock_controller.py L230–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L230-L255) `StockController.check_zero_rate`; [stock_controller.py L161–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L161-L163) `StockController.on_update`

---

<a id="e-ctl-stock-009"></a>

### E-CTL-STOCK-009 · Item master membership

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Stock Reconciliation validation, except for adjustment entries, collects the item codes of all rows, fetches the Item records with those names in one query and refuses the document when any collected code has no record. A document with no rows passes.

**Conditions**

- The document has item rows.
- The reconciliation is not an adjustment entry, which returns before this check.

**Refused when**

- If any codes are missing, reject the operation and list the unknown items.

**Evidence** [stock_controller.py L257–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L257-L267) `StockController.validate_items_exist`; [stock_reconciliation.py L80–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L80-L86) `StockReconciliation.validate`

---

<a id="e-ctl-stock-010"></a>

### E-CTL-STOCK-010 · Previously posted bundle

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice, Delivery Note, Sales Order, Quotation, Purchase Invoice, Purchase Receipt, Purchase Order, Supplier Quotation, Request for Quotation, Material Request, Stock Entry, Stock Reconciliation · confidence high

The check gathers the main and rejected bundle links of every row in one child table and searches the Stock Ledger Entries with `docstatus` 1 for any of them, stopping at the first match in no defined order. A match refuses the document. The search does not filter on the ledger cancellation flag or on the voucher, so ledger rows of a cancelled voucher that still carry the bundle also block reuse. The same bundle appearing twice within the table causes no refusal. Selling and buying documents check the item, packed item and supplied item tables while in draft; Stock Entry and Stock Reconciliation validation check their item table.

**Conditions**

- The table has at least one main or rejected bundle link.
- In the shared validation the document `docstatus` is 0.

**Refused when**

- If a match exists, reject reuse and identify the bundle and existing voucher type and number.

**Porting notes**

- The lookup does not lock out another draft using the same bundle.

**Evidence** [stock_controller.py L269–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L269-L300) `StockController.validate_duplicate_serial_and_batch_bundle`; [stock_controller.py L144–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L144-L146) `StockController.validate`; [stock_entry.py L367–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L367-L445) `StockEntry.validate`; [stock_reconciliation.py L80–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L80-L116) `StockReconciliation.validate`

---

<a id="e-ctl-stock-011"></a>

### E-CTL-STOCK-011 · Merge item accounts

`defaulting` · trigger `called-by:StockController.get_item_wise_inventory_account_map` · applies to Stock transactions · confidence high

The controller builds one item to inventory account map from the `items`, `packed_items`, `supplied_items` and `stock_items` tables, in that order, skipping empty tables. Each table is resolved for the voucher company as described in [E-CTL-STOCK-184](/kb/rules/e-ctl-stock-2/#e-ctl-stock-184), and a later table overwrites an earlier entry for the same key. An item with no account at any level is absent from the map, and no rows at all yield an empty map.

**Conditions**

- A transaction table is populated.

**Evidence** [stock_controller.py L302–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L302-L311) `StockController.get_item_wise_inventory_account_map`

---

<a id="e-ctl-stock-012"></a>

### E-CTL-STOCK-012 · First active posting time

`data-model` · trigger `called-by:StockController.first_sle_creation` · applies to Stock transactions · confidence high

The controller returns the creation timestamp of the oldest Stock Ledger Entry, ordered by creation and not by posting date, among the uncancelled entries with this voucher type and number. It returns nothing when the voucher has posted no uncancelled ledger entry. Stock Entry and Subcontracting Receipt pass this value into their rate lookups so that a rate is read as of the voucher own first posting.

**Conditions**

- The ledger matches the voucher number and type and is not marked cancelled.

**Evidence** [stock_controller.py L318–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L318-L325) `StockController.first_sle_creation`; [stock_entry.py L2432–2432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2432-L2432) `StockEntry.get_row_valuation_rate`

---

<a id="e-ctl-stock-013"></a>

### E-CTL-STOCK-013 · Resolve an item account

`defaulting` · trigger `called-by:StockController.get_inventory_account_dict` · applies to Stock transactions · confidence high

Use the raw material code if available, otherwise the item code, to fetch the inventory account record from the supplied map. The missing account switch cannot suppress failure in this mode. The company switch defaults off. The item accounting map was built from the voucher own item tables, so the lookup ignores any warehouse field the caller asked for.

**Conditions**

- Company item accounting is enabled.

**Settings**

- Company `enable_item_wise_inventory_account` selects item resolution.

**Refused when**

- If the map has no usable record, require an inventory default on the item, group or brand.

**Evidence** [stock_controller.py L327–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L349) `StockController.get_inventory_account_dict`; [stock_controller.py L314–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L314-L315) `StockController.use_item_inventory_account`; [company.json L1014–1018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1014-L1018) `<module>`

---

<a id="e-ctl-stock-014"></a>

### E-CTL-STOCK-014 · Resolve a warehouse account

`defaulting` · trigger `called-by:StockController.get_inventory_account_dict` · applies to Stock transactions · confidence high

Look up the field on the row first and then on the parent. With no warehouse return an empty record. On a map miss, only when `raise_error` is true (the default), resolve the cached warehouse account and its currency and store both in the map. Otherwise return the lookup result. On resolution use the warehouse account, then for a child warehouse the first nonblank account among same-company enclosing tree nodes ordered by descending left boundary. Next try the company inventory default and finally the sole non-group Stock account of the company if exactly one exists.

**Conditions**

- Company item accounting is off. The warehouse field defaults to `warehouse`.

**Settings**

- Company `enable_item_wise_inventory_account` bypasses warehouse resolution when enabled.

**Refused when**

- When resolution is enabled and fails for a non-group warehouse with company, require a warehouse or company inventory account.

**Evidence** [stock_controller.py L327–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L335) `StockController.get_inventory_account_dict`; [stock_controller.py L351–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L351-L368) `StockController.get_inventory_account_dict`; [stock_controller.py L314–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L314-L315) `StockController.use_item_inventory_account`; [__init__.py L67–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L104) `get_warehouse_account`; [__init__.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L107-L108) `get_company_default_inventory_account`; [__init__.py L111–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L111-L114) `get_company_stock_accounts`

---

<a id="e-ctl-stock-015"></a>

### E-CTL-STOCK-015 · Choose inventory account map

`defaulting` · trigger `called-by:StockController.get_inventory_account_map` · applies to Stock transactions · confidence high

The cached company choice selects the transaction's item map. With the choice off, request a warehouse account map for the company. Reuse a populated company warehouse map outside tests. Otherwise read company warehouses in left then right tree order, prefetch non-group Stock accounts per company needing them and resolve blanks without raising. With a populated working map use only the mapped direct parent for inheritance, otherwise search ancestors as in [E-CTL-STOCK-014](/kb/rules/e-ctl-stock-1/#e-ctl-stock-014). Cache only resolved rows with account currency.

**Conditions**

- Item accounting applies when the company switch is on. Otherwise warehouse accounting applies.

**Settings**

- Company `enable_item_wise_inventory_account` selects item accounting.

**Evidence** [stock_controller.py L370–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L370-L374) `StockController.get_inventory_account_map`; [stock_controller.py L314–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L314-L315) `StockController.use_item_inventory_account`; [__init__.py L19–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L19-L64) `get_warehouse_account_map`; [__init__.py L67–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L96) `get_warehouse_account`; [__init__.py L111–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L111-L114) `get_company_stock_accounts`

---

<a id="e-ctl-stock-016"></a>

### E-CTL-STOCK-016 · Cancel stock accounting

`posting` · trigger `on_cancel` · applies to Delivery Note, Purchase Receipt, Stock Entry, Stock Reconciliation, Subcontracting Receipt · confidence high

Whenever the general stock posting routine runs on a voucher with `docstatus` 2, it first requests reversal of the general ledger entries of that voucher type and number. The request is made before any accounting setting is read, so it happens even when perpetual inventory is off. The reversal behaviour is described in [E-CTL-STOCK-385](/kb/rules/e-ctl-stock-4/#e-ctl-stock-385). Sales Invoice, Purchase Invoice and Asset Capitalization replace this posting routine with their own.

**Conditions**

- The voucher has cancelled status.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Original credit roles | Original debit roles | Existing voucher postings | Delegate reversal to `make_reverse_gl_entries`.  |

**Evidence** [stock_controller.py L376–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L379) `StockController.make_gl_entries`; [general_ledger.py L728–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L735) `make_reverse_gl_entries`; [asset_capitalization.py L465–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L465-L475) `AssetCapitalization.make_gl_entries`

---

<a id="e-ctl-stock-017"></a>

### E-CTL-STOCK-017 · Gate stock accounting

`posting` · trigger `on_submit, on_cancel, called-by:repost and landed cost processing` · applies to Delivery Note, Purchase Receipt, Stock Entry, Stock Reconciliation, Subcontracting Receipt · confidence medium

Build an inventory account map only for stock or packed items with perpetual inventory enabled. Otherwise use an empty map. When eligible, use nonempty caller entries or generate them with that map, passing the landed cost flag only for Purchase Receipt. Forward the repost flag to general ledger posting. Skip new postings in every other case. Identify stock items by querying distinct main row codes against stocked Item names, with no candidates yielding an empty list. Both repost and landed cost choices default off. Perpetual inventory defaults on and provisional accounting defaults off. Cache the perpetual flag per company, treating an empty value as disabled. Without a company use the default company or the test company during tests.

**Conditions**

- Posting requires submitted status and at least one of inventory map eligibility, provisional accounting or a fixed asset row.

**Settings**

- Company `enable_provisional_accounting_for_non_stock_items` permits posting independently of stock.
- The company's perpetual inventory switch controls map eligibility.

**Edge cases**

- The default stock entry generator rebuilds the account map whenever it receives an empty one. So with `enable_provisional_accounting_for_non_stock_items` on (or a fixed asset row) and perpetual inventory off, a voucher that uses the default generator still has its stock ledger values turned into general ledger entries.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Supplied or generated debit accounts | Supplied or generated credit accounts | Amounts and currencies of the supplied or generated rows | See E-CTL-STOCK-016. |

**Evidence** [stock_controller.py L380–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L380-L403) `StockController.make_gl_entries`; [stock_controller.py L376–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L376) `StockController.make_gl_entries`; [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `AccountsController.get_stock_items`; [company.json L494–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L494-L497) `<module>`; [company.json L795–798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L795-L798) `<module>`; [__init__.py L79–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L79-L91) `is_perpetual_inventory_enabled`; [stock_controller.py L1014–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1014-L1015) `StockController.get_gl_entries`

---

<a id="e-ctl-stock-018"></a>

### E-CTL-STOCK-018 · Serial batch membership

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice, Delivery Note, Sales Order, Quotation, Purchase Invoice, Purchase Receipt, Purchase Order, Supplier Quotation, Request for Quotation, Material Request, Stock Entry · confidence high

Fetch Serial No records for the parsed serials. Compare the batch only on records with a warehouse. A missing serial record or warehouse does not trigger this comparison.

**Conditions**

- An item or current packed row has both serial and batch values.

**Refused when**

- If a warehoused serial has a different batch, reject the row and identify the serial and requested batch.

**Evidence** [stock_controller.py L405–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L405-L428) `StockController.validate_serialized_batch`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-019"></a>

### E-CTL-STOCK-019 · Batch check eligibility

`validation` · trigger `called-by:StockController.validate_serialized_batch, SellingController.make_packed_item_bundles` · applies to Stock transactions · confidence high

Consolidated documents skip batch usability checking. Other Sales Invoices and Purchase Invoices require stock updating to qualify. Other unconsolidated document types qualify regardless of that flag.

**Conditions**

- The document must be unconsolidated, and Sales Invoice and Purchase Invoice must update stock.

**Evidence** [stock_controller.py L447–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L447-L454) `StockController.is_batch_check_needed`; [selling_controller.py L520–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L520-L523) `SellingController.make_packed_item_bundles`

---

<a id="e-ctl-stock-020"></a>

### E-CTL-STOCK-020 · Batch checks on transaction rows

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice, Delivery Note, Sales Order, Quotation, Purchase Invoice, Purchase Receipt, Purchase Order, Supplier Quotation, Request for Quotation, Material Request, Stock Entry · confidence high

On documents that need batch checks ([E-CTL-STOCK-019](/kb/rules/e-ctl-stock-1/#e-ctl-stock-019)), each item row and current packed row with a positive `qty` and a `batch_no` has its Batch expiry date and disabled flag read from the cached record and checked ([E-CTL-STOCK-021](/kb/rules/e-ctl-stock-1/#e-ctl-stock-021)). This direct check does not look at the movement direction or at whether the document is a return, so an inward row with an expired or disabled batch is refused too. For a Stock Entry with purpose Material Issue or Material Transfer the expiry date is not passed, so only a disabled batch is refused. After the rows, the outward bundle batches are checked ([E-CTL-STOCK-022](/kb/rules/e-ctl-stock-1/#e-ctl-stock-022)) with expiry checking off for those same two purposes.

**Conditions**

- The document is not consolidated and Sales Invoice and Purchase Invoice must update stock. Direct checks require a positive quantity, batch, posting date and status below 2.

**Edge cases**

- A document with no `posting_date`, or with `docstatus` 2, skips the direct row check.

**Evidence** [stock_controller.py L408–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L408-L414) `StockController.validate_serialized_batch`; [stock_controller.py L430–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L430-L445) `StockController.validate_serialized_batch`; [stock_controller.py L447–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L447-L454) `StockController.is_batch_check_needed`

**Tests cited** `TestBatch.test_expired_batch_of_serial_item_can_be_transferred`, `TestBatch.test_disabled_batch_cannot_be_issued`, `TestDeliveryNote.test_packed_row_on_batch_fields_rejects_an_expired_batch`

---

<a id="e-ctl-stock-021"></a>

### E-CTL-STOCK-021 · Disabled and expired stock

`validation` · trigger `called-by:StockController.validate_batch_is_usable` · applies to Stock transactions · confidence high

Check disabling first. Compare the expiry date, when supplied, strictly against the posting date using date values. Expiry on the posting day passes.

**Conditions**

- The controller receives a batch and its disabled state, optionally with expiry.

**Refused when**

- A disabled batch stops processing with the row and linked batch.
- An expiry earlier than posting stops processing with an expired batch error identifying the row and batch.

**Evidence** [stock_controller.py L456–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L456-L468) `StockController.validate_batch_is_usable`

**Tests cited** `TestBatch.test_expired_batch_in_bundle_cannot_be_delivered`, `TestBatch.test_disabled_batch_cannot_be_delivered`

---

<a id="e-ctl-stock-022"></a>

### E-CTL-STOCK-022 · Outward bundle screening

`validation` · trigger `called-by:StockController.validate_serialized_batch, SellingController.make_packed_item_bundles, SubcontractingReceipt.validate_consumed_batches` · applies to Sales Invoice, POS Invoice, Delivery Note, Sales Order, Quotation, Purchase Invoice, Purchase Receipt, Purchase Order, Supplier Quotation, Request for Quotation, Material Request, Stock Entry, Subcontracting Receipt · confidence high

The check is skipped for returns, documents without a posting date and cancelled documents. It takes the caller rows, or the item and packed item rows together, and keeps those with a main bundle and a positive value in the chosen quantity field (`qty` by default); when several rows name one bundle, the last row number is reported. One query returns the batches of those bundles that are unusable (outward bundles only, see [E-CTL-STOCK-187](/kb/rules/e-ctl-stock-2/#e-ctl-stock-187) and [E-CTL-STOCK-188](/kb/rules/e-ctl-stock-2/#e-ctl-stock-188)), and each is refused through [E-CTL-STOCK-021](/kb/rules/e-ctl-stock-1/#e-ctl-stock-021). With expiry checking off only disabled batches are refused. Packed row bundles that submission creates for Product Bundles are checked again with these rows, and a Subcontracting Receipt checks its supplied rows at submit by `consumed_qty` with expiry checking off.

**Conditions**

- The document is not a return, has a posting date and is not cancelled. A row has a main bundle and a positive value in the selected quantity field, defaulting to `qty`.

**Evidence** [stock_controller.py L470–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L470-L492) `StockController.validate_outward_bundle_batches`; [selling_controller.py L520–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L520-L523) `SellingController.make_packed_item_bundles`; [subcontracting_receipt.py L325–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L325-L327) `SubcontractingReceipt.validate_consumed_batches`; [stock_controller.py L3773–3777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3773-L3777) `unusable_batch_condition`

---

<a id="e-ctl-stock-023"></a>

### E-CTL-STOCK-023 · Clean serial text

`defaulting` · trigger `validate` · applies to Sales Invoice, POS Invoice, Delivery Note, Sales Order, Quotation, Purchase Invoice, Purchase Receipt, Purchase Order, Supplier Quotation, Request for Quotation, Material Request, Stock Entry, Stock Reconciliation · confidence high

Replace that text with the result of the serial string cleaner. Leave missing fields and empty values alone. Split text at commas and newlines, trim and discard empty tokens and rejoin with newlines. The parser accepts lists unchanged.

**Conditions**

- An item or packed item has nonempty serial text.

**Edge cases**

- The cleaning runs after the serial and batch membership check in the shared validation. Text made only of separators becomes empty.

**Evidence** [stock_controller.py L494–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L494-L505) `StockController.clean_serial_nos`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [serial_no.py L181–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L181-L186) `clean_serial_no_string`; [stock_reconciliation.py L80–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L80-L116) `StockReconciliation.validate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-024"></a>

### E-CTL-STOCK-024 · Prepare legacy bundle conversion

`automation` · trigger `on_submit, called-by:landed cost revaluation, called-by:make_serial_and_batch_bundles_for_preview` · applies to Delivery Note, Sales Invoice, POS Invoice, Purchase Receipt, Purchase Invoice, Subcontracting Receipt, Stock Entry, Stock Reconciliation, Asset Capitalization · confidence high

This routine converts serial and batch values typed on rows into bundles. It does nothing on an update after submit, or during tests with the `use_serial_and_batch_fields` flag set. It works on the item table by default and always on stock items for Asset Capitalization, indexes parent rows when working on packed items, and, when automatic outward picking applies ([E-CTL-STOCK-031](/kb/rules/e-ctl-stock-1/#e-ctl-stock-031)), first collects the serials and batches the rows already use. Only rows whose raw material code, or item code, is a serial or batch item are handled. Outside landed cost processing, a row that has both a main bundle and a serial or batch value is first compared with that bundle ([E-CTL-STOCK-048](/kb/rules/e-ctl-stock-1/#e-ctl-stock-048)). It runs at submission of stock documents (for Sales and Purchase Invoices only when stock is updated), during landed cost revaluation of receipts and during the stock ledger preview.

**Conditions**

- Skip post-submission updates and tests with the serial and batch field flag set. Only rows with a tracked raw material or item code qualify.

**Steps**

1. Skip post-submission updates and tests with the direct field override.
2. Choose the working table and resolve packed parents.
3. Preload prior picks for automatic selection and check existing tracked bundles unless landed cost handling suppresses the comparison.

**Evidence** [stock_controller.py L507–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L507-L541) `StockController.make_bundle_using_old_serial_batch_fields`; [sales_invoice.py L586–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L592) `SalesInvoice.on_submit`; [landed_cost_voucher.py L543–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L543-L545) `LandedCostVoucher.update_landed_cost`; [stock_controller.py L3011–3016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3011-L3016) `make_serial_and_batch_bundles_for_preview`

---

<a id="e-ctl-stock-025"></a>

### E-CTL-STOCK-025 · Enable legacy fields and initialize bundle

`defaulting` · trigger `called-by:StockController.make_bundle_using_old_serial_batch_fields` · applies to Delivery Note, Sales Invoice, POS Invoice, Purchase Receipt, Purchase Invoice, Subcontracting Receipt, Stock Entry, Stock Reconciliation, Asset Capitalization · confidence high

Enable legacy fields when data exists. Only if both bundle links are empty, prepare the raw material code before ordinary code, combined posting timestamp, voucher identity, row name, company and field flag. Initialize rejection from rejected warehouse presence and suppress submission unless processing landed costs. Parse date and time strings, taking the time of day from a duration added to the minimum datetime. Combine them without a missing-time default.

**Conditions**

- The item is tracked. Serial, batch or rejected serial data exists, or automatic outward picking is active for a positive quantity row already using legacy fields.

**Evidence** [stock_controller.py L531–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L531-L566) `StockController.make_bundle_using_old_serial_batch_fields`; [serial_and_batch_bundle.py L2958–2961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2958-L2961) `combine_datetime`; [utils.py L919–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L919-L931) `get_combine_datetime`

---

<a id="e-ctl-stock-026"></a>

### E-CTL-STOCK-026 · Create transfer or ordinary bundles

`automation` · trigger `called-by:StockController.make_bundle_using_old_serial_batch_fields` · applies to Delivery Note, Sales Invoice, POS Invoice, Purchase Receipt, Purchase Invoice, Subcontracting Receipt, Stock Entry, Stock Reconciliation, Asset Capitalization · confidence high

For an eligible tracked row using direct fields with neither link, prefer the raw material code to the ordinary item. Include combined posting time, company, voucher type and number, detail, direct field and landed cost flags. Initialize rejection from the rejected warehouse, then set it according to the branch. Suppress submission unless processing landed costs. For a nonreturn internal transfer with a source use only an outward bundle there, with stock quantity or row quantity. Otherwise route nonzero ordinary, consumed or stock quantity through picking and independently create a rejected bundle for nonzero converted rejection.

**Conditions**

- Legacy fields are enabled and neither bundle exists.
- Apply the table, action, tracking and direct field eligibility checks in [E-CTL-STOCK-024](/kb/rules/e-ctl-stock-1/#e-ctl-stock-024) and [E-CTL-STOCK-025](/kb/rules/e-ctl-stock-1/#e-ctl-stock-025) first. Landed cost processing defaults off.

**Steps**

1. Handle an internal source transfer first and finish that row immediately.
2. For remaining eligible rows create the ordinary bundle when an ordinary, consumed or stock quantity exists.
3. Independently create the rejected bundle for nonzero rejected stock.

**Evidence** [stock_controller.py L552–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L552-L582) `StockController.make_bundle_using_old_serial_batch_fields`; [stock_controller.py L507–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L507-L551) `StockController.make_bundle_using_old_serial_batch_fields`; [serial_batch_bundle.py L1328–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1328-L1380) `SerialBatchCreation.make_serial_and_batch_bundle`; [stock_controller.py L902–932](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L902-L932) `StockController.update_bundle_details`; [stock_controller.py L790–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L790-L795) `StockController.get_rejected_stock_qty`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-stock-027"></a>

### E-CTL-STOCK-027 · Collect occupied serials

`data-model` · trigger `called-by:StockController.make_bundle_using_old_serial_batch_fields, SellingController.make_packed_item_bundles` · applies to Stock transactions · confidence high

Group parsed serials under raw material code or item code. Only when text is absent, map the main bundle to that code and append all populated serials on its entries. The last mapping wins for repeated bundles and the lists retain duplicates.

**Conditions**

- Scan items and current packed rows.

**Evidence** [stock_controller.py L584–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L584-L604) `StockController.get_serial_nos_used_in_rows`; [selling_controller.py L513–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L513-L514) `SellingController.make_packed_item_bundles`

---

<a id="e-ctl-stock-028"></a>

### E-CTL-STOCK-028 · Collect prior batch usage

`calculation` · trigger `called-by:StockController.get_batches_used_in_rows` · applies to Stock transactions · confidence high

Prefer bundle entries with a batch. For unbundled rows use packed quantity for Packed Item and stock quantity elsewhere, rounded at Serial and Batch Entry quantity precision and negated. Combine both sources through the picked batch accumulator. Retain each bundled entry’s signed quantity and warehouse. Use the row warehouse for direct entries. Sum by batch and warehouse together from zero.

**Conditions**

- An item or current packed row has a main bundle or explicit batch.

**Formula**

Per batch and warehouse add signed bundle quantities and subtract each direct quantity rounded at entry precision.

**Evidence** [stock_controller.py L606–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L606-L629) `StockController.get_batches_used_in_rows`; [stock_controller.py L3780–3787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3780-L3787) `add_picked_batches`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-stock-029"></a>

### E-CTL-STOCK-029 · Ignore stale packing rows

`data-model` · trigger `called-by:StockController.get_current_packed_rows` · applies to Stock transactions · confidence high

Keep packed rows only where the combination of parent detail name and parent item matches a current item name and code. Return an empty list when no pairs match.

**Conditions**

- Both parent detail name and parent item code must still match a main row.

**Evidence** [stock_controller.py L631–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L631-L638) `StockController.get_current_packed_rows`

---

<a id="e-ctl-stock-030"></a>

### E-CTL-STOCK-030 · Avoid repeated automatic picks

`automation` · trigger `called-by:StockController.create_auto_picked_bundle` · applies to Stock transactions · confidence medium

Otherwise create the bundle directly without updating usage. For automatic selection, supply a copy of occupied serials for this item and the shared batch usage. Create the bundle, update the incoming rate from it for packed rows and append its populated serials. Accumulate its batches only if no batch was explicit. Persist the packed bundle average rounded at incoming rate precision unless the item is serialized with individual valuation off, in which case preserve the rate.

**Conditions**

- A picked serial map was supplied and the row lacks explicit serials.

**Steps**

1. Use direct creation when no shared serial map exists or the row specifies serials.
2. Otherwise provide prior picks, create the bundle and update packed rate when applicable.
3. Record new serials and any batches not already counted.

**Edge cases**

- When the builder finds nothing to pick it returns an empty result ([E-CTL-STOCK-047](/kb/rules/e-ctl-stock-1/#e-ctl-stock-047)): the row link is left empty, and a packed row of an item without the pooled serial valuation setting gets an incoming rate of 0 from the missing average rate.

**Evidence** [stock_controller.py L640–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L640-L657) `StockController.create_auto_picked_bundle`; [packed_item.py L333–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L333-L337) `set_incoming_rate_from_bundle`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`; [stock_controller.py L937–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L937-L944) `StockController.create_serial_batch_bundle`; [serial_batch_bundle.py L1354–1356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1354-L1356) `SerialBatchCreation.make_serial_and_batch_bundle`

---

<a id="e-ctl-stock-031"></a>

### E-CTL-STOCK-031 · Enable automatic outward selection

`defaulting` · trigger `called-by:StockController.auto_picks_outward_serial_batch` · applies to Stock transactions · confidence high

Return the truth value of the outward bundle setting for eligible documents. Other documents and returns never qualify. The setting defaults on.

**Conditions**

- The document is a nonreturn Delivery Note, Sales Invoice or POS Invoice.

**Settings**

- Stock Settings `auto_create_serial_and_batch_bundle_for_outward` enables automatic picking.

**Evidence** [stock_controller.py L659–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L659-L665) `StockController.auto_picks_outward_serial_batch`; [stock_settings.json L357–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L357-L361) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-032"></a>

### E-CTL-STOCK-032 · Packed parent index

`data-model` · trigger `called-by:StockController.get_parent_details_for_packed_items` · applies to Stock transactions · confidence high

Index every main item row by its name for packing lookups. Later occurrences of a name replace earlier ones.

**Evidence** [stock_controller.py L667–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L667-L672) `StockController.get_parent_details_for_packed_items`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-033"></a>

### E-CTL-STOCK-033 · Return bundle sequence

`automation` · trigger `on_submit, called-by:make_serial_and_batch_bundles_for_preview` · applies to Stock transactions · confidence high

For a return, the controller builds the return bundles of the chosen table (the item table by default): ordinary quantities first, then rejected quantities, the latter only for Purchase Invoice, Purchase Receipt and Subcontracting Receipt. A non-return does nothing. It runs at submission of Delivery Note and Sales Invoice (item and packed tables, the invoice only when it updates stock), of POS Invoice, Purchase Invoice with stock update, Purchase Receipt and Subcontracting Receipt (item table), before typed serial and batch values are converted, and during the stock ledger preview.

**Conditions**

- The voucher is a return.

**Steps**

1. Resolve the selected table or default to items.
2. Process ordinary quantities.
3. For the three purchasing and receipt types also process rejected quantities.

**Evidence** [stock_controller.py L674–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L674-L684) `StockController.make_bundle_for_sales_purchase_return`; [delivery_note.py L521–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L521-L526) `DeliveryNote.on_submit`; [stock_controller.py L3012–3016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3012-L3016) `make_serial_and_batch_bundles_for_preview`

---

<a id="e-ctl-stock-034"></a>

### E-CTL-STOCK-034 · Rejected return availability

`validation` · trigger `called-by:StockController.make_bundle_for_rejected_qty` · applies to Stock transactions · confidence high

Load rejected availability for the voucher item type. Use rejected quantity and warehouse unless `return_qty_from_rejected_warehouse` is set, in which case use stock quantity and ordinary warehouse. Missing reference data skips the row. Return history and allocation follow [E-CTL-STOCK-406](/kb/rules/e-ctl-stock-4/#e-ctl-stock-406) through [E-CTL-STOCK-412](/kb/rules/e-ctl-stock-4/#e-ctl-stock-412).

**Conditions**

- Rejected references exist, the row needs a rejected bundle and its reference has availability data.

**Refused when**

- If matching data has no quantity, refuse and identify the item and chosen warehouse without returnable stock.

**Edge cases**

- The availability quantity is a signed net: only an exact zero (or missing) total is refused here.
- The loop does not exclude rows that use typed serial and batch fields; such a row is processed if its reference has availability data.

**Evidence** [stock_controller.py L686–715](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L686-L715) `StockController.make_bundle_for_rejected_qty`

---

<a id="e-ctl-stock-035"></a>

### E-CTL-STOCK-035 · Store rejected return allocations

`state` · trigger `called-by:StockController.make_bundle_for_rejected_qty` · applies to Stock transactions · confidence high

Filter serials and batches using the selected quantity and warehouse fields, create a return bundle and remove its picks from remaining availability. When `return_qty_from_rejected_warehouse` is set, persist the main link and clear serial and batch. Otherwise persist the rejected link and clear rejected serial and ordinary batch.

**Conditions**

- A row needing a rejected bundle has available reference data.

**Edge cases**

- When the picker selects nothing, no bundle is created, the row link is set empty and the typed serial and batch values are still cleared, without an error at this step.

**Evidence** [stock_controller.py L699–708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L699-L708) `StockController.make_bundle_for_rejected_qty`; [stock_controller.py L717–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L717-L737) `StockController.make_bundle_for_rejected_qty`; [sales_and_purchase_return.py L1853–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1853-L1872) `make_serial_batch_bundle_for_return`; [serial_batch_bundle.py L1354–1356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1354-L1356) `SerialBatchCreation.make_serial_and_batch_bundle`

---

<a id="e-ctl-stock-036"></a>

### E-CTL-STOCK-036 · Locate ordinary return stock

`data-model` · trigger `called-by:StockController.make_bundle_for_non_rejected_qty` · applies to Stock transactions · confidence high

For ordinary return quantities the controller requests the availability of the original tracked identities for the voucher item type, keyed by the return reference field of the voucher type. For the packed item table it queries Packed Item records by `parent_detail_docname` and later looks up each linked packed row by the pair of component item code and parent original reference ([E-CTL-STOCK-040](/kb/rules/e-ctl-stock-1/#e-ctl-stock-040)). Rows drawing from the rejected warehouse (`return_qty_from_rejected_warehouse`) and rows without quantity are skipped, as is a linked packed row whose parent is not found. When no references were collected nothing happens. Return history and allocation follow [E-CTL-STOCK-406](/kb/rules/e-ctl-stock-4/#e-ctl-stock-406) through [E-CTL-STOCK-412](/kb/rules/e-ctl-stock-4/#e-ctl-stock-412).

**Conditions**

- There are references. Skip rows returning from rejected stock or lacking quantity.

**Evidence** [stock_controller.py L739–761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L739-L761) `StockController.make_bundle_for_non_rejected_qty`

---

<a id="e-ctl-stock-037"></a>

### E-CTL-STOCK-037 · Store ordinary return allocations

`state` · trigger `called-by:StockController.make_bundle_for_non_rejected_qty` · applies to Stock transactions · confidence medium

Each return row whose key has availability data gets serials or batches picked from it, a return bundle created, the picks deducted from the shared availability, and the new bundle saved in `serial_and_batch_bundle` with `batch_no` and `serial_no` blanked. Only Sales Invoice and Delivery Note rows then take the bundle average rate (`avg_rate`) as their incoming rate. Rows without availability data are left unchanged, and unlike the rejected path no refusal is raised here for zero available quantity.

**Conditions**

- A nonzero row outside the rejected warehouse path resolves to available data.
- Reference collection yielded keys on a return.

**Edge cases**

- The loop does not test whether the row already has a bundle or uses typed fields: if its key has data because another row of the same original collected it, its link is replaced.
- If the picker selects nothing, the link is set empty and the typed values are still cleared.

**Evidence** [stock_controller.py L752–777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L752-L777) `StockController.make_bundle_for_non_rejected_qty`; [stock_controller.py L739–751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L739-L751) `StockController.make_bundle_for_non_rejected_qty`; [stock_controller.py L797–802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L797-L802) `StockController.get_value_for_packed_item`; [stock_controller.py L674–681](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L674-L681) `StockController.make_bundle_for_sales_purchase_return`; [sales_and_purchase_return.py L1853–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1853-L1872) `make_serial_batch_bundle_for_return`; [serial_batch_bundle.py L1354–1356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1354-L1356) `SerialBatchCreation.make_serial_and_batch_bundle`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-stock-038"></a>

### E-CTL-STOCK-038 · Decide whether rejected stock needs a bundle

`validation` · trigger `called-by:StockController.needs_rejected_bundle` · applies to Stock transactions · confidence high

For a return marked to draw from the rejected warehouse, require a new bundle exactly when the main bundle is missing. Otherwise require a rejected warehouse, nonzero rejected stock quantity and no rejected bundle.

**Conditions**

- A rejected-source return must lack a main link. Other rows require a rejected warehouse, nonzero rejected stock and no rejected link.

**Evidence** [stock_controller.py L779–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L779-L788) `StockController.needs_rejected_bundle`

---

<a id="e-ctl-stock-039"></a>

### E-CTL-STOCK-039 · Rejected stock units

`calculation` · trigger `called-by:StockController.get_rejected_stock_qty` · applies to Stock transactions · confidence high

Convert rejected quantity using the numeric conversion factor, defaulting the absent factor to 1.0. Round the product at Serial and Batch Entry quantity precision. A present null factor converts to zero.

**Formula**

Rejected stock quantity = round(`rejected_qty` × `conversion_factor`, entry quantity precision).

**Evidence** [stock_controller.py L790–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L790-L795) `StockController.get_rejected_stock_qty`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-040"></a>

### E-CTL-STOCK-040 · Packed availability key

`data-model` · trigger `called-by:StockController.get_value_for_packed_item` · applies to Stock transactions · confidence high

Find the first main row named by the parent detail link. Return the packed item code paired with that parent's requested reference value, or no key if absent.

**Conditions**

- The lookup succeeds only if a main row matches the packed parent detail.

**Evidence** [stock_controller.py L797–802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L797-L802) `StockController.get_value_for_packed_item`

---

<a id="e-ctl-stock-041"></a>

### E-CTL-STOCK-041 · Collect return references

`data-model` · trigger `called-by:StockController.get_reference_ids` · applies to Stock transactions · confidence high

Use `sales_invoice_item` for Sales Invoice, `dn_detail` for Delivery Note, `purchase_receipt_item` for Purchase Receipt, `purchase_invoice_item` for Purchase Invoice, `pos_invoice_item` for POS Invoice and `subcontracting_receipt_item` for Subcontracting Receipt. Default to quantity and the main bundle. For rejected quantity use the rejected eligibility check, otherwise require nonzero ordinary quantity, no rejected draw and no selected bundle. Append qualifying references without deduplication.

**Conditions**

- The row is tracked and has a reference, needs a bundle and does not use legacy fields.

**Evidence** [stock_controller.py L804–834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L804-L834) `StockController.get_reference_ids`; [stock_controller.py L846–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L846-L846) `StockController.get_reference_ids`

---

<a id="e-ctl-stock-042"></a>

### E-CTL-STOCK-042 · Include parent references independently

`data-model` · trigger `called-by:StockController.get_reference_ids` · applies to Stock transactions · confidence high

For each matching parent with a source reference and no selected bundle, append the parent reference unless the packed row is legacy. This path does not repeat the direct row quantity or field mode checks. The legacy classification is specified in [E-CTL-STOCK-043](/kb/rules/e-ctl-stock-1/#e-ctl-stock-043).

**Conditions**

- A tracked packed row links to a main detail.

**Evidence** [stock_controller.py L822–825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L822-L825) `StockController.get_reference_ids`; [stock_controller.py L836–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L836-L846) `StockController.get_reference_ids`

---

<a id="e-ctl-stock-043"></a>

### E-CTL-STOCK-043 · Recognize older packed deliveries

`validation` · trigger `called-by:StockController.is_legacy_packed_item` · applies to Stock transactions · confidence high

Classify it as legacy only if no source Packed Item with that parent detail and item code has a populated bundle. Without direct data return false.

**Conditions**

- The packed row contains serial or batch data.

**Evidence** [stock_controller.py L848–861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L848-L861) `StockController.is_legacy_packed_item`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-044"></a>

### E-CTL-STOCK-044 · Tracking eligibility

`validation` · trigger `called-by:StockController.make_bundle_using_old_serial_batch_fields and StockController.get_reference_ids` · applies to Stock transactions, Delivery Note, Sales Invoice, POS Invoice, Purchase Receipt, Purchase Invoice, Subcontracting Receipt, Stock Entry, Stock Reconciliation, Asset Capitalization · confidence high

The controller decides whether an item is tracked by serial number or batch. It first refuses an item code for which no Item record exists. Otherwise it reads `has_serial_no` and `has_batch_no` from the Item and returns true when either is set and false when neither is. The callers skip rows whose item is not tracked, so no bundle work is done for them.

**Conditions**

- The item code must name an existing Item record.

**Refused when**

- The operation is refused when the Item does not exist, and the message names the unknown item code.

**Edge cases**

- The caller that converts legacy serial and batch fields takes `rm_item_code` before `item_code` and skips a row with neither, while the return-reference caller passes `item_code` without a blank check.

**Porting notes**

- The function is decorated with `request_cache`, so its answer is reused within one request. The cache key is built from all arguments, including the controller object itself, so a different voucher object asks again. A flag changed later in the same request is therefore not seen by a voucher object that has already asked.

**Evidence** [stock_controller.py L863–873](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L863-L873) `StockController.is_serial_batch_item`; [stock_controller.py L531–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L531-L534) `StockController.make_bundle_using_old_serial_batch_fields`; [stock_controller.py L822–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L822-L824) `StockController.get_reference_ids`; [caching.py L17–23](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/caching.py#L17-L23) `__generate_request_cache_key`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-045"></a>

### E-CTL-STOCK-045 · Bundle movement basis

`defaulting` · trigger `called-by:StockController.update_bundle_details` · applies to Stock transactions · confidence high

The bundle quantity and warehouse start from the row `qty` and `warehouse`. Packed item rows move Outward, or Inward on a return. Supplied item rows use `consumed_qty` and the supplier warehouse and move Outward, or Inward on a return. For every other table the direction comes from the rule in [E-CTL-STOCK-380](/kb/rules/e-ctl-stock-4/#e-ctl-stock-380). A row that has a `stock_qty` field then uses it even when it is zero, and on a Stock Entry `transfer_qty` and the source warehouse, or failing that the target warehouse, override both.

**Conditions**

- The table, voucher type and return flag determine the basis. Stock quantity overrides only when the field exists.

**Evidence** [stock_controller.py L875–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L875-L900) `StockController.update_bundle_details`; [serial_and_batch_bundle.py L2989–3014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2989-L3014) `get_type_of_transaction`

---

<a id="e-ctl-stock-046"></a>

### E-CTL-STOCK-046 · Bundle overrides and tracking payload

`defaulting` · trigger `called-by:StockController.update_bundle_details` · applies to Stock transactions · confidence high

Start with ordinary serials. Rejected stock uses rejected serials, converted rejected quantity and rejected warehouse, inward except outward on returns. An internal Sales Invoice or Delivery Note return then forces outward from target or ordinary warehouse. Packed rows inherit missing warehouse and always take the parent's detail name. Store final quantity, rejection flag, direction, warehouse, batch number, a single batch allocation at full quantity if batched and parsed serials if present, leaving absent collections null.

**Conditions**

- The caller is filling bundle details. Rejection, internal returns and packing override ordinary values in that order.

**Evidence** [stock_controller.py L902–932](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L902-L932) `StockController.update_bundle_details`

---

<a id="e-ctl-stock-047"></a>

### E-CTL-STOCK-047 · Persist a generated bundle

`state` · trigger `called-by:StockController.create_serial_batch_bundle` · applies to Stock transactions · confidence high

The controller creates the bundle through the serial and batch creation service and writes its name, both in memory and in storage, to `rejected_serial_and_batch_bundle` for a rejected pick and to `serial_and_batch_bundle` otherwise, then returns the bundle. When the service finds no entries to put in it, it returns an empty result, so the link is written empty. Otherwise the service blanks the voucher number if the voucher is cancelled, saves the bundle as a draft when submission is suppressed and submits it with voucher validation bypassed if not, and then checks the quantity of an outward bundle.

**Conditions**

- The rejection flag selects the rejected link instead of the ordinary link.

**Refused when**

- If rounded outward demand exceeds the rounded bundle total, report insufficient stock for the item and warehouse.

**Evidence** [stock_controller.py L934–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L934-L946) `StockController.create_serial_batch_bundle`; [serial_batch_bundle.py L1351–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1351-L1380) `SerialBatchCreation.make_serial_and_batch_bundle`; [serial_batch_bundle.py L1415–1424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1415-L1424) `SerialBatchCreation.validate_qty`

---

<a id="e-ctl-stock-048"></a>

### E-CTL-STOCK-048 · Compare direct fields to an existing bundle

`validation` · trigger `called-by:StockController.validate_serial_nos_and_batches_with_bundle` · applies to Stock transactions · confidence high

Sort bundle serials as strings and compare their count to the parsed input. With equal counts and different lists, check membership of every stored serial in the input. Without serials, the distinct stored batch list must contain only the entered batch.

**Conditions**

- Serial text takes priority over the batch field. With neither, the check passes.

**Refused when**

- On unequal counts, a missing stored serial in the input or a batch mismatch, stop and ask for removal of direct values on the identified row and bundle.

**Edge cases**

- Equal counts and membership need not enforce identical duplicate multiplicities.
- The rejected serial text and rejected bundle are not compared.

**Evidence** [stock_controller.py L948–987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L948-L987) `StockController.validate_serial_nos_and_batches_with_bundle`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-049"></a>

### E-CTL-STOCK-049 · Future batch balances

`validation` · trigger `on_submit` · applies to Stock Entry, Stock Reconciliation · confidence high

After ledger posting, load each such bundle by voucher type and number and invoke its future quantity check. Other bundles receive no check here. Start with preceding balances and combine bundle and ledger movements by posting timestamp then creation. Check the running balance at or after posting, or throughout if no timestamp exists, then check each final batch balance defaulting missing values to zero. Use entry quantity precision for negativity. The global permission defaults off. Consider submitted uncancelled movements for this item, warehouse and the distinct populated batches of this bundle. Include direct ledger rows with null bundle and nonnull batch and Inward or Outward tracking children excluding Pick List. Sum by batch strictly before the timestamp with update locks only on MariaDB. Lock movements from that timestamp inclusive or all movements when absent. For each child substitute the last returned uncancelled ledger creation for its parent bundle under lock, without explicit ordering, retaining its own creation when no match exists.

**Conditions**

- The voucher has submitted, uncancelled, outward bundles tracking batches.
- The negative-stock refusal requires a balance rounding below zero with neither batch nor global permission.

**Settings**

- Batch or Stock Settings `allow_negative_stock_for_batch` permits a negative balance.

**Refused when**

- Unless negative batches are allowed, reject a rounded negative balance and identify the item, warehouse, batch and shortfall to correct.

**Porting notes**

- The bundle helper `is_checked_by_voucher` exempts the outward bundles of a Stock Reconciliation, and of a submitted Stock Entry, from the per-bundle check so that the voucher can run this check after all its inward rows are posted.

**Evidence** [stock_controller.py L989–1004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L989-L1004) `StockController.validate_future_batch_quantity`; [serial_and_batch_bundle.py L2161–2171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2161-L2171) `SerialandBatchBundle.validate_future_batch_quantity`; [serial_and_batch_bundle.py L2241–2263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2241-L2263) `SerialandBatchBundle.get_batchwise_available_qty`; [serial_and_batch_bundle.py L2210–2239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2210-L2239) `SerialandBatchBundle.throw_negative_batch`; [serial_and_batch_bundle.py L2964–2974](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2964-L2974) `allow_negative_stock_for_batch`; [serial_and_batch_bundle.py L2265–2284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2265-L2284) `SerialandBatchBundle.get_batchwise_qty_before`; [stock_settings.json L507–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L507-L511) `<module>`; [serial_and_batch_bundle.py L2265–2287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2265-L2287) `SerialandBatchBundle.get_batchwise_qty_before`; [serial_and_batch_bundle.py L2289–2300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2289-L2300) `SerialandBatchBundle.get_available_qty_from_stock_ledger`; [serial_and_batch_bundle.py L2302–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2302-L2316) `SerialandBatchBundle.get_stock_ledger_batch_query`; [serial_and_batch_bundle.py L2318–2332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2318-L2332) `SerialandBatchBundle.get_available_qty_from_sabb`; [serial_and_batch_bundle.py L2334–2350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2334-L2350) `SerialandBatchBundle.set_ledger_creation`; [serial_and_batch_bundle.py L2352–2366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2352-L2366) `SerialandBatchBundle.get_sabb_batch_query`; [serial_and_batch_bundle.py L2368–2369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2368-L2369) `SerialandBatchBundle.get_unique_batch_nos`; [stock_entry.py L824–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L824-L824) `StockEntry.on_submit`; [stock_reconciliation.py L162–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L162-L163) `StockReconciliation.on_submit`; [serial_and_batch_bundle.py L2154–2159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2154-L2159) `SerialandBatchBundle.is_checked_by_voucher`

---

<a id="e-ctl-stock-050"></a>

### E-CTL-STOCK-050 · Default direct tracking mode

`defaulting` · trigger `called-by:Sales Order and Purchase Order document mapping` · applies to Delivery Note, Sales Invoice, Purchase Receipt, Purchase Invoice · confidence high

When the stock setting for direct serial and batch fields is on, every main item row of a document being mapped from a Sales Order or Purchase Order gets `use_serial_batch_fields` set to 1. When the setting is off the existing flags are left untouched. The setting is on by default.

**Conditions**

- The stock setting for direct serial and batch fields is active.

**Settings**

- Stock Settings `use_serial_batch_fields` enables the default.

**Evidence** [stock_controller.py L1006–1009](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1006-L1009) `StockController.set_use_serial_batch_fields`; [stock_settings.json L411–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L411-L415) `<module>`; [sales_order.py L1523–1523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1523-L1523) `<module>`; [purchase_order.py L888–892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L888-L892) `<module>`

---

<a id="e-ctl-stock-051"></a>

### E-CTL-STOCK-051 · Stock value pair

`posting` · trigger `called-by:StockController.get_gl_entries` · applies to Delivery Note, Sales Invoice, Stock Entry, Stock Reconciliation · confidence high

When no inventory account map, or an empty one, is passed in, the generator builds it, then reads the voucher uncancelled stock ledger entries and its detail rows. For every ledger entry of a row whose warehouse (or item) resolves to an inventory account, it adds the unrounded `stock_value_difference` to the row total, validates the row expense account (the expense account checks) and writes two legs. The first debits the inventory account with the value change rounded at debit precision, in the inventory account currency. The second debits the offset with the negated amount: the offset is the inventory account of `target_warehouse` when the row has one, and the row `expense_account` otherwise, and the row expense account is validated in both cases. Both legs carry the row cost center, the project of the ledger entry, else row, else header, the document remarks or a default stock accounting text, and the opening flag of the row, else header, else No. Negative amounts are turned to the opposite side when the map is finalised ([E-CTL-STOCK-053](/kb/rules/e-ctl-stock-1/#e-ctl-stock-053)).

**Conditions**

- A voucher detail has matching stock entries and the entry resolves to an inventory account.

**Steps**

1. Obtain stock movements and resolve account defaults for the detail.
2. For each resolved movement accumulate its value change before rounding.
3. Validate the expense account and select the target inventory or expense offset.
4. Emit the rounded inventory debit and its opposite debit with matching dimensions.

**Refused when**

- A missing item mapping blocks the entry and requires an inventory default.

**Formula**

Inventory debit = round(stock value difference, debit precision). Offset debit = −inventory debit.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Inventory | Target inventory or expense | Signed stock value change rounded at debit precision, with inventory account currency supplied | Voucher reversal under E-CTL-STOCK-016. |

**Evidence** [stock_controller.py L1011–1083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1011-L1083) `StockController.get_gl_entries`; [stock_controller.py L1234–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1234-L1238) `StockController.get_debit_field_precision`; [stock_controller.py L327–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L349) `StockController.get_inventory_account_dict`; [stock_controller.py L314–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L314-L315) `StockController.use_item_inventory_account`; [sales_invoice.py L2197–2198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2197-L2198) `SalesInvoice.make_item_gl_entries`; [stock_reconciliation.py L1332–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1332-L1336) `StockReconciliation.get_gl_entries`

---

<a id="e-ctl-stock-052"></a>

### E-CTL-STOCK-052 · Internal transfer residual

`posting` · trigger `called-by:StockController.get_gl_entries` · applies to Delivery Note, Sales Invoice · confidence high

On an internal transfer, the value changes of all ledger entries of one row that had an inventory account are summed without rounding; for a transfer these are the outgoing and incoming movements. When the absolute sum is strictly above one unit of the debit precision, the difference is booked: the company default expense account is debited with the signed, unrounded sum and the asset account is credited with it. For an internal customer the asset account is the inventory account of `target_warehouse`; for an internal supplier it is that of `warehouse`; with item-wise inventory accounting both resolve by item. The expense leg is given the inventory account currency. Both legs carry the row cost center, the row or else header project, and the row, else header, else No opening flag. A sum at or below the threshold books nothing.

**Conditions**

- An internal transfer row has an absolute sum of resolved stock value changes strictly above one unit of debit precision.

**Settings**

- Company `default_expense_account` absorbs residuals.

**Refused when**

- Without the company expense default, refuse and request a cost of goods sold account for transfer rounding.
- A missing item mapping requires an inventory default and blocks posting.
- When resolution is enabled and fails for a non-group warehouse with company, require a warehouse or company inventory account.

**Formula**

Post when absolute row sum &gt; 1 / 10^precision.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Company expense | Inventory asset selected by item or warehouse | Signed residual, inventory account currency supplied to expense | Voucher reversal under E-CTL-STOCK-016. |

**Evidence** [stock_controller.py L1022–1033](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1022-L1033) `StockController.get_gl_entries`; [stock_controller.py L1085–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1085-L1135) `StockController.get_gl_entries`; [stock_controller.py L327–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L349) `StockController.get_inventory_account_dict`; [stock_controller.py L314–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L314-L315) `StockController.use_item_inventory_account`; [stock_controller.py L351–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L351-L359) `StockController.get_inventory_account_dict`; [stock_controller.py L1234–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1234-L1238) `StockController.get_debit_field_precision`; [stock_controller.py L327–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L335) `StockController.get_inventory_account_dict`; [stock_controller.py L351–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L351-L368) `StockController.get_inventory_account_dict`; [__init__.py L67–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L104) `get_warehouse_account`; [__init__.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L107-L108) `get_company_default_inventory_account`; [__init__.py L111–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L111-L114) `get_company_stock_accounts`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-stock-053"></a>

### E-CTL-STOCK-053 · Finalize stock accounting

`validation` · trigger `called-by:StockController.get_gl_entries` · applies to Delivery Note, Sales Invoice, Stock Entry, Stock Reconciliation · confidence high

Skip missing accounts on warehouses without a company. If `book_expenses_added_to_stock` is enabled (off here by default), append extra pairs. Process the map using debit precision and the valuation repost flag. Stock Entry and Stock Reconciliation opt in. Processing distributes by cost center except for Period Closing Voucher, merges similar rows by default and normalizes negative sides. An empty map yields no rows.

**Conditions**

- After processing all voucher rows, inspect distinct warehouses whose resolved records had no account.

**Settings**

- The voucher class flag `book_expenses_added_to_stock` opts into the additional expense routine.

**Refused when**

- A warehouse with a company but no account blocks posting and requires a warehouse or company inventory account.

**Edge cases**

- A warehouse that is not a group and has a company is already refused during account resolution ([E-CTL-STOCK-014](/kb/rules/e-ctl-stock-1/#e-ctl-stock-014)), so this final refusal is reached only when resolution returned an empty account without refusing, as for a group warehouse.

**Evidence** [stock_controller.py L1082–1083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1082-L1083) `StockController.get_gl_entries`; [stock_controller.py L1137–1151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1137-L1151) `StockController.get_gl_entries`; [stock_controller.py L139–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L139-L139) `<module>`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [stock_entry.py L264–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L264-L264) `<module>`; [stock_reconciliation.py L74–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L74-L74) `<module>`; [__init__.py L98–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L98-L104) `get_warehouse_account`

---

<a id="e-ctl-stock-054"></a>

### E-CTL-STOCK-054 · Cache stock expense switch

`defaulting` · trigger `called-by:StockController.book_stock_expense_enabled` · applies to Stock transactions · confidence high

Read the stock expense posting setting as an integer only if the controller lacks a cached attribute. Reuse even a cached false value thereafter. The default is disabled.

**Conditions**

- The setting is read only before the cache attribute exists.

**Settings**

- Accounts Settings `book_stock_expense_gl_entries` controls extra entries.

**Evidence** [stock_controller.py L1153–1159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1153-L1159) `StockController.book_stock_expense_enabled`; [accounts_settings.json L782–786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L782-L786) `<module>`

---

<a id="e-ctl-stock-055"></a>

### E-CTL-STOCK-055 · Net expense basis

`calculation` · trigger `called-by:StockController.get_gl_entries` · applies to Stock transactions · confidence high

Sum all numeric value changes for the detail before rounding once to debit precision. Skip zero totals. Request a pair for the row item or, if missing, the first ledger item. The shared caller requires voucher opt-in before checking the setting. Use GL Entry debit in account currency precision.

**Conditions**

- Stock expense booking is active. The row opening flag falling back to the header is not Yes, and ledger entries exist.

**Formula**

Pair amount = round(sum of `stock_value_difference`, debit precision).

**Evidence** [stock_controller.py L1161–1181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1161-L1181) `StockController.append_expenses_added_to_stock_entries`; [stock_controller.py L1146–1147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1146-L1147) `StockController.get_gl_entries`; [stock_controller.py L1234–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1234-L1238) `StockController.get_debit_field_precision`

---

<a id="e-ctl-stock-056"></a>

### E-CTL-STOCK-056 · Require both expense accounts

`validation` · trigger `called-by:StockController.get_gl_entries` · applies to Stock transactions · confidence high

Resolve the expense and contra accounts for item and company. Check the expense side first. Zero amounts and service items require neither account. The fallback order over item, item group, brand and company defaults is [E-CTL-STOCK-185](/kb/rules/e-ctl-stock-2/#e-ctl-stock-185).

**Conditions**

- The amount is nonzero and the cached Item is stocked.

**Refused when**

- A missing account on either side blocks booking and identifies the required company or item default.

**Evidence** [stock_controller.py L1183–1199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1183-L1199) `StockController.append_expenses_added_to_stock_pair`

---

<a id="e-ctl-stock-057"></a>

### E-CTL-STOCK-057 · Book stock expense pair

`posting` · trigger `called-by:StockController.get_gl_entries` · applies to Stock transactions · confidence high

Apply the row cost center or company default, row or header project and item-specific remarks to both legs. Create opposing signed debits without a currency override.

**Conditions**

- The amount is nonzero, the item is stocked and both accounts resolve.

**Formula**

Expense debit = amount. Contra debit = −amount.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Expenses added to stock | Expenses added to stock contra | Signed caller amount without further conversion | Voucher reversal under E-CTL-STOCK-016. |

**Evidence** [stock_controller.py L1187–1193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1187-L1193) `StockController.append_expenses_added_to_stock_pair`; [stock_controller.py L1201–1232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1201-L1232) `StockController.append_expenses_added_to_stock_pair`

**Tests cited** `TestExpensesAddedToStock.test_material_receipt_books_expenses_added_to_stock`

---

<a id="e-ctl-stock-058"></a>

### E-CTL-STOCK-058 · Accounting precision

`defaulting` · trigger `called-by:StockController.get_gl_entries` · applies to Stock transactions · confidence high

Reuse a truthy request precision flag. Otherwise cache and return GL Entry precision for the debit in account currency (`debit_in_account_currency`).

**Conditions**

- The metadata lookup runs only if the request flag is falsy.

**Evidence** [stock_controller.py L1234–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1234-L1238) `StockController.get_debit_field_precision`

---

<a id="e-ctl-stock-059"></a>

### E-CTL-STOCK-059 · Reconciliation accounting rows

`defaulting` · trigger `called-by:StockController.get_gl_entries` · applies to Stock Reconciliation · confidence high

Produce a synthetic row per stock ledger detail key with the supplied expense and cost center. Set opening to Yes only for a persisted purpose of Opening Stock and No otherwise.

**Conditions**

- The document is Stock Reconciliation.

**Evidence** [stock_controller.py L1240–1256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1240-L1256) `StockController.get_voucher_details`

---

<a id="e-ctl-stock-060"></a>

### E-CTL-STOCK-060 · Fill ordinary voucher dimensions

`defaulting` · trigger `called-by:StockController.get_gl_entries` · applies to Stock transactions · confidence high

Return the main items. Assign each supplied expense or cost center default only where it is truthy and the corresponding item field is empty. Preserve existing values.

**Conditions**

- The transaction is not Stock Reconciliation.

**Evidence** [stock_controller.py L1257–1267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1257-L1267) `StockController.get_voucher_details`; [stock_controller.py L1240–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1240-L1241) `StockController.get_voucher_details`

---

<a id="e-ctl-stock-061"></a>

### E-CTL-STOCK-061 · Affected inventory keys

`data-model` · trigger `called-by:StockController.get_items_and_warehouses` · applies to Stock transactions · confidence high

Collect distinct nonempty item codes and ordinary warehouses across items and packed items. Stock Entry additionally includes source and target warehouses. With neither table return two empty lists. Set conversion supplies no ordering guarantee. Valuation reposting based on a transaction uses these two lists to know which items and warehouses the voucher affects.

**Conditions**

- Only populated codes and warehouses count. Extra warehouse fields apply only to Stock Entry.

**Evidence** [stock_controller.py L1269–1290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1269-L1290) `StockController.get_items_and_warehouses`; [repost_item_valuation.py L838–842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L838-L842) `_get_directly_dependent_vouchers`

---

<a id="e-ctl-stock-062"></a>

### E-CTL-STOCK-062 · Active stock details

`data-model` · trigger `called-by:StockController.get_stock_ledger_details` · applies to Stock transactions · confidence high

Group entries by voucher detail without sorting. Keep entry name, warehouse, value change, valuation rate, detail, item, posting date and time, actual and resulting quantities and project. No matches yield an empty map.

**Conditions**

- The ledger voucher type and number match and cancellation is clear.

**Evidence** [stock_controller.py L1292–1322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1292-L1322) `StockController.get_stock_ledger_details`

---

<a id="e-ctl-stock-063"></a>

### E-CTL-STOCK-063 · Mandatory expense link

`validation` · trigger `called-by:StockController.get_gl_entries` · applies to Stock transactions · confidence high

Require an expense account on the item row before classifying the account. A populated link passes this existence check.

**Conditions**

- The row lacks an expense account.

**Refused when**

- Refuse a missing account and identify the item and row to correct.

**Evidence** [stock_controller.py L1324–1332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1324-L1332) `StockController.check_expense_account`

---

<a id="e-ctl-stock-064"></a>

### E-CTL-STOCK-064 · Expense classification

`validation` · trigger `called-by:StockController.get_gl_entries` · applies to Stock transactions · confidence high

Require Profit and Loss reporting classification except on Purchase Receipt, Purchase Invoice, Stock Reconciliation, Stock Entry and Subcontracting Receipt. Those types allow other classifications.

**Conditions**

- An expense account was supplied.

**Refused when**

- For a nonexempt type, reject any other classification and identify the account needing correction.

**Evidence** [stock_controller.py L1334–1354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1334-L1354) `StockController.check_expense_account`

---

<a id="e-ctl-stock-065"></a>

### E-CTL-STOCK-065 · Expense cost allocation

`validation` · trigger `called-by:StockController.get_gl_entries` · applies to Stock transactions · confidence high

Require a cost center on this item for any voucher type. Other account classifications do not trigger this requirement.

**Conditions**

- The chosen account reports to Profit and Loss.

**Refused when**

- If absent, refuse and identify the voucher and item needing a cost center.

**Evidence** [stock_controller.py L1335–1338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1335-L1338) `StockController.check_expense_account`; [stock_controller.py L1355–1360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1355-L1360) `StockController.check_expense_account`

---

<a id="e-ctl-stock-066"></a>

### E-CTL-STOCK-066 · Clear batch and cancel bundle

`state` · trigger `on_cancel` · applies to Delivery Note, Sales Invoice, Purchase Receipt, Purchase Invoice, Subcontracting Receipt, Stock Entry, Stock Reconciliation · confidence high

On cancellation, every row of the item, packed item and supplied item tables that has a `batch_no` or a `serial_and_batch_bundle` has those fields cleared in storage. A main bundle and all its entries are marked `is_cancelled`. This applies to typed batch numbers and hand-picked bundles as well as automatically created ones, and no Batch record is deleted. Purchase Invoice does this only when it updates stock.

**Conditions**

- The item, packed item or supplied item has a batch or main bundle.

**Evidence** [stock_controller.py L1362–1383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1362-L1383) `StockController.delete_auto_created_batches`; [purchase_invoice.py L2120–2122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2120-L2122) `PurchaseInvoice.on_cancel`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-067"></a>

### E-CTL-STOCK-067 · Clear rejected and current links

`state` · trigger `called-by:StockController.delete_auto_created_batches` · applies to Stock transactions · confidence high

Mark the main item's rejected bundle and all its entries cancelled and clear its link. For items, packed items and supplied items simply clear any current bundle link without marking that bundle cancelled here.

**Conditions**

- A main item has a rejected bundle or any scanned row has a current bundle.

**Evidence** [stock_controller.py L1362–1367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1362-L1367) `StockController.delete_auto_created_batches`; [stock_controller.py L1385–1399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1385-L1399) `StockController.delete_auto_created_batches`

---

<a id="e-ctl-stock-068"></a>

### E-CTL-STOCK-068 · Apply stored tracking values

`state` · trigger `on_update and validate of stock, selling and buying documents` · applies to Stock transactions · confidence high

Load each populated bundle in that order and apply its values with the voucher and row. Select ordinary quantity, current quantity and rejected quantity respectively. The `ignore_validate` argument has no effect here. Clear cancellation and correct voucher type, number and detail, using the parent detail for a linked Packed Item. Update the timestamp when both posting fields exist. On Delivery Note, Purchase Receipt, Purchase Invoice and Sales Invoice returns set the populated original item reference on the bundle alone. Persist the other changes on children without updating modification time. Recalculate total quantity, refresh the incoming rate for draft inward bundles, reset draft quantity on new returns, recompute quantity and amount and validate quantity. The final quantity check refuses the document when the absolute bundle total and the absolute row quantity, both at the row field precision, differ by more than 0.01. The row quantity is read from the field that fits the row type (transfer quantity on stock entry rows, consumed quantity on supplied rows, stock units on invoice rows).

**Conditions**

- A main, current or rejected bundle is present on the selected table, defaulting to items.

**Refused when**

- Before taking ownership reject a different existing draft voucher link with both type and name, identifying the conflicting voucher and asking for another bundle.
- When the bundle total differs from the row quantity by more than 0.01, saving is refused and the bundle, both quantities, the item and the voucher are named.

**Evidence** [stock_controller.py L1401–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1401-L1416) `StockController.set_serial_and_batch_bundle`; [serial_and_batch_bundle.py L1120–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1120-L1170) `SerialandBatchBundle.set_serial_and_batch_values`; [serial_and_batch_bundle.py L1172–1192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1172-L1192) `SerialandBatchBundle.validate_not_linked_to_another_draft`; [serial_and_batch_bundle.py L1442–1461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1442-L1461) `SerialandBatchBundle.validate_quantity`; [serial_and_batch_bundle.py L1586–1597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1586-L1597) `SerialandBatchBundle.get_qty_field`; [selling_controller.py L81–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L81-L83) `SellingController.validate`; [stock_entry.py L898–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L898-L900) `StockEntry.on_update`

---

<a id="e-ctl-stock-069"></a>

### E-CTL-STOCK-069 · Transfer copy context

`integration` · trigger `called-by:StockController.make_package_for_transfer` · applies to Stock transactions · confidence high

Pass voucher newness, status, type, name and company to the material transfer bundle service along with source bundle and destination. Forward direction, submission preference, inclusion and serial or batch exclusions unchanged. Requested and total quantity default to zero and taking from the last entry defaults off. How the copy is made is [E-CTL-STOCK-169](/kb/rules/e-ctl-stock-2/#e-ctl-stock-169) to [E-CTL-STOCK-171](/kb/rules/e-ctl-stock-2/#e-ctl-stock-171).

**Evidence** [stock_controller.py L1418–1447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1418-L1447) `StockController.make_package_for_transfer`

---

<a id="e-ctl-stock-070"></a>

### E-CTL-STOCK-070 · Return quantity source

`calculation` · trigger `called-by:StockController.get_return_stock_qty` · applies to Stock transactions · confidence high

On cancellation reuse the posted movement. Otherwise allocate from the remaining original row balance if available, falling back to the buying conversion helper only when that balance is absent. Conversion multiplies numeric quantity by the row factor and rounds at stock quantity precision. The cancellation lookup is [E-CTL-STOCK-075](/kb/rules/e-ctl-stock-1/#e-ctl-stock-075) and the remaining balance is [E-CTL-STOCK-071](/kb/rules/e-ctl-stock-1/#e-ctl-stock-071) to [E-CTL-STOCK-074](/kb/rules/e-ctl-stock-1/#e-ctl-stock-074). It is used by return rows of selling and buying documents when their stock ledger quantity is determined.

**Conditions**

- The caller requests signed stock units for a return row and warehouse.

**Formula**

Return quantity = posted quantity on cancellation, otherwise allocated quantity or the fallback converted quantity.

**Evidence** [stock_controller.py L1449–1462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1449-L1462) `StockController.get_return_stock_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

---

<a id="e-ctl-stock-071"></a>

### E-CTL-STOCK-071 · Consume remaining stock units

`calculation` · trigger `called-by:StockController.take_from_row_left_to_return` · applies to Stock transactions · confidence high

Add signed row quantity times conversion factor to the unrounded balance. If this result rounded at row stock quantity precision is nonpositive, take the entire remaining posted quantity with reversed sign. Otherwise take the greater of converted quantity and negative remaining posted quantity. Return that take and update the posted balance. Conversion multiplies numeric quantity by the row factor and rounds at stock quantity precision.

**Conditions**

- The return has a remaining balance record.

**Steps**

1. Change the unrounded balance by the signed conversion.
2. Test its rounded value before deciding whether to take all remaining stock.
3. Apply the signed take to the posted balance and round the result.

**Formula**

New posted balance = round(previous posted balance + signed take, row stock quantity precision).

**Evidence** [stock_controller.py L1464–1477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1464-L1477) `StockController.take_from_row_left_to_return`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-072"></a>

### E-CTL-STOCK-072 · Select return history rows

`data-model` · trigger `called-by:StockController.get_row_left_to_return` · applies to Stock transactions · confidence high

Without an original detail in the reference field of the returning row there is no balance. Otherwise read submitted rows of the same child type that are either the original detail or reference it from a parent other than this voucher. Select the rejected quantity and warehouse when the child type has them, and join the parent `update_stock` flag when this document type has that field. Also collect lower index rows of this voucher with the same reference. Purchase Receipt, Purchase Invoice, Sales Invoice, POS Invoice and Subcontracting Receipt take the reference field from the document name with an item suffix. Others use `dn_detail`. Warehouse scope and the balance follow [E-CTL-STOCK-073](/kb/rules/e-ctl-stock-1/#e-ctl-stock-073).

**Conditions**

- A return row names an original detail through the document reference field.

**Evidence** [stock_controller.py L1479–1518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1479-L1518) `StockController.get_row_left_to_return`; [sales_and_purchase_return.py L27–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L27-L33) `<module>`; [sales_and_purchase_return.py L580–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L580-L582) `get_return_reference_field`

---

<a id="e-ctl-stock-073"></a>

### E-CTL-STOCK-073 · Reconstruct return balances

`calculation` · trigger `called-by:StockController.get_row_left_to_return` · applies to Stock transactions · confidence high

For Purchase Receipts and stock-updating Purchase Invoices use only the requested warehouse. Otherwise use all ordinary warehouses from the fetched rows and the lower index current rows with the same reference. Sum uncancelled actual movements by fetched detail in those warehouses, returning no balance when the original detail has no entry. Keep the sum for stock receipts and negate it for other documents, round at the row stock quantity precision and floor at zero. Separately add unrounded ordinary and rejected quantities times each row factor where the respective warehouse is in scope, only for rows that update stock, treating a missing flag as on.

**Conditions**

- A return row names an original detail.

**Formula**

Posted remainder = max(round(sign × sum of posted quantities, stock quantity precision), zero).

**Evidence** [stock_controller.py L1511–1531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1511-L1531) `StockController.get_row_left_to_return`; [stock_controller.py L1563–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1563-L1565) `StockController.get_stock_qty_sign`; [buying_controller.py L2262–2273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2262-L2273) `get_posted_stock_qty_by_row`; [accounts_controller.py L1839–1843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1843) `AccountsController.is_stock_receipt`; [stock_controller.py L1486–1510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1486-L1510) `StockController.get_row_left_to_return`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-stock-074"></a>

### E-CTL-STOCK-074 · Reserve earlier return lines

`calculation` · trigger `called-by:StockController.get_row_left_to_return` · applies to Stock transactions · confidence high

Replay earlier rows in item order against both balances through the allocation routine when the posting predicate passes, as it always does in the base controller. Otherwise adjust only the unrounded balance. The selling controller requires the cached stock item flag to equal one and numeric stock quantity to be nonzero. For posting rows apply the signed cap and rounded exhaustion test of [E-CTL-STOCK-071](/kb/rules/e-ctl-stock-1/#e-ctl-stock-071).

**Conditions**

- A lower index row has the same reference and its warehouse is in scope.

**Formula**

Nonposting adjustment = earlier quantity × earlier conversion factor.

**Evidence** [stock_controller.py L1512–1515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1512-L1515) `StockController.get_row_left_to_return`; [stock_controller.py L1533–1542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1533-L1542) `StockController.get_row_left_to_return`; [stock_controller.py L1559–1561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1559-L1561) `StockController.posts_stock_ledger_entry`; [selling_controller.py L895–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L895-L897) `SellingController.posts_stock_ledger_entry`; [stock_controller.py L1464–1477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1464-L1477) `StockController.take_from_row_left_to_return`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

---

<a id="e-ctl-stock-075"></a>

### E-CTL-STOCK-075 · Recover return movement

`calculation` · trigger `called-by:StockController.get_posted_return_qty` · applies to Stock transactions · confidence high

Read a single matching actual movement without summing. Convert to numeric and normalize to the sign convention of a return row. A stock receipt here means Purchase Receipt or Purchase Invoice with stock updating enabled for the invoice. On cancellation use only detail, warehouse, cancellation marker and direction without explicit ordering. An absent movement converts to zero.

**Conditions**

- An uncancelled entry matches the row name and warehouse and has a negative quantity for receipts or positive quantity otherwise.

**Formula**

Signed return = actual quantity × (1 for a stock receipt, −1 otherwise).

**Evidence** [stock_controller.py L1544–1557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1544-L1557) `StockController.get_posted_return_qty`; [stock_controller.py L1563–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1563-L1565) `StockController.get_stock_qty_sign`; [accounts_controller.py L1839–1843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1843) `AccountsController.is_stock_receipt`; [stock_controller.py L1455–1456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1455-L1456) `StockController.get_return_stock_qty`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`

---

<a id="e-ctl-stock-076"></a>

### E-CTL-STOCK-076 · Construct stock ledger movement

`posting` · trigger `called-by:StockController.get_sl_entries` · applies to Stock transactions · confidence high

Default item, warehouse, bundle and detail to row values. Include voucher identity, company, posting date and time, first company fiscal year result, row then parent project and cached stock unit for the override item or row item. Start incoming rate at zero. Set cancellation for cancelled status only. Apply caller overrides before inventory dimensions.

**Conditions**

- The caller supplies a detail and overrides.

**Formula**

Default actual quantity = numeric stock quantity × (1 when submitted, −1 otherwise).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Receiving warehouse for positive quantity | Issuing warehouse for negative quantity | Signed stock units with rates subject to overrides | A cancelled document is built with the cancellation flag and, unless overridden, the negated stock quantity. The ledger service negates the quantity of a cancelled set once more (E-CTL-STOCK-446), so the set reverses only when the caller overrides `actual_qty` with the quantity signed as at submission. |

**Evidence** [stock_controller.py L1567–1591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1567-L1591) `StockController.get_sl_entries`; [stock_ledger.py L287–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L287-L303) `make_sl_entries`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-077"></a>

### E-CTL-STOCK-077 · Cancellation tracking compatibility

`state` · trigger `called-by:StockController.get_sl_entries` · applies to Stock transactions · confidence high

Emit a deprecation warning and copy populated serial and batch fields from the detail into the movement, overriding earlier values. Leave absent fields untouched.

**Conditions**

- The voucher has cancelled status.

**Evidence** [stock_controller.py L1593–1602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1593-L1602) `StockController.get_sl_entries`

---

<a id="e-ctl-stock-078"></a>

### E-CTL-STOCK-078 · Apply landed charges

`state` · trigger `called-by:StockController.set_landed_cost_voucher_amount` · applies to Stock transactions · confidence high

Set the landed cost voucher amount on every item row in memory to the matched total, or zero without a match. Persist the matched cost center immediately only when the row has none and the matched value is populated. The amount itself is not saved here.

**Conditions**

- A cost center write requires both a blank row center and a nonempty matched center.

**Edge cases**

- The amount is assigned in memory, so persisting it is left to the caller. The landed cost voucher calls this on each listed receipt, then recalculates Subcontracting Receipt amounts or the valuation rate of other receipts.

**Evidence** [stock_controller.py L1604–1610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1604-L1610) `StockController.set_landed_cost_voucher_amount`; [landed_cost_voucher.py L507–521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L507-L521) `LandedCostVoucher.update_landed_cost`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-079"></a>

### E-CTL-STOCK-079 · Aggregate landed costs

`calculation` · trigger `called-by:StockController.get_landed_cost_by_receipt_row` · applies to Stock transactions · confidence high

Group by Stock Entry detail for Stock Entry and Purchase Receipt detail otherwise. Return each detail's summed charges with the maximum cost center in database order.

**Conditions**

- Submitted Landed Cost Item records refer to the current document number.

**Formula**

Amount = sum of applicable charges. Cost center = maximum cost center.

**Evidence** [stock_controller.py L1612–1625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1612-L1625) `StockController.get_landed_cost_by_receipt_row`

---

<a id="e-ctl-stock-080"></a>

### E-CTL-STOCK-080 · Landed cost eligibility

`validation` · trigger `called-by:StockController.has_landed_cost_amount` · applies to Stock transactions · confidence high

Recognize landed cost when any main item amount is nonzero, including a negative value. Skip account allocation without such an item or without submitted Landed Cost Purchase Receipt links to this receipt.

**Conditions**

- At least one nonzero landed amount and a submitted receipt link are required.

**Evidence** [stock_controller.py L1627–1632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1627-L1632) `StockController.has_landed_cost_amount`; [stock_controller.py L1634–1645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1634-L1645) `StockController.get_item_account_wise_lcv_entries`

---

<a id="e-ctl-stock-081"></a>

### E-CTL-STOCK-081 · Landed cost grouping

`data-model` · trigger `called-by:StockController.get_item_account_wise_lcv_entries` · applies to Stock transactions · confidence high

Group by item and Stock Entry detail for Stock Entry or purchase receipt detail otherwise, then by expense account and ordered dimension values derived from tax and item. Manual distribution uses applicable charges as weight. Otherwise normalize the distribution label to a field name. Sum that field across all voucher items, including other receipts. Dimensions comprise cost center, project and configured accounting dimensions. For each field take the tax value, then the item value, then null.

**Conditions**

- For each linked landed cost voucher, include only allocation rows referencing the current receipt.

**Edge cases**

- The vouchers visited come from the Landed Cost Purchase Receipt rows of this receipt without removing repeated voucher names.

**Evidence** [stock_controller.py L1647–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1647-L1684) `StockController.get_item_account_wise_lcv_entries`; [landed_cost_voucher.py L759–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L759-L764) `get_lcv_dimension_fields`; [landed_cost_voucher.py L767–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L767-L770) `get_row_dimensions`

---

<a id="e-ctl-stock-082"></a>

### E-CTL-STOCK-082 · Allocate each landed cost tax

`calculation` · trigger `called-by:StockController.get_item_account_wise_lcv_entries` · applies to Stock transactions · confidence high

Accumulate each tax's amount and base amount separately by account and dimensions. With positive total weight prorate each by the item share. Otherwise add full applicable charges in base and divide by tax exchange rate, defaulting a falsy rate to one, for the other amount. Return lists of grouped records per item and receipt detail without explicit rounding.

**Conditions**

- A voucher item references this receipt and the voucher has tax rows.

**Edge cases**

- In the fallback without a positive total weight, every tax row adds the whole applicable charges of the item, so several tax rows multiply the charge.
- A missing exchange rate counts as one in the fallback only.

**Formula**

Positive total allocation = tax amount × item weight / total weight in each currency. Fallback amount = applicable charges / effective exchange rate.

**Evidence** [stock_controller.py L1667–1704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1667-L1704) `StockController.get_item_account_wise_lcv_entries`

---

<a id="e-ctl-stock-083"></a>

### E-CTL-STOCK-083 · Dimension validation scope

`validation` · trigger `validate` · applies to Stock transactions · confidence high

Validate required inventory dimensions separately on each populated items, packed items and supplied items table. Cancellation and invoices without stock updating bypass the checks.

**Conditions**

- Status is below 2. Sales Invoice and Purchase Invoice must update stock.

**Evidence** [stock_controller.py L1706–1716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1706-L1716) `StockController.validate_inventory_dimension_mandatory`

---

<a id="e-ctl-stock-084"></a>

### E-CTL-STOCK-084 · Exclude service rows

`validation` · trigger `called-by:StockController.validate_mandatory_dimensions_in_table` · applies to Stock transactions · confidence high

For each dimension retrieve mandatory field conditions and validate every row except those with an item code whose cached Item is not stocked. Missing item codes do not grant this exemption. No dimensions means no row checks. Select dimensions for this type or all types that are required or have a nonblank backend condition. For unconditional requirements, the ordinary source requires a source warehouse on Stock Entry Detail, a reference name on Subcontracting Receipt Supplied Item, or a linked parent detail on Packed Item under Delivery Note, Sales Invoice or POS Invoice. Other types have no source restriction. For conditional requirements use the trimmed backend expression instead.

**Conditions**

- The first row's child type has mandatory inventory dimensions.

**Evidence** [stock_controller.py L1718–1729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1718-L1729) `StockController.validate_mandatory_dimensions_in_table`; [stock_controller.py L1731–1733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1731-L1733) `StockController.is_service_item_row`; [inventory_dimension.py L450–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L450-L458) `get_mandatory_inventory_dimensions`; [inventory_dimension.py L461–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L461-L475) `get_mandatory_dimension_fields`; [inventory_dimension.py L433–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L433-L437) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-085"></a>

### E-CTL-STOCK-085 · Conditional dimension requirement

`validation` · trigger `called-by:StockController.validate_mandatory_dimension_row` · applies to Stock transactions · confidence high

Evaluate a supplied condition with the row as `doc` and voucher as `parent`. Skip absent schema fields, populated values and false conditions. Purchase Receipt and Purchase Invoice items also require the rejected field under the source condition with positive rejected quantity. Test destination fields for Stock Entry Detail with a target warehouse and Delivery Note or Sales Invoice items with internal customer equal to one. Test source-prefixed fields for Purchase Receipt or Purchase Invoice items with internal supplier equal to one. Combine these transfer tests with any conditional backend requirement.

**Conditions**

- The child schema contains the field, its value is empty and the requirement is unconditional or evaluates true.

**Refused when**

- If a required dimension value remains blank, refuse and identify the row, field label and dimension.

**Evidence** [stock_controller.py L1735–1749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1735-L1749) `StockController.validate_mandatory_dimension_row`; [inventory_dimension.py L440–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L440-L446) `<module>`; [inventory_dimension.py L461–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L461-L475) `get_mandatory_dimension_fields`; [inventory_dimension.py L478–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L478-L479) `join_conditions`

---

<a id="e-ctl-stock-086"></a>

### E-CTL-STOCK-086 · Rejected inventory dimensions

`defaulting` · trigger `called-by:StockController.update_inventory_dimensions` · applies to Stock transactions · confidence high

After common evaluation under [E-CTL-STOCK-414](/kb/rules/e-ctl-stock-4/#e-ctl-stock-414), copy the rejection-prefixed source into the target and continue even if empty. This bypasses parent fallback.

**Conditions**

- A Purchase Invoice or Purchase Receipt has a rejected warehouse matching the ledger warehouse.

**Evidence** [stock_controller.py L1751–1768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1751-L1768) `StockController.update_inventory_dimensions`

---

<a id="e-ctl-stock-087"></a>

### E-CTL-STOCK-087 · Directional inventory dimensions

`defaulting` · trigger `called-by:StockController.update_inventory_dimensions` · applies to Stock transactions · confidence high

Purchase Invoice and Purchase Receipt take the plain field for positive nonreturns or negative returns, otherwise the field with the `from_` prefix. Sales Invoice and Delivery Note take the plain field for negative nonreturns or positive returns, otherwise the field with the `to_` prefix. A Stock Entry takes the plain field for any nonzero movement, except that a positive movement into its target warehouse uses the `to_` prefix once and takes no later fallback. Other types copy a populated plain field only. In the prefixed fallback the prefix is added even when the field name already starts with it, and an empty result falls back to the plain field. For purchases that fallback covers negative nonreturns, positive returns and zero. For sales documents it covers positive nonreturns, negative returns and zero. For Stock Entry only a zero movement reaches it.

**Conditions**

- The rejected branch did not take precedence.

**Edge cases**

- A field name that already starts with the prefix is prefixed again in the fallback lookup. Only the positive Stock Entry target path guards against that.

**Evidence** [stock_controller.py L1770–1816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1770-L1816) `StockController.update_inventory_dimensions`

---

<a id="e-ctl-stock-088"></a>

### E-CTL-STOCK-088 · Inherit missing dimensions

`defaulting` · trigger `called-by:StockController.update_inventory_dimensions` · applies to Stock transactions · confidence high

Try the named parent value first. If empty, find the first parent field whose options match that configured name and use its populated value. On a submitted voucher a value found this way is also saved into the plain source field of the row, whichever direction the movement took. Otherwise the stored row is left alone.

**Conditions**

- The ledger dimension is empty after row resolution and `fetch_from_parent` is configured.

**Evidence** [stock_controller.py L1818–1836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1818-L1836) `StockController.update_inventory_dimensions`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-089"></a>

### E-CTL-STOCK-089 · Submit movements before reservation checks

`posting` · trigger `called-by:StockController.make_sl_entries` · applies to Stock transactions · confidence high

Send the movement list to stock posting with negative stock and landed cost options both defaulting off. Then refresh batch quantities with voucher identity, status and landed cost flag. Only then validate reserved batches. For matching voucher type and number take bundles with status above draft, summing child quantities with populated batch by batch. With no batches skip the refresh. Otherwise lock each Batch, read current quantity or zero and add the batch sum rounded at Batch quantity precision, subtracting instead on cancellation. Persist this result before reservation validation. Landed cost processing bypasses the negative result check.

**Steps**

1. Post the supplied movements.
2. Refresh the voucher's batch quantities.
3. Validate reserved batches.

**Refused when**

- Outside landed cost processing a negative result blocks the write and requests batch recalculation or a receipt.

**Porting notes**

- A later reservation refusal relies on transaction rollback.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Incoming movements | Outgoing movements | Quantities and rates in caller entries | Pass the current document status to batch refresh. |

**Evidence** [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [serial_batch_bundle.py L1777–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1777-L1790) `update_batch_qty`; [serial_batch_bundle.py L1793–1798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1793-L1798) `get_batch_current_qty`; [serial_batch_bundle.py L1801–1808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1801-L1808) `throw_negative_batch_validation`; [serial_batch_bundle.py L1811–1831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1811-L1831) `get_batchwise_qty`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-090"></a>

### E-CTL-STOCK-090 · Outstanding third party reservations

`calculation` · trigger `called-by:StockController.validate_reserved_batches` · applies to Stock transactions · confidence high

For each matched batch and warehouse exclude own voucher numbers. Accumulate even negative outstanding quantities but retain only positive contributors for the conflict description. Other types or an empty outward set bypass checking. The stock reservation switch defaults off.

**Conditions**

- Reservations are enabled and outward batch pairs exist for Delivery Note, Sales Invoice, Stock Entry, Stock Reconciliation, Purchase Receipt or Purchase Invoice.

**Settings**

- Stock Settings `enable_stock_reservation` activates this protection.

**Formula**

Reserved amount per pair = sum of quantity less delivered quantity after exclusions.

**Evidence** [stock_controller.py L1849–1882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1849-L1882) `StockController.validate_reserved_batches`; [stock_settings.json L329–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L329-L334) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-091"></a>

### E-CTL-STOCK-091 · Protect future batch availability

`validation` · trigger `called-by:StockController.validate_reserved_batches` · applies to Stock transactions · confidence high

Starting at the later of now and voucher posting time, compare the lowest batch quantity with the reserved amount, rounding both at entry precision. Equality passes. Identify distinct positive reservation vouchers in first seen order.

**Conditions**

- Outstanding quantity rounds above zero at Serial and Batch Entry quantity precision.

**Refused when**

- When the minimum is below reservations, block this voucher and identify the batch, warehouse and reserving vouchers.

**Porting notes**

- The lowest later batch quantity is computed as described in [E-CTL-STOCK-186](/kb/rules/e-ctl-stock-2/#e-ctl-stock-186).

**Evidence** [stock_controller.py L1883–1912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1883-L1912) `StockController.validate_reserved_batches`

---

<a id="e-ctl-stock-092"></a>

### E-CTL-STOCK-092 · Own reservation exemption

`data-model` · trigger `called-by:StockController.get_own_vouchers` · applies to Stock transactions · confidence high

Stock Entry applies all populated header Work Order and Subcontracting Inward Order references to every pair. For Sales Invoice use each row's `sales_order` and for Delivery Note its `against_sales_order`. Packed rows inherit their parent's set. Exempt only the intersection across all consuming rows. Unmapped types and missing rows contribute empty sets.

**Conditions**

- The controller has outward detail sets by batch and warehouse.

**Evidence** [stock_controller.py L1914–1936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1914-L1936) `StockController.get_own_vouchers`

---

<a id="e-ctl-stock-093"></a>

### E-CTL-STOCK-093 · Identify net batch issues

`calculation` · trigger `called-by:StockController.get_outward_batch_rows` · applies to Stock transactions · confidence high

Sum signed child quantities by batch, warehouse and voucher detail. Collect detail names with negative subtotals. Keep those sets only for pairs whose combined quantity rounds negative at entry quantity precision. No separate cancellation filter is applied.

**Conditions**

- Submitted bundles match this voucher and their bundle children have nonempty batch numbers.

**Formula**

Pair movement = sum of detail subtotals including receipts.

**Evidence** [stock_controller.py L1938–1967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1938-L1967) `StockController.get_outward_batch_rows`

---

<a id="e-ctl-stock-094"></a>

### E-CTL-STOCK-094 · Reservation batch rows

`data-model` · trigger `called-by:StockController.get_reserved_batches` · applies to Stock transactions · confidence high

Join submitted Stock Reservation Entries to children by parent name and restrict to requested batches. Return child batch, quantity and delivered quantity with voucher type, number and reservation warehouse. No status text or outstanding balance filter is applied.

**Conditions**

- Only submitted reservations with children in the requested batches qualify.

**Evidence** [stock_controller.py L1969–1986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1969-L1986) `StockController.get_reserved_batches`

---

<a id="e-ctl-stock-095"></a>

### E-CTL-STOCK-095 · Cancel accounting with exchange cleanup

`posting` · trigger `on_cancel` · applies to Stock transactions · confidence high

Outside reposting, cancel the submitted exchange gain or loss journals linked to the voucher. This acts only for Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry. Then run stock accounting only if any GL Entry exists for this voucher type and number, whatever its cancellation flag.

**Conditions**

- The cancellation helper runs. Exchange cleanup requires `from_repost` to be false.

**Edge cases**

- Stock documents such as receipts and delivery notes get no journal cleanup from this call.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Original credit accounts | Original debit accounts | Existing voucher and exchange journal entries | Exchange cleanup is skipped on repost. Voucher reversal follows E-CTL-STOCK-016. |

**Evidence** [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `StockController.make_gl_entries_on_cancel`; [utils.py L872–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L872-L894) `cancel_exchange_gain_loss_journal`

---

<a id="e-ctl-stock-096"></a>

### E-CTL-STOCK-096 · Serialized main items

`data-model` · trigger `called-by:StockController.get_serialized_items` · applies to Stock transactions · confidence high

Deduplicate main item codes and select Item names with serial tracking enabled among those codes. Return an empty list without codes.

**Conditions**

- Only serialized Item masters among the distinct main item codes qualify.

**Open questions**

- No caller of this method was found by searching the source tree. It may be unused or called dynamically.

**Evidence** [stock_controller.py L1998–2008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1998-L2008) `StockController.get_serialized_items`

---

<a id="e-ctl-stock-097"></a>

### E-CTL-STOCK-097 · Validate unique warehouses

`validation` · trigger `called-by:StockController.validate_warehouse` · applies to Stock transactions · confidence high

Collect distinct populated ordinary, target and `from_warehouse` values from main and packed rows. For each call the disabled, company and group warehouse helpers in that order. This method does not inspect the group helper's return value. A warehouse without an assigned company passes the company comparison.

**Conditions**

- A nonempty ordinary, target or from warehouse appears on a main or packed row.

**Refused when**

- Reject a disabled warehouse and identify it as unavailable.
- When the warehouse has a company different from the document company, refuse and identify the warehouse and expected company.
- Reject a group warehouse and request a nongroup location.

**Evidence** [stock_controller.py L2010–2028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2010-L2028) `StockController.validate_warehouse`; [utils.py L669–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L669-L675) `validate_disabled_warehouse`; [utils.py L644–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L650) `validate_warehouse_company`; [utils.py L653–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L653-L666) `is_group_warehouse`

---

<a id="e-ctl-stock-098"></a>

### E-CTL-STOCK-098 · Net Delivery Note billing basis

`calculation` · trigger `called-by:StockController.update_billing_percentage` · applies to Delivery Note · confidence high

Sum line amounts. For comparison, divide returned stock units by conversion factor or one, round at row quantity precision, multiply by rate and sum. Only if returned value is strictly smaller than total amount replace the ordinary reference amount with the net expression. That expression lacks the comparison's explicit rounding and zero divisor fallback.

**Conditions**

- The voucher is a Delivery Note.

**Steps**

1. Calculate returned transaction units with a fallback factor and row quantity precision.
2. Compare total returned value with line amounts.
3. Use a net row reference only for a strict partial return by value.

**Formula**

Net reference = amount − (`returned_qty` / `conversion_factor`) × rate.

**Evidence** [stock_controller.py L2030–2049](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2030-L2049) `StockController.update_billing_percentage`

---

<a id="e-ctl-stock-099"></a>

### E-CTL-STOCK-099 · Refresh billed percentage

`state` · trigger `called-by:StockController.update_billing_percentage` · applies to Delivery Note, Purchase Order · confidence high

For a Delivery Note return linked to its original, request a billing percentage with the optional settled quantity. Otherwise supply no explicit percentage. Ask the percentage updater to compare child `billed_amt` against the chosen reference and store `per_billed` on the parent. Modification updates default on. Reuse the current document only on request. Apply the completion adjustment and refresh the target status before notifying on persistence. Skip an unchanged write when modification updates are disabled. See [E-CTL-STOCK-382](/kb/rules/e-ctl-stock-4/#e-ctl-stock-382) and [E-CTL-STOCK-383](/kb/rules/e-ctl-stock-4/#e-ctl-stock-383).

**Conditions**

- A specific return percentage requires a return Delivery Note and original link. Reuse requires the caller option.

**Edge cases**

- Sales Order replaces this method with its own version, so the shared one does not serve it.

**Evidence** [stock_controller.py L2030–2035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2030-L2035) `StockController.update_billing_percentage`; [stock_controller.py L2050–2068](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2050-L2068) `StockController.update_billing_percentage`; [status_updater.py L787–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L787-L830) `StatusUpdater._update_percent_field`; [sales_order.py L860–873](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L860-L873) `SalesOrder.update_billing_percentage`

---

<a id="e-ctl-stock-100"></a>

### E-CTL-STOCK-100 · Determine inspection requirement

`validation` · trigger `validate` · applies to Stock transactions · confidence high

Validate the inspection reference on every main row before exemptions. Purchase Receipt, Purchase Invoice and Subcontracting Receipt use the Item purchase inspection flag. Sales Invoice and Delivery Note use its delivery flag. Stock Entry uses the purpose test in [E-CTL-STOCK-002](/kb/rules/e-ctl-stock-1/#e-ctl-stock-002). Skip secondary rows under [E-CTL-STOCK-001](/kb/rules/e-ctl-stock-1/#e-ctl-stock-001) after reference checking.

**Conditions**

- Validation excludes returns. Stock Entry requires its inspection flag, Sales Invoice and Purchase Invoice must update stock, and unlisted types are skipped.

**Settings**

- Item `inspection_required_before_purchase` and `inspection_required_before_delivery` select rows by direction.

**Evidence** [stock_controller.py L2070–2102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2070-L2102) `StockController.validate_inspection`; [stock_controller.py L148–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L148-L149) `StockController.validate`

---

<a id="e-ctl-stock-101"></a>

### E-CTL-STOCK-101 · Enforce required inspections

`validation` · trigger `validate` · applies to Stock transactions · confidence high

Permit later inspection when configured on Purchase Receipt, Purchase Invoice, Sales Invoice, Delivery Note and Subcontracting Receipt. Otherwise check presence and, on submitted status only, check submission then acceptance. Stock Entry has no later inspection bypass here. Deferral defaults off.

**Conditions**

- The item requires inspection and is not exempt as secondary.

**Settings**

- Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery` defers the listed checks.

**Evidence** [stock_controller.py L2101–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2101-L2119) `StockController.validate_inspection`; [stock_settings.json L485–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L485-L489) `<module>`

---

<a id="e-ctl-stock-102"></a>

### E-CTL-STOCK-102 · Missing inspection

`validation` · trigger `called-by:StockController.validate_inspection` · applies to Stock transactions · confidence high

Show a blue warning identifying item and row outside submitted status. A populated inspection passes the presence test.

**Conditions**

- The required row has no quality inspection.

**Refused when**

- On submission a missing inspection stops processing and identifies the row and item requiring inspection.

**Evidence** [stock_controller.py L2121–2130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2121-L2130) `StockController.validate_qi_presence`

---

<a id="e-ctl-stock-103"></a>

### E-CTL-STOCK-103 · Inspection submission

`validation` · trigger `called-by:StockController.validate_inspection` · applies to Stock transactions · confidence high

Under Stop refuse the transaction. Otherwise show an orange alert identifying the row, inspection and item. A submitted inspection passes silently. The configured default is Stop.

**Conditions**

- The voucher is submitted and the linked inspection's database status number differs from 1.
- Only Stop blocks submission. Other responses generate an alert.
- Only required, nonexempt rows without permitted deferral reach this check after presence validation.

**Settings**

- Stock Settings `action_if_quality_inspection_is_not_submitted` selects Stop or warning.

**Refused when**

- Under Stop block a non-submitted inspection and tell the user which linked inspection needs submission.

**Evidence** [stock_controller.py L2132–2145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2132-L2145) `StockController.validate_qi_submission`; [stock_controller.py L2117–2118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2117-L2118) `StockController.validate_inspection`; [stock_settings.json L132–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L132-L136) `<module>`; [stock_controller.py L2101–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2101-L2119) `StockController.validate_inspection`

---

<a id="e-ctl-stock-104"></a>

### E-CTL-STOCK-104 · Inspection acceptance

`validation` · trigger `called-by:StockController.validate_inspection` · applies to Stock transactions · confidence high

Treat every other status as rejection. Under Stop refuse, otherwise alert in orange with the linked inspection and item. Acceptance passes silently. The configured default is Stop.

**Conditions**

- The voucher is submitted and the inspection status differs from Accepted.
- Only Stop blocks submission. Other responses generate an alert.
- Only required, nonexempt rows without permitted deferral reach this check after presence validation.

**Settings**

- Stock Settings `action_if_quality_inspection_is_rejected` selects Stop or warning.

**Refused when**

- Under Stop an unaccepted inspection blocks the row with the item and rejected inspection identified.

**Evidence** [stock_controller.py L2147–2160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2147-L2160) `StockController.validate_qi_rejection`; [stock_controller.py L2117–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2117-L2119) `StockController.validate_inspection`; [stock_settings.json L269–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L269-L273) `<module>`; [stock_controller.py L2101–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2101-L2119) `StockController.validate_inspection`

---

<a id="e-ctl-stock-105"></a>

### E-CTL-STOCK-105 · Refresh blanket orders

`state` · trigger `called-by:StockController.update_blanket_order` · applies to Stock transactions · confidence high

Union populated item blanket order names with caller extras. Load each distinct order in sorted order under an update lock and refresh ordered quantity. An empty set causes no writes. For Selling use submitted Sales Orders, otherwise submitted Purchase Orders. Join rows referencing this blanket order to their parents and sum stock quantity by item, substituting delivered sales or received purchase quantity (null as zero) times conversion factor for Stopped or Closed orders. Persist that total on every blanket row with zero for missing items.

**Conditions**

- Process each distinct referenced or explicitly supplied blanket order.

**Edge cases**

- Purchase Order and Sales Order call this from their own lifecycle actions, and the shared item update passes the orders referenced before the edit.

**Porting notes**

- Retain deterministic lock order.

**Evidence** [stock_controller.py L2162–2166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2162-L2166) `StockController.update_blanket_order`; [blanket_order.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L24-L24) `<module>`; [blanket_order.py L286–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L286-L311) `BlanketOrder.update_ordered_qty`; [accounts_controller.py L5466–5472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5466-L5472) `<module>`

---

<a id="e-ctl-stock-106"></a>

### E-CTL-STOCK-106 · Permit customer supplied zero value

`defaulting` · trigger `validate` · applies to Stock transactions · confidence high

Enable zero valuation on its main row. Do not change the rate or clear existing permission on other items.

**Conditions**

- The cached Item marks the part as customer provided.

**Evidence** [stock_controller.py L2168–2172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2168-L2172) `StockController.validate_customer_provided_item`

---

<a id="e-ctl-stock-107"></a>

### E-CTL-STOCK-107 · Stock unit rate

`calculation` · trigger `validate` · applies to Stock transactions · confidence high

Set the stock unit rate of each main item by dividing its transaction rate by the conversion factor. Substitute one for any falsy divisor and apply no explicit rounding. Skip other types.

**Conditions**

- The voucher is a Purchase Receipt, Purchase Invoice, Purchase Order, Sales Invoice, Sales Order, Delivery Note or Quotation.

**Formula**

`stock_uom_rate` = rate / effective conversion factor.

**Evidence** [stock_controller.py L2174–2185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2174-L2185) `StockController.set_rate_of_stock_uom`

---

<a id="e-ctl-stock-108"></a>

### E-CTL-STOCK-108 · Internal transfer sequence

`validation` · trigger `validate` · applies to Sales Invoice, Delivery Note, Purchase Invoice, Purchase Receipt · confidence high

On internal transfers validate transit warehouses, currency, packing and posting time in order. Check received quantity only for a submitted nonreturn with internal supplier flag. On other transfers invoke warehouse cleanup instead. The internal test requires the party to represent this same company and the internal customer flag on sales documents or internal supplier flag on purchase documents. Cleanup runs only when the internal party test fails. A qualifying internal transfer that skips the quantity check retains its links.

**Conditions**

- The document is Sales Invoice, Delivery Note, Purchase Invoice or Purchase Receipt.

**Steps**

1. Check transit warehouses and currency.
2. Check packing and the order of dispatch and receipt timestamps.
3. Validate quantity for submitted nonreturn internal suppliers only.

**Evidence** [stock_controller.py L2187–2198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2187-L2198) `StockController.validate_internal_transfer`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

---

<a id="e-ctl-stock-109"></a>

### E-CTL-STOCK-109 · Remove stale transit links

`state` · trigger `called-by:StockController.validate_internal_transfer_warehouse` · applies to Sales Invoice, Delivery Note, Purchase Invoice, Purchase Receipt · confidence high

Clear each populated item target and from warehouse in memory. Leave ordinary warehouse and already empty links unchanged.

**Conditions**

- A Sales Invoice, Delivery Note, Purchase Invoice or Purchase Receipt fails the internal transfer predicate.

**Evidence** [stock_controller.py L2200–2206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2200-L2206) `StockController.validate_internal_transfer_warehouse`; [stock_controller.py L2187–2189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2187-L2189) `StockController.validate_internal_transfer`; [stock_controller.py L2197–2198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2197-L2198) `StockController.validate_internal_transfer`

---

<a id="e-ctl-stock-110"></a>

### E-CTL-STOCK-110 · Dispatch transit destination

`validation` · trigger `called-by:StockController.validate_in_transit_warehouses` · applies to Stock transactions · confidence high

Require a target warehouse for every main item. A Sales Invoice without stock updating bypasses this requirement.

**Conditions**

- An internal Delivery Note or stock updating Sales Invoice is being checked. Drafts with `ignore_mandatory` bypass it.

**Refused when**

- Refuse each missing destination at the first failing row and request its target warehouse.

**Evidence** [stock_controller.py L2208–2218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2208-L2218) `StockController.validate_in_transit_warehouses`; [stock_controller.py L2187–2190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2187-L2190) `StockController.validate_internal_transfer`

---

<a id="e-ctl-stock-111"></a>

### E-CTL-STOCK-111 · Receipt transit source

`validation` · trigger `called-by:StockController.validate_in_transit_warehouses` · applies to Stock transactions · confidence high

Require the from warehouse on every main row. A Purchase Invoice without stock updating bypasses this check.

**Conditions**

- An internal Purchase Receipt or stock updating Purchase Invoice is being checked. Drafts with `ignore_mandatory` bypass it.

**Refused when**

- If a source is absent, refuse and identify the row needing the from warehouse.

**Evidence** [stock_controller.py L2208–2211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2208-L2211) `StockController.validate_in_transit_warehouses`; [stock_controller.py L2220–2227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2220-L2227) `StockController.validate_in_transit_warehouses`; [stock_controller.py L2187–2190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2187-L2190) `StockController.validate_internal_transfer`

---

<a id="e-ctl-stock-112"></a>

### E-CTL-STOCK-112 · Local transfer currency

`validation` · trigger `called-by:StockController.validate_multi_currency` · applies to Stock transactions · confidence high

Compare transaction currency directly to company currency. Matching currencies pass without further conversion checks.

**Conditions**

- The document is an internal transfer.

**Refused when**

- If they differ, stop and require the company's default currency.

**Evidence** [stock_controller.py L2229–2231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2229-L2231) `StockController.validate_multi_currency`; [stock_controller.py L2187–2191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2187-L2191) `StockController.validate_internal_transfer`

---

<a id="e-ctl-stock-113"></a>

### E-CTL-STOCK-113 · Packed internal sale

`validation` · trigger `called-by:StockController.validate_packed_items` · applies to Stock transactions · confidence high

Only an empty packing table passes for this invoice. This guard does not apply to other transfer types.

**Conditions**

- The document is an internal Sales Invoice.

**Refused when**

- If packed items exist, refuse the internal transfer and explain that packed goods are excluded.

**Evidence** [stock_controller.py L2233–2235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2233-L2235) `StockController.validate_packed_items`; [stock_controller.py L2187–2192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2187-L2192) `StockController.validate_internal_transfer`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-114"></a>

### E-CTL-STOCK-114 · Dispatch precedes receipt

`validation` · trigger `called-by:StockController.validate_internal_transfer_posting_datetime` · applies to Purchase Invoice, Purchase Receipt · confidence high

For Purchase Receipt use `inter_company_reference` to Delivery Note, for Purchase Invoice use `inter_company_invoice_reference` to Sales Invoice. Read an uncancelled source stock posting time and compare the combined receipt date and time. Missing links or timestamps and equal or later receipts pass. A stock receipt here means Purchase Receipt or Purchase Invoice with stock updating enabled for the invoice.

**Conditions**

- An internal stock receipt is not a return and has the relevant source link.

**Refused when**

- If receipt precedes dispatch, reject with both times and the source voucher.

**Evidence** [stock_controller.py L2237–2269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2237-L2269) `StockController.validate_internal_transfer_posting_datetime`; [stock_controller.py L2187–2193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2187-L2193) `StockController.validate_internal_transfer`; [accounts_controller.py L1839–1843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1843) `AccountsController.is_stock_receipt`

---

<a id="e-ctl-stock-115"></a>

### E-CTL-STOCK-115 · Internal receipt ceiling

`validation` · trigger `called-by:StockController.validate_internal_transfer_qty` · applies to Purchase Invoice, Purchase Receipt · confidence high

Cache the dispatch reference and compare received totals only for transferred keys. Use child quantity precision for received totals, the allowance increment and the resulting limit. Equality is allowed. No transfers means no check. Treat missing received totals as zero and skip the allowance increment when the setting is falsy. There is no separate stock update requirement here.

**Conditions**

- A submitted nonreturn internal supplier Purchase Invoice or Purchase Receipt has transferred quantities.

**Settings**

- Stock Settings `over_delivery_receipt_allowance` adds a percentage when nonzero.

**Refused when**

- When rounded received exceeds the limit, refuse with the item, permitted quantity and linked dispatch.

**Formula**

Limit = round(transferred + round(transferred × allowance / 100, precision), precision).

**Evidence** [stock_controller.py L2271–2309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2271-L2309) `StockController.validate_internal_transfer_qty`; [stock_controller.py L2195–2196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2195-L2196) `StockController.validate_internal_transfer`; [stock_controller.py L2187–2196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2187-L2196) `StockController.validate_internal_transfer`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`

---

<a id="e-ctl-stock-116"></a>

### E-CTL-STOCK-116 · Dispatch reference

`data-model` · trigger `called-by:StockController.get_inter_company_reference` · applies to Purchase Invoice, Purchase Receipt · confidence high

Purchase Receipt always uses its own intercompany reference. For other calls a return uses the intercompany invoice link on its original Purchase Invoice, otherwise use the current invoice link.

**Conditions**

- Purchase Receipt takes priority over the return test. The original invoice lookup applies only in the remaining return case.

**Evidence** [stock_controller.py L2311–2320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2311-L2320) `StockController.get_inter_company_reference`

---

<a id="e-ctl-stock-117"></a>

### E-CTL-STOCK-117 · Net dispatched quantity

`calculation` · trigger `called-by:StockController.get_item_wise_inter_transfer_qty` · applies to Purchase Invoice, Purchase Receipt · confidence high

Accumulate by dispatch detail name and item. Only Delivery Note supplies returned stock quantity and factor, with a falsy factor treated as one. For Sales Invoice the missing return contribution is zero. Expand Delivery Note components after aggregation.

**Conditions**

- The referenced Delivery Note for Purchase Receipt or Sales Invoice for Purchase Invoice is submitted.

**Formula**

Net dispatched = sum of row quantity − returned stock quantity / effective conversion factor.

**Evidence** [stock_controller.py L2322–2356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2322-L2356) `StockController.get_item_wise_inter_transfer_qty`

---

<a id="e-ctl-stock-118"></a>

### E-CTL-STOCK-118 · Replace dispatched product bundles

`calculation` · trigger `called-by:StockController.add_component_transfer_qty` · applies to Purchase Invoice, Purchase Receipt · confidence high

For each packed row of the Delivery Note whose parent detail is one of the dispatched rows, remove the parent detail and item key and add the pending component quantity under the packed row name and component code. Skip unmatched packed rows. The denominator is the parent stock quantity or, if falsy, its ordinary quantity, and a zero denominator gives zero. Otherwise the pending quantity is the packed quantity times the share of the parent not returned, less any component received quantity. The caller does not fetch a received quantity, so nothing is subtracted here. No explicit rounding applies.

**Conditions**

- A Packed Item belongs to the named Delivery Note and its parent detail matches a dispatched row.

**Formula**

Component total = sum of `get_pending_component_qty` results for the key.

**Evidence** [stock_controller.py L2358–2371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2358-L2371) `StockController.add_component_transfer_qty`; [delivery_note.py L2134–2140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2134-L2140) `get_pending_component_qty`

---

<a id="e-ctl-stock-119"></a>

### E-CTL-STOCK-119 · Aggregate internal receipts

`calculation` · trigger `called-by:StockController.get_item_wise_inter_received_qty` · applies to Purchase Invoice, Purchase Receipt · confidence high

Query by intercompany invoice and Sales Invoice item for Purchase Invoice, otherwise intercompany reference and Delivery Note item including packed detail. Prefer packed detail over ordinary reference in the key. Add signed row quantities by reference and item, including own submitted rows. Select other submitted documents. For Purchase Invoice also include their submitted returns, filling missing dispatch references from the invoice item they return.

**Conditions**

- Other items share the cached dispatch reference and exclude this voucher. Own items count only at submitted status.

**Formula**

Received = sum of matching other and eligible current quantities.

**Evidence** [stock_controller.py L2373–2397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2373-L2397) `StockController.get_item_wise_inter_received_qty`; [sales_invoice.py L3535–3556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3535-L3556) `get_inter_company_items`

---

<a id="e-ctl-stock-120"></a>

### E-CTL-STOCK-120 · Putaway check

`validation` · trigger `called-by:StockController.validate_putaway_capacity` · applies to Stock transactions · confidence high

Sum stock movements by item and nonempty warehouse and round at stock capacity precision. Compare positive net amounts to available space at the same precision. Use current date balance and floor free space at zero. Equality passes. Probe for one enabled rule before computing movements. With positive pairs fetch enabled rules by independent item and warehouse lists and keep only exact pair matches.

**Conditions**

- At least one enabled Putaway Rule exists. Only item and warehouse pairs with positive rounded net receipts and a matching enabled rule qualify.

**Steps**

1. For Stock Entry subtract numeric transfer units at source and add them at target. For Subcontracting Receipt subtract consumption at the supplier and add accepted and rejected quantities times conversion factor at their respective destinations.
2. On buying rows convert accepted and nonzero rejected quantities separately at stock quantity precision. Subtract accepted stock at a populated source. Instead subtract the combined units converted once for a Purchase Receipt or stock-updating Purchase Invoice with internal supplier representing the same company, nonzero converted rejection and either no main bundle or a rejected bundle.
3. On sales subtract stock units at source and add them at any target. Replace enabled Product Bundle parents with packed rows matching both parent detail and item. Use packed quantity directly and packed warehouse or parent fallback. Cache bundle membership by item for the document.

**Settings**

- Putaway Rule `disable` excludes a rule and `stock_capacity` sets its limit.

**Refused when**

- On excess, reject with receipt quantity, item, warehouse and free capacity and suggest reducing quantity or changing the rule.

**Formula**

Free space = max(stock capacity − current balance, zero).

**Evidence** [stock_controller.py L2399–2402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2399-L2402) `StockController.validate_putaway_capacity`; [putaway_rule.py L533–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L533-L551) `validate_putaway_capacity`; [putaway_rule.py L554–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L554-L565) `get_enabled_putaway_rules`; [putaway_rule.py L122–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L122-L128) `_get_available_putaway_capacity`; [putaway_rule.py L568–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L568-L578) `_prepare_over_receipt_message`; [stock_entry.py L3364–3371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3364-L3371) `StockEntry.get_stock_movements`; [subcontracting_receipt.py L241–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L241-L250) `SubcontractingReceipt.get_stock_movements`; [buying_controller.py L1663–1677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1663-L1677) `BuyingController.get_stock_movements`; [buying_controller.py L1571–1579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1571-L1579) `BuyingController.get_received_stock_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_controller.py L1414–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1414-L1423) `BuyingController`; [accounts_controller.py L1839–1843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1843) `AccountsController.is_stock_receipt`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [selling_controller.py L525–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L525-L582) `SellingController.get_item_list`; [selling_controller.py L584–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L584-L610) `SellingController`; [selling_controller.py L852–860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L852-L860) `SellingController.get_stock_movements`

---
