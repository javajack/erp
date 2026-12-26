---
title: "E-ACC-RPT-OTHER: rules 121 to 240"
description: "Rule catalogue for Registers, margin, tax and other accounting reports, part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Registers, margin, tax and other accounting reports](/kb/accounting/e-acc-rpt-other/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-rpt-other-121"></a>

### E-ACC-RPT-OTHER-121 · Drop-ship rate from the purchase order when not yet invoiced

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

Sales order lines that got no rate from supplier invoices take it from their submitted Purchase Order lines: summed base net amount over summed stock quantity, or 0 when the quantity is zero.

**Formula**

rate = sum(base_net_amount) / sum(stock_qty)

**Evidence** [gross_profit.py L1026–1052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1026-L1052) `GrossProfitGenerator.load_drop_ship_order_rates`

**Tests cited** `TestGrossProfit.test_drop_ship_not_yet_billed_by_supplier`

---

<a id="e-acc-rpt-other-122"></a>

### E-ACC-RPT-OTHER-122 · Drop-ship buying amount of a line

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

A line whose sales order line has a drop-ship rate costs its quantity times that rate. With no rate recorded the lookup returns nothing so that other costing applies.

**Evidence** [gross_profit.py L1054–1058](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1054-L1058) `GrossProfitGenerator.get_drop_ship_buying_amount`

---

<a id="e-acc-rpt-other-123"></a>

### E-ACC-RPT-OTHER-123 · Average incoming rate from sales order deliveries

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

The rate is the quantity-weighted incoming rate of submitted Delivery Note lines of the same item, sales order and order line: the sum of stock quantity times `incoming_rate` over the summed stock quantity. It is 0 when there are no such lines or the quantity nets to zero.

**Formula**

rate = sum(stock_qty * incoming_rate) / sum(stock_qty)

**Evidence** [gross_profit.py L1060–1079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1060-L1079) `GrossProfitGenerator.get_buying_amount_from_so_dn`

---

<a id="e-acc-rpt-other-124"></a>

### E-ACC-RPT-OTHER-124 · Incoming rate at the line date

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

The valuation engine is asked for the incoming rate using the line values, the voucher type and number of the line, the company, the item, the serial and batch bundle when present, and with zero valuation allowed. Results are cached per item, warehouse, posting date, posting time and bundle.

**Porting notes**

- The cache key omits the voucher, so lines with the same key share one rate.

**Evidence** [gross_profit.py L1081–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1081-L1101) `GrossProfitGenerator.get_average_buying_rate`

---

<a id="e-acc-rpt-other-125"></a>

### E-ACC-RPT-OTHER-125 · Last purchase rate for non-stock items

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

The last purchase rate is the base net rate per stock unit (rate divided by conversion factor) on the newest submitted, non-return Purchase Invoice dated on or before `to_date` for the item, filtered by project and cost center when the sales line has them; 0 when none. It is cached per item, project and cost center.

**Formula**

rate = base_net_rate / conversion_factor

**Evidence** [gross_profit.py L1103–1108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1103-L1108) `GrossProfitGenerator.get_last_purchase_rate`; [gross_profit.py L1110–1137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1110-L1137) `GrossProfitGenerator.query_last_purchase_rate`

---

<a id="e-acc-rpt-other-126"></a>

### E-ACC-RPT-OTHER-126 · Which invoice lines are loaded

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

Lines are loaded in two passes. The first takes non-return invoices and, when `include_returned_invoices` is ticked, also returns that are not made against any invoice. The second takes returns that are against an invoice, but only when that original invoice is not already among the loaded ones.

**Edge cases**

- A return against an invoice that is in the result is netted into it rather than listed separately.

**Evidence** [gross_profit.py L1139–1164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1139-L1164) `GrossProfitGenerator.load_invoice_items`; [gross_profit.py L1315–1316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1315-L1316) `GrossProfitGenerator.prepare_vouchers_to_ignore`

**Tests cited** `TestGrossProfit.test_standalone_cr_notes`

---

<a id="e-acc-rpt-other-127"></a>

### E-ACC-RPT-OTHER-127 · Base invoice line query

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

Only submitted Sales Invoices that are not opening entries are read, joined to their lines and the Item master, with user permission conditions on Sales Invoice. The line project falls back to the invoice project, the quantity is the stock quantity (`stock_qty`), and the warehouse of a linked delivery note line is carried as delivered warehouse. Results are newest first by posting date and time.

**Evidence** [gross_profit.py L1166–1254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1166-L1254) `GrossProfitGenerator.prepare_invoice_query`

**Tests cited** `TestGrossProfit.test_restricted_user_sees_only_permitted_customers`, `TestGrossProfit.test_project_group_uses_item_project`

---

<a id="e-acc-rpt-other-128"></a>

### E-ACC-RPT-OTHER-128 · Sales person and payment term expansion

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

When grouped by Sales Person, each line is repeated per sales team member and carries the allocated amount, the allocated percentage of the line base net amount. When grouped by Payment Term, lines are joined to the payment schedule of non-return invoices; returns are labelled Sales Return and invoices with no schedule No Terms.

**Formula**

allocated = allocated_percentage * base_net_amount / 100

**Evidence** [gross_profit.py L1225–1248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1225-L1248) `GrossProfitGenerator.prepare_invoice_query`

---

<a id="e-acc-rpt-other-129"></a>

### E-ACC-RPT-OTHER-129 · Header and item filters of Gross Profit

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

Company, date range (inclusive), single invoice and item code filters narrow the lines. `item_group` includes its sub-groups, `sales_person` keeps invoices whose sales team includes the person, and `warehouse` includes the warehouses below it in the tree.

**Evidence** [gross_profit.py L1256–1285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1256-L1285) `GrossProfitGenerator.apply_common_filters`; [gross_profit.py L1304–1313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1304-L1313) `GrossProfitGenerator.apply_common_filters`; [stock_ledger.py L899–910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L899-L910) `get_item_group_condition`

---

<a id="e-acc-rpt-other-130"></a>

### E-ACC-RPT-OTHER-130 · Cost center, project and dimension filters

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

`cost_center` and `project` arrive as lists and are matched on the invoice line, cost centers including their children. Each accounting dimension filter is also matched on the line, including children for tree dimensions.

**Evidence** [gross_profit.py L1287–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1287-L1302) `GrossProfitGenerator.apply_common_filters`

---

<a id="e-acc-rpt-other-131"></a>

### E-ACC-RPT-OTHER-131 · Delivery note cost figures per invoice line

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

For the loaded invoices, submitted Delivery Note lines made from them are summed per invoice line (`si_detail`): total incoming value (stock quantity times incoming rate) and total stock quantity.

**Evidence** [gross_profit.py L1318–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1318-L1343) `GrossProfitGenerator.get_delivery_notes`

---

<a id="e-acc-rpt-other-132"></a>

### E-ACC-RPT-OTHER-132 · Invoice tree

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

For invoice grouping, lines are arranged under one header row per invoice, the lines at indent 1. When a line item has packed items on that Sales Invoice, one child row per packed item follows it one level deeper.

**Evidence** [gross_profit.py L1345–1370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1345-L1370) `GrossProfitGenerator.group_items_by_invoice`

---

<a id="e-acc-rpt-other-133"></a>

### E-ACC-RPT-OTHER-133 · Values on header and bundle rows

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

An invoice header row takes customer, date, project and cost center from the invoice, and its selling amount is the invoice base net total, with no item or quantity. A packed item row takes its item from the bundle, its quantity as the packed quantity, its warehouse from the packed item or else the line, an empty item group and brand, and the invoice as its voucher.

**Evidence** [gross_profit.py L1372–1402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1372-L1402) `GrossProfitGenerator.get_invoice_row`; [gross_profit.py L1404–1435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1404-L1435) `GrossProfitGenerator.get_bundle_item_row`

---

<a id="e-acc-rpt-other-134"></a>

### E-ACC-RPT-OTHER-134 · Stock ledger entries used for costing

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

The ledger of an item and warehouse in the company is read once, excluding cancelled entries, newest first, and the position of the first entry of each voucher row is indexed. Without an item or warehouse there are none.

**Porting notes**

- The whole ledger history of each item and warehouse pair is loaded: a performance hazard.

**Evidence** [gross_profit.py L1437–1466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1437-L1466) `GrossProfitGenerator.get_stock_ledger_entries`; [gross_profit.py L1468–1478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1468-L1478) `GrossProfitGenerator.get_sle_positions`

---

<a id="e-acc-rpt-other-135"></a>

### E-ACC-RPT-OTHER-135 · Packed items loaded for bundles

`data-model` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

All submitted Packed Item rows are read and grouped by parent document type, document and bundle item. Each carries the negated packed quantity and a selling amount of rate times quantity.

**Porting notes**

- No company or date filter limits this read.

**Formula**

base_amount = rate * qty

**Evidence** [gross_profit.py L1480–1505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1480-L1505) `GrossProfitGenerator.load_product_bundle`

---

<a id="e-acc-rpt-other-136"></a>

### E-ACC-RPT-OTHER-136 · Bundle deliveries made from the invoice

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

Only lines that are bundles, do not update stock and have no delivery note line are considered, and only when delivery notes have packed items. Submitted delivery lines made from those invoices that have packed items are recorded against the invoice line.

**Evidence** [gross_profit.py L1507–1542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1507-L1542) `GrossProfitGenerator.load_bundle_deliveries`

---

<a id="e-acc-rpt-other-137"></a>

### E-ACC-RPT-OTHER-137 · Bundle deliveries linked through the sales order

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

For those bundle lines that have a sales order line, submitted delivery lines of that order line that were not made against any invoice and have packed items are recorded against the order line.

**Evidence** [gross_profit.py L1545–1564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1545-L1564) `GrossProfitGenerator.load_bundle_deliveries`

**Tests cited** `TestGrossProfit.test_bundle_so_to_si_and_so_to_dn`

---

<a id="e-acc-rpt-other-138"></a>

### E-ACC-RPT-OTHER-138 · Non-stock items

`data-model` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

Items with `is_stock_item` 0 are collected to decide which lines are costed from purchase rates.

**Evidence** [gross_profit.py L1566–1567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1566-L1567) `GrossProfitGenerator.load_non_stock_items`

---

<a id="e-acc-rpt-other-139"></a>

### E-ACC-RPT-OTHER-139 · Items inactive per territory

`report` · trigger `report:Inactive Sales Items` · applies to Inactive Sales Items report · confidence high

For every selected territory and every eligible item, the latest sale in that territory or any of its child territories is found. The item is left out when that sale is no more than `days` days old. Otherwise a row shows territory, item group, item and name, plus the customer, date, quantity and days since the last sale when one exists; never sold items have these blank.

**Evidence** [inactive_sales_items.py L14–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/inactive_sales_items/inactive_sales_items.py#L14-L17) `execute`; [inactive_sales_items.py L63–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/inactive_sales_items/inactive_sales_items.py#L63-L95) `get_data`; [inactive_sales_items.py L98–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/inactive_sales_items/inactive_sales_items.py#L98-L100) `get_last_sale`

**Tests cited** `TestInactiveSalesItems.test_group_territory_includes_sales_of_child_territories`, `TestInactiveSalesItems.test_auditor_can_run_report_for_group_territory`

---

<a id="e-acc-rpt-other-140"></a>

### E-ACC-RPT-OTHER-140 · Sales considered for inactivity

`validation` · trigger `report:Inactive Sales Items` · applies to Inactive Sales Items report · confidence high

`based_on` must be Sales Order or Sales Invoice. Submitted documents of that type are read, returns excluded for invoices, dated by order date or posting date, with days counted up to the current date. The most recent record per item and territory is kept.

**Refused when**

- `based_on` is neither Sales Order nor Sales Invoice: the value is reported as invalid.

**Porting notes**

- The query has no company filter and applies no record permissions.

**Evidence** [inactive_sales_items.py L103–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/inactive_sales_items/inactive_sales_items.py#L103-L145) `get_sales_details`

**Tests cited** `TestInactiveSalesItems.test_credit_note_is_not_an_order`

---

<a id="e-acc-rpt-other-141"></a>

### E-ACC-RPT-OTHER-141 · Territories listed

`report` · trigger `report:Inactive Sales Items` · applies to Inactive Sales Items report · confidence high

The territory filter selects that one territory; without it every territory is listed.

**Evidence** [inactive_sales_items.py L148–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/inactive_sales_items/inactive_sales_items.py#L148-L155) `get_territories`

---

<a id="e-acc-rpt-other-142"></a>

### E-ACC-RPT-OTHER-142 · Eligible items

`report` · trigger `report:Inactive Sales Items` · applies to Inactive Sales Items report · confidence high

Only enabled stock items that are not templates are listed, optionally limited to an item group with its sub-groups or to one item, and to items open to the companies the user is restricted to. Items are ordered by name.

**Evidence** [inactive_sales_items.py L158–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/inactive_sales_items/inactive_sales_items.py#L158-L179) `get_items`; [company_restriction.py L83–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L83-L97) `get_allowed_masters_condition`

**Tests cited** `TestInactiveSalesItems.test_item_group_includes_child_groups`, `TestInactiveSalesItems.test_item_templates_are_excluded`

---

<a id="e-acc-rpt-other-143"></a>

### E-ACC-RPT-OTHER-143 · Invalid Ledger Entries filter checks

`validation` · trigger `report:Invalid Ledger Entries` · applies to Invalid Ledger Entries report · confidence high

The report refuses to run without filters or a company, or when the From Date is later than the To Date.

**Refused when**

- No filters are passed.
- No company is selected.
- The From Date is later than the To Date.

**Evidence** [invalid_ledger_entries.py L11–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.py#L11-L23) `execute`; [invalid_ledger_entries.py L72–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.py#L72-L79) `validate_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestInvalidLedgerEntries.test_missing_filters_raises`

---

<a id="e-acc-rpt-other-144"></a>

### E-ACC-RPT-OTHER-144 · Vouchers referenced by active ledger rows

`report` · trigger `report:Invalid Ledger Entries` · applies to Invalid Ledger Entries report · confidence high

The report collects the distinct voucher type and number pairs, both as voucher and as against voucher, from general ledger entries that are not cancelled and payment ledger entries that are not delinked, for the company and posting date range. Pairs with an empty type or number are skipped.

**Evidence** [invalid_ledger_entries.py L42–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.py#L42-L50) `get_data`; [invalid_ledger_entries.py L95–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.py#L95-L109) `get_active_vouchers_for_period`; [invalid_ledger_entries.py L112–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.py#L112-L129) `get_ledger_vouchers`

**Tests cited** `TestInvalidLedgerEntries.test_period_filter_excludes_out_of_range`, `TestInvalidLedgerEntries.test_cancelled_gl_entries_not_flagged`

---

<a id="e-acc-rpt-other-145"></a>

### E-ACC-RPT-OTHER-145 · Account and voucher number filters

`report` · trigger `report:Invalid Ledger Entries` · applies to Invalid Ledger Entries report · confidence high

The `account` filter, a single value or a list, limits the ledger rows scanned. The `voucher_no` filter is matched against whichever voucher number column is being collected.

**Evidence** [invalid_ledger_entries.py L82–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.py#L82-L92) `build_query_filters`

**Tests cited** `TestInvalidLedgerEntries.test_account_filter_accepts_a_scalar`, `TestInvalidLedgerEntries.test_voucher_no_filter_scopes_scan`

---

<a id="e-acc-rpt-other-146"></a>

### E-ACC-RPT-OTHER-146 · A voucher is invalid unless it is submitted

`report` · trigger `report:Invalid Ledger Entries` · applies to Invalid Ledger Entries report · confidence high

For each voucher type, the referenced numbers that do not match a submitted document (`docstatus` 1) are listed by type and number, so cancelled, draft and deleted vouchers all appear. Numbers are sorted within a type.

**Evidence** [invalid_ledger_entries.py L53–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.py#L53-L62) `identify_cancelled_vouchers`; [invalid_ledger_entries.py L65–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.py#L65-L69) `get_submitted_vouchers`

**Tests cited** `TestInvalidLedgerEntries.test_orphaned_gl_entries_flagged`, `TestInvalidLedgerEntries.test_payment_allocated_to_cancelled_invoice_flagged`, `TestInvalidLedgerEntries.test_gl_entries_of_deleted_voucher_flagged`

---

<a id="e-acc-rpt-other-147"></a>

### E-ACC-RPT-OTHER-147 · Purchase register rows and totals

`report` · trigger `report:Item-wise Purchase Register` · applies to Item-wise Purchase Register report · confidence high

After the date range check, one row is produced per purchase invoice line; with no lines the report is empty. Item name and group come from the line, else the Item master. Amount is the base net amount and rate is that amount per stock unit, or the amount itself when the stock quantity is zero. Money is in the company currency.

**Refused when**

- The From Date is later than the To Date.

**Formula**

rate = base_net_amount / stock_qty

**Evidence** [item_wise_purchase_register.py L20–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L20-L23) `execute`; [item_wise_purchase_register.py L26–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L26-L86) `_execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestItemWisePurchaseRegister.test_basic_report_output`

---

<a id="e-acc-rpt-other-148"></a>

### E-ACC-RPT-OTHER-148 · Expense account and receipt reference of a purchase line

`report` · trigger `report:Item-wise Purchase Register` · applies to Item-wise Purchase Register report · confidence high

The expense account shown is the unrealized profit and loss account of the invoice, else the line expense account, else the company account for stock received but not billed. The receipt shown is the receipt named on the line, or else all submitted receipts of its purchase order line joined by commas.

**Evidence** [item_wise_purchase_register.py L54–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L54-L63) `_execute`; [item_wise_purchase_register.py L361–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L361-L362) `get_aii_accounts`; [item_wise_purchase_register.py L365–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L365-L385) `get_purchase_receipts_against_purchase_order`

**Tests cited** `TestItemWisePurchaseRegister.test_purchase_receipts_for_invoice_made_from_order`

---

<a id="e-acc-rpt-other-149"></a>

### E-ACC-RPT-OTHER-149 · Taxes and line total in the purchase register

`calculation` · trigger `report:Item-wise Purchase Register` · applies to Item-wise Purchase Register report · confidence high

Each tax column has a rate and amount per line, 0 when the line has none. Amounts flagged as other charges are totalled separately from taxes. The line total is base net amount plus tax plus other charges. With `group_by` set, the rows are grouped and subtotalled and no separate framework total row is added.

**Formula**

total = base_net_amount + total_tax + total_other_charges

**Evidence** [item_wise_purchase_register.py L88–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L88-L117) `_execute`; [item_wise_purchase_register.py L39–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L39-L48) `_execute`

**Tests cited** `TestItemWisePurchaseRegister.test_total_includes_other_charges`

---

<a id="e-acc-rpt-other-150"></a>

### E-ACC-RPT-OTHER-150 · Columns of the purchase register

`report` · trigger `report:Item-wise Purchase Register` · applies to Item-wise Purchase Register report · confidence high

Item code and name are hidden when grouping by Item, item group when grouping by Item or Item Group, and supplier columns when grouping by Supplier. A percentage of grand total column is added when any grouping is chosen.

**Evidence** [item_wise_purchase_register.py L120–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L120-L184) `get_columns`; [item_wise_purchase_register.py L259–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L259-L265) `get_columns`

---

<a id="e-acc-rpt-other-151"></a>

### E-ACC-RPT-OTHER-151 · Purchase line filters

`report` · trigger `report:Item-wise Purchase Register` · applies to Item-wise Purchase Register report · confidence high

Company, supplier and mode of payment match the invoice exactly, the date range is inclusive, `item_code` matches the line and `item_group` includes its sub-groups.

**Evidence** [item_wise_purchase_register.py L268–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L268-L289) `apply_conditions`

**Tests cited** `TestItemWisePurchaseRegister.test_item_group_filter_includes_child_groups`

---

<a id="e-acc-rpt-other-152"></a>

### E-ACC-RPT-OTHER-152 · Purchase lines read

`permission` · trigger `report:Item-wise Purchase Register` · applies to Item-wise Purchase Register report · confidence high

Lines of submitted Purchase Invoices are read with the Item master, under the user permission conditions on Purchase Invoice, with ordering decided by the grouping.

**Evidence** [item_wise_purchase_register.py L292–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L292-L358) `get_items`

---

<a id="e-acc-rpt-other-153"></a>

### E-ACC-RPT-OTHER-153 · Sales register rows

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

After the date range check, one row is produced per sales invoice line, or nothing when there are no lines. Item name and group come from the line, else the Item master. Customer name and group come from the current Customer record, else the invoice. Mode of payment lists the payment modes recorded on the invoice.

**Refused when**

- The From Date is later than the To Date.

**Evidence** [item_wise_sales_register.py L23–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L23-L26) `execute`; [item_wise_sales_register.py L29–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L29-L82) `_execute`; [item_wise_sales_history.py L176–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L176-L183) `get_customer_details`; [sales_register.py L675–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L675-L689) `get_mode_of_payments`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestItemWiseSalesRegister.test_basic_report_output`

---

<a id="e-acc-rpt-other-154"></a>

### E-ACC-RPT-OTHER-154 · Rate, amount, taxes and total of a sales line

`calculation` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

When the stock unit differs from the line unit and the stock quantity is non-zero, the rate is base net rate times quantity divided by stock quantity; otherwise it is the base net rate. Amount is the base net amount. Tax amounts are split into taxes and other charges, and the total is amount plus both, in the company currency. With `group_by`, rows are grouped with subtotals.

**Formula**

rate = base_net_rate * qty / stock_qty

**Evidence** [item_wise_sales_register.py L84–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L84-L120) `_execute`

---

<a id="e-acc-rpt-other-155"></a>

### E-ACC-RPT-OTHER-155 · Grouped output with subtotals and grand total

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

Rows are assumed to arrive ordered by the group. Each row gets its percentage of the sum of all row totals. When the group value changes, the finished subtotal and a blank row are written; at the end the last subtotal, a blank row and a grand total row follow.

**Evidence** [item_wise_sales_register.py L129–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L129-L158) `get_grouped_data`; [item_wise_sales_register.py L729–777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L729-L777) `add_total_row`

**Tests cited** `TestItemWiseSalesRegister.test_percent_of_grand_total_follows_filters`, `TestItemWiseSalesRegister.test_grouped_report_includes_rows_without_item`

---

<a id="e-acc-rpt-other-156"></a>

### E-ACC-RPT-OTHER-156 · Percentage of grand total

`calculation` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

The percentage is the value over the grand total times 100, or 0 when the grand total is zero.

**Formula**

percent = value / grand total * 100

**Evidence** [item_wise_sales_register.py L161–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L161-L162) `get_percent`

**Tests cited** `TestItemWiseSalesRegister.test_grouped_report_with_zero_grand_total`

---

<a id="e-acc-rpt-other-157"></a>

### E-ACC-RPT-OTHER-157 · Subtotal accumulation

`calculation` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

Subtotal and grand total rows add stock quantity, amount, total tax, other charges, total, percentage and each tax amount column.

**Evidence** [item_wise_sales_register.py L812–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L812-L823) `add_sub_total_row`

**Tests cited** `TestItemWiseSalesRegister.test_subtotal_rows_include_other_charges`

---

<a id="e-acc-rpt-other-158"></a>

### E-ACC-RPT-OTHER-158 · Group key and label

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

Grouping by Item keys on item code and by Invoice on the invoice; other groupings key on the field named after the grouping. The subtotal label is the item code with name for Item, the party with name for Customer or Supplier when they differ, else the group value.

**Evidence** [item_wise_sales_register.py L798–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L798-L809) `get_group_by_and_display_fields`; [item_wise_sales_register.py L780–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L780-L795) `get_display_value`

---

<a id="e-acc-rpt-other-159"></a>

### E-ACC-RPT-OTHER-159 · Income account shown on a sales line

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

A line with deferred revenue (`enable_deferred_revenue`) shows the deferred revenue account; else an invoice to an internal customer shows the unrealized profit and loss account; else the line income account.

**Evidence** [item_wise_sales_register.py L165–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L165-L171) `get_income_account`

---

<a id="e-acc-rpt-other-160"></a>

### E-ACC-RPT-OTHER-160 · Columns of the sales register

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

Item code and name are hidden when grouping by Item, item group for Item or Item Group, customer group for Customer, customer columns for Customer or Customer Group, and territory for Territory. A percentage column is added for any grouping.

**Evidence** [item_wise_sales_register.py L174–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L174-L280) `get_columns`; [item_wise_sales_register.py L349–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L349-L354) `get_columns`

---

<a id="e-acc-rpt-other-161"></a>

### E-ACC-RPT-OTHER-161 · Sales line filters: party, dates, payment and warehouse

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

Company and customer match the invoice, the date range is inclusive, and `mode_of_payment` keeps invoices with that payment mode. A group warehouse selects the warehouses strictly inside it in the tree; a non-group warehouse is matched exactly.

**Evidence** [item_wise_sales_register.py L357–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L357-L385) `apply_conditions`

---

<a id="e-acc-rpt-other-162"></a>

### E-ACC-RPT-OTHER-162 · Sales line filters: item attributes and income account

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

`brand` and `item_code` match the line. A group `item_group` includes its descendants. `income_account` matches the line income account, the deferred revenue account or the invoice unrealized profit and loss account. Extra conditions supplied by a calling report are matched on invoice fields.

**Evidence** [item_wise_sales_register.py L387–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L387-L411) `apply_conditions`; [item_wise_sales_register.py L357–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L357-L357) `apply_conditions`

---

<a id="e-acc-rpt-other-163"></a>

### E-ACC-RPT-OTHER-163 · Ordering by grouping

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

Without grouping rows are ordered by posting date and then item group, both descending. Invoice grouping orders by invoice descending, Item and Item Group ascending by that field, and Customer, Customer Group, Territory and Supplier descending by that field.

**Evidence** [item_wise_sales_register.py L414–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L414-L431) `apply_order_by_conditions`

---

<a id="e-acc-rpt-other-164"></a>

### E-ACC-RPT-OTHER-164 · Sales lines read

`permission` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

Lines of submitted Sales Invoices are read with the Item master under the user permission conditions on Sales Invoice. A missing territory or customer group reads as Not Specified. `customer` and `customer_group` filters match the invoice value exactly.

**Edge cases**

- The customer group filter here does not include child groups.

**Evidence** [item_wise_sales_register.py L434–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L434-L512) `get_items`

---

<a id="e-acc-rpt-other-165"></a>

### E-ACC-RPT-OTHER-165 · Delivery document of a sales line

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

A line made from a delivery note shows it. Otherwise an invoice that updates stock is shown as its own delivery document. Otherwise all submitted delivery notes of the sales order line are listed, or nothing.

**Evidence** [item_wise_sales_register.py L515–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L515-L523) `get_delivery_document`; [item_wise_sales_register.py L526–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L526-L544) `get_delivery_notes_against_sales_order`

**Tests cited** `TestItemWiseSalesRegister.test_delivery_notes_for_invoice_made_from_order`, `TestItemWiseSalesRegister.test_update_stock_invoice_is_its_own_delivery`, `TestItemWiseSalesRegister.test_update_stock_invoice_for_partly_delivered_order`

---

<a id="e-acc-rpt-other-166"></a>

### E-ACC-RPT-OTHER-166 · Grand total of submitted documents helper

`calculation` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

A helper sums `base_grand_total` of all submitted documents of a type posted between the report dates, without a company filter.

**Evidence** [item_wise_sales_register.py L547–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L547-L557) `get_grand_total`

---

<a id="e-acc-rpt-other-167"></a>

### E-ACC-RPT-OTHER-167 · Tax rows gathered per invoice line

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

Taxes come from the item-wise tax detail records of the listed lines, joined to their tax rows and account type. For purchases only rows of category Total or Valuation and Total with a non-zero amount are used.

**Evidence** [item_wise_sales_register.py L560–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L560-L589) `get_tax_accounts`; [item_wise_sales_register.py L705–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L705-L726) `get_tax_details_query`

---

<a id="e-acc-rpt-other-168"></a>

### E-ACC-RPT-OTHER-168 · Tax columns and per line tax amounts

`calculation` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

Columns are keyed by the tax account, or the description when there is none, and appear only when some line has a non-zero amount. Amounts are rounded to the tax amount precision (default 2) and added per line and account. A zero rate reads as NA. An amount on an account whose type is not Tax is flagged as other charges. Columns are sorted by key, each with rate and amount, followed by total tax, total other charges and total.

**Evidence** [item_wise_sales_register.py L589–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L589-L673) `get_tax_accounts`

**Tests cited** `TestItemWiseSalesRegister.test_tax_columns_are_split_by_account`, `TestItemWiseSalesRegister.test_grouped_report_handles_different_tax_descriptions`

---

<a id="e-acc-rpt-other-169"></a>

### E-ACC-RPT-OTHER-169 · Combining rates on the same account

`calculation` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

Several tax rows on one account for a line have their rates added; if any of them has no rate the result is NA.

**Evidence** [item_wise_sales_register.py L697–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L697-L702) `combine_tax_rates`

**Tests cited** `TestItemWiseSalesRegister.test_tax_rows_on_same_account_combine_rates`

---

<a id="e-acc-rpt-other-170"></a>

### E-ACC-RPT-OTHER-170 · Stable column keys for accounts

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

The column key is the scrubbed account name. When another account in the books scrubs to the same key, a suffix of 8 hexadecimal characters of a SHA-256 hash of the account name is appended, so each account keeps its own column whatever the filters.

**Evidence** [item_wise_sales_register.py L676–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L676-L687) `get_column_key`; [item_wise_sales_register.py L690–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L690-L694) `has_scrubbed_name_clash`

**Tests cited** `TestItemWiseSalesRegister.test_accounts_with_same_scrubbed_name_keep_their_own_columns`

---

<a id="e-acc-rpt-other-171"></a>

### E-ACC-RPT-OTHER-171 · Unbilled rows: amounts

`calculation` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

After the company permission check, each delivery or receipt line shows its base amount, the billed amount, the returned amount and the pending amount. Billed is the stored `billed_amt` minus what invoices dated after the as-on date billed, times the conversion rate (1 when empty). Returned is base rate times returned quantity over the conversion factor. Precision is that of `billed_amt`, default 2.

**Refused when**

- The user may not select Company, or has Company user permissions that do not include the requested company: the report is refused.

**Formula**

pending = base amount - (billed amount - billed later) * conversion rate - base rate * returned quantity / conversion factor

**Evidence** [non_billed_report.py L40–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L40-L93) `get_ordered_to_be_billed_data`; [trial_balance.py L51–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L51-L66) `validate_company_permission`

---

<a id="e-acc-rpt-other-172"></a>

### E-ACC-RPT-OTHER-172 · Unbilled rows: which lines qualify

`report` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence medium

The document must be submitted, of the company, dated on or before the as-on date and not Closed. A Completed one is kept only if it has billing after that date. The line amount must be positive, the item a stock item or fixed asset, and pending must be above 0 or have order-level billing that moved after the date. The reference filter narrows to one document.

**Edge cases**

- Return documents drop out because their line amounts are not positive.

**Evidence** [non_billed_report.py L94–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L94-L116) `get_ordered_to_be_billed_data`; [non_billed_report.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L61-L61) `get_ordered_to_be_billed_data`

---

<a id="e-acc-rpt-other-173"></a>

### E-ACC-RPT-OTHER-173 · Removing order billing applied after the date

`calculation` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

For rows where part of the billed amount was spread from the order only after the as-on date, that part is taken out of billed and added to pending. The row is dropped if amount minus rounded billed minus returned is then not above 0.

**Evidence** [non_billed_report.py L119–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L119-L130) `deduct_order_billed_later`

---

<a id="e-acc-rpt-other-174"></a>

### E-ACC-RPT-OTHER-174 · Delivery lines billed in full by quantity

`report` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

For Delivery Notes, a line whose invoiced quantity as on the date reaches its quantity net of returns is left out even if the amount billed is lower.

**Formula**

keep when billed quantity &lt; quantity - returned quantity / conversion factor

**Evidence** [non_billed_report.py L133–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L133-L145) `exclude_billed_in_full_by_qty`; [non_billed_report.py L113–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L113-L114) `get_ordered_to_be_billed_data`

---

<a id="e-acc-rpt-other-175"></a>

### E-ACC-RPT-OTHER-175 · Invoices counted against a delivery or receipt line

`report` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

Billing per line sums submitted invoice lines linked to it, skipping returns that are not flagged to update billing. Billing after the date counts invoices posted later than the as-on date.

**Evidence** [non_billed_report.py L148–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L148-L151) `get_billed_after`; [non_billed_report.py L154–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L154-L167) `get_billed_against_rows`

---

<a id="e-acc-rpt-other-176"></a>

### E-ACC-RPT-OTHER-176 · Returned quantity as on the date

`calculation` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

Returned quantity per line is the negated sum over submitted returns posted on or before the as-on date. When returns from a rejected warehouse are flagged for the document type, those are excluded.

**Evidence** [non_billed_report.py L170–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L170-L185) `get_returned_as_on`

---

<a id="e-acc-rpt-other-177"></a>

### E-ACC-RPT-OTHER-177 · Project column source

`report` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

For supplier documents the project is read from the line, for customer documents from the header.

**Evidence** [non_billed_report.py L188–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L188-L191) `get_project_field`

---

<a id="e-acc-rpt-other-178"></a>

### E-ACC-RPT-OTHER-178 · Order billing that reached a line after the date

`calculation` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

Invoices raised against the order line, not the delivery or receipt, are spread over its deliveries. The report computes this spread both with all billing and with billing up to the as-on date; the difference, converted by the line conversion rate and rounded, is recorded for each line where it is not zero.

**Formula**

billed later = round((share today - share as on date) * conversion rate, precision)

**Evidence** [order_billing_as_on.py L18–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L18-L24) `OrderBillingAsOn.__init__`; [order_billing_as_on.py L26–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L26-L54) `OrderBillingAsOn.get_billed_later`; [order_billing_as_on.py L56–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L56-L66) `OrderBillingAsOn.get_line_billed_later`

---

<a id="e-acc-rpt-other-179"></a>

### E-ACC-RPT-OTHER-179 · Invoice credits on delivery lines from invoices

`calculation` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

For Delivery Notes, a line made from an invoice has that invoice line credits deducted: all credits for the present figure, and credits up to the as-on date for the as-on figure, which is 0 when the invoice had not been posted by then.

**Evidence** [order_billing_as_on.py L36–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L36-L47) `OrderBillingAsOn.get_billed_later`; [delivery_note.py L1284–1304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1284-L1304) `get_invoice_credits`

---

<a id="e-acc-rpt-other-180"></a>

### E-ACC-RPT-OTHER-180 · Order lines that need the computation

`report` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

An order line is examined when a submitted invoice referring to it is posted after the as-on date. For Delivery Notes it is also examined when a delivery made from an invoice is posted after that date.

**Evidence** [order_billing_as_on.py L82–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L82-L93) `OrderBillingAsOn.get_order_lines_billed_after`; [order_billing_as_on.py L95–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L95-L111) `OrderBillingAsOn.get_order_lines_delivered_from_invoice_after`; [order_billing_as_on.py L29–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L29-L33) `OrderBillingAsOn.get_billed_later`

---

<a id="e-acc-rpt-other-181"></a>

### E-ACC-RPT-OTHER-181 · Billing totals per order line and per line

`report` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

Amounts and quantities are summed both in total and up to the as-on date, skipping returns that do not update billing. Order-line totals count only invoices that do not update stock and whose lines are not linked to a delivery or receipt line.

**Evidence** [order_billing_as_on.py L113–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L113-L123) `OrderBillingAsOn.get_billed_against_order_lines`; [order_billing_as_on.py L125–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L125-L130) `OrderBillingAsOn.get_billed_against_rows`; [order_billing_as_on.py L132–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L132-L147) `OrderBillingAsOn.get_billed_query`; [order_billing_as_on.py L149–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L149-L150) `OrderBillingAsOn.sum_till_date`

---

<a id="e-acc-rpt-other-182"></a>

### E-ACC-RPT-OTHER-182 · Order of spreading over deliveries

`report` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

Submitted non-return delivery or receipt lines of the order lines are taken in order of posting date, posting time, document name and line number. For deliveries, a line also notes whether its originating invoice existed by the as-on date.

**Evidence** [order_billing_as_on.py L152–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L152-L185) `OrderBillingAsOn.get_rows`

---

<a id="e-acc-rpt-other-183"></a>

### E-ACC-RPT-OTHER-183 · Choosing the spreading method

`calculation` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

Purchase Receipts use the receipt fill; deliveries first reserve what invoices that made deliveries billed and then use the delivery fill. Lines are grouped by order line and filled from one pool of the billed amount and quantity.

**Evidence** [order_billing_as_on.py L68–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L68-L80) `OrderBillingAsOn.spread`; [order_billing_as_on.py L191–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L191-L193) `OrderBillingPool.__init__`; [order_billing_as_on.py L227–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L227-L231) `group_by_order_line`

---

<a id="e-acc-rpt-other-184"></a>

### E-ACC-RPT-OTHER-184 · Delivery fill, first in first out

`calculation` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

A delivery made from an invoice takes its own billed figure; the sum of those is first removed from the pool, not below 0. Each other line takes the smaller of its unbilled amount and what is left, or nothing when the pool is empty or the line is already billed.

**Formula**

share = min(amount - billed, pool)

**Evidence** [order_billing_as_on.py L195–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L195-L200) `OrderBillingPool.bill_deliveries_from_invoice`; [order_billing_as_on.py L202–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L202-L210) `OrderBillingPool.take_for_delivery`

---

<a id="e-acc-rpt-other-185"></a>

### E-ACC-RPT-OTHER-185 · Receipt fill by quantity or amount

`calculation` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

Nothing is taken from an empty pool or by a fully billed line. An unbilled receipt line smaller than the quantity left takes the average billed rate times its quantity. Any other line takes the smaller of its unbilled amount and the pool, and the remaining quantity shrinks in proportion.

**Formula**

share = pool amount * line quantity / pool quantity, else min(amount - billed, pool)

**Evidence** [order_billing_as_on.py L212–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L212-L224) `OrderBillingPool.take_for_receipt`

**Tests cited** `TestReceivedItemsToBeBilled.test_order_billing_at_another_rate_after_the_as_on_date_is_spread_by_qty`, `TestReceivedItemsToBeBilled.test_fractional_order_billing_later_is_converted_before_rounding`

---

<a id="e-acc-rpt-other-186"></a>

### E-ACC-RPT-OTHER-186 · Payment type and party type must agree

`validation` · trigger `report:Payment Period Based On Invoice Date` · applies to Payment Period Based On Invoice Date report · confidence high

The report checks the date range, then refuses Incoming payments filtered by party type Supplier and Outgoing payments filtered by Customer.

**Refused when**

- Incoming is chosen with party type Supplier.
- Outgoing is chosen with party type Customer.
- The From Date is later than the To Date.

**Evidence** [payment_period_based_on_invoice_date.py L18–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L18-L27) `execute`; [payment_period_based_on_invoice_date.py L75–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L75-L83) `validate_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestPaymentPeriodBasedOnInvoiceDate.test_invalid_payment_type_party_type_combo_throws`

---

<a id="e-acc-rpt-other-187"></a>

### E-ACC-RPT-OTHER-187 · Ageing each payment from the invoice date

`calculation` · trigger `report:Payment Period Based On Invoice Date` · applies to Payment Period Based On Invoice Date report · confidence high

Each payment against an invoice is aged from the invoice posting date to the payment posting date using ranges 30, 60 and 90: the amount falls into the first range whose upper limit is not below the age, else above the last. When the invoice has a due date, the delay in days from due date to payment date is appended.

**Edge cases**

- A payment with no invoice date found stays in no range.

**Formula**

age = payment date - invoice date; delay = payment date - due date

**Evidence** [payment_period_based_on_invoice_date.py L28–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L28-L72) `execute`; [accounts_receivable.py L860–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L860-L872) `ReceivablePayableReport.get_ageing_data`

**Tests cited** `TestPaymentPeriodBasedOnInvoiceDate.test_paid_amount_lands_in_0_30_bucket`, `TestPaymentPeriodBasedOnInvoiceDate.test_paid_amount_lands_in_30_60_bucket`, `TestPaymentPeriodBasedOnInvoiceDate.test_payment_over_90_days_lands_in_90_above_bucket`

---

<a id="e-acc-rpt-other-188"></a>

### E-ACC-RPT-OTHER-188 · Columns of the payment period report

`report` · trigger `report:Payment Period Based On Invoice Date` · applies to Payment Period Based On Invoice Date report · confidence high

Columns are document type and number, party type and party, posting date, invoice (a Purchase Invoice link for Outgoing, else Sales Invoice), invoice date, due date, amount, remarks, age, four ageing ranges and delay in payment.

**Evidence** [payment_period_based_on_invoice_date.py L86–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L86-L146) `get_columns`

**Tests cited** `TestPaymentPeriodBasedOnInvoiceDate.test_columns_expose_expected_age_buckets`

---

<a id="e-acc-rpt-other-189"></a>

### E-ACC-RPT-OTHER-189 · Payment ledger rows counted as payments

`report` · trigger `report:Payment Period Based On Invoice Date` · applies to Payment Period Based On Invoice Date report · confidence high

Payment ledger entries that are not delinked, from a Payment Entry or Journal Entry, against a Sales Invoice for a Customer (Incoming) or a Purchase Invoice for a Supplier (Outgoing), filtered by party, dates and company. The amount is the ledger amount with its sign reversed.

**Evidence** [payment_period_based_on_invoice_date.py L149–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L149-L173) `get_conditions`; [payment_period_based_on_invoice_date.py L188–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L188-L207) `get_entries`

**Tests cited** `TestPaymentPeriodBasedOnInvoiceDate.test_only_payments_are_listed`

---

<a id="e-acc-rpt-other-190"></a>

### E-ACC-RPT-OTHER-190 · Party restrictions on payment rows

`permission` · trigger `report:Payment Period Based On Invoice Date` · applies to Payment Period Based On Invoice Date report · confidence high

User permission conditions on the payment ledger apply, and when the user is restricted to particular parties of the type, only those are shown; the party is checked explicitly because it is a dynamic link.

**Evidence** [payment_period_based_on_invoice_date.py L175–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L175-L179) `get_conditions`; [payment_period_based_on_invoice_date.py L182–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L182-L185) `get_allowed_parties`

**Tests cited** `TestPaymentPeriodBasedOnInvoiceDate.test_user_sees_payments_of_permitted_customers_only`, `TestPaymentPeriodBasedOnInvoiceDate.test_customer_permission_for_other_doctype_does_not_restrict`

---

<a id="e-acc-rpt-other-191"></a>

### E-ACC-RPT-OTHER-191 · Payments recorded on the invoice itself

`report` · trigger `report:Payment Period Based On Invoice Date` · applies to Payment Period Based On Invoice Date report · confidence high

Submitted invoices of the company with a non-zero paid amount are added: paid Purchase Invoices (`base_paid_amount`) for Outgoing, and POS Sales Invoices (paid less change) for Incoming, filtered by party, dates and the user permissions on the invoice. A return that updates the original outstanding is aged against the original invoice.

**Formula**

amount = paid amount - change amount

**Evidence** [payment_period_based_on_invoice_date.py L210–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L210-L255) `get_paid_invoice_entries`

**Tests cited** `TestPaymentPeriodBasedOnInvoiceDate.test_cash_invoice_payments_are_listed`

---

<a id="e-acc-rpt-other-192"></a>

### E-ACC-RPT-OTHER-192 · Invoice dates used for ageing

`report` · trigger `report:Payment Period Based On Invoice Date` · applies to Payment Period Based On Invoice Date report · confidence high

Posting and due dates are read from all submitted invoices of the company: Sales Invoices for Incoming, else Purchase Invoices.

**Porting notes**

- Every submitted invoice of the company is loaded.

**Evidence** [payment_period_based_on_invoice_date.py L258–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L258-L274) `get_invoice_posting_date_map`

---

<a id="e-acc-rpt-other-193"></a>

### E-ACC-RPT-OTHER-193 · POS Register flow and grouping

`report` · trigger `report:POS Register` · applies to POS Register report · confidence high

Without filters the report is empty. Otherwise entries are read and, when grouped, rows of each group are followed by a subtotal and a blank row, and the grouping column is moved first. Unless grouped by payment method, each row lists all payment modes of its invoice.

**Evidence** [pos_register.py L16–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L16-L50) `execute`; [pos_register.py L118–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L118-L122) `concat_mode_of_payments`; [sales_register.py L675–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L675-L689) `get_mode_of_payments`

---

<a id="e-acc-rpt-other-194"></a>

### E-ACC-RPT-OTHER-194 · Grouping field of the POS Register

`report` · trigger `report:POS Register` · applies to POS Register report · confidence high

POS Profile groups on `pos_profile`, Cashier on `owner`, Customer on `customer` and Payment Method on `mode_of_payment`; anything else means no grouping.

**Evidence** [pos_register.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L195-L207) `get_group_by_field`

---

<a id="e-acc-rpt-other-195"></a>

### E-ACC-RPT-OTHER-195 · Invoices combined and ordered

`report` · trigger `report:POS Register` · applies to POS Register report · confidence high

POS Invoices and Sales Invoices made at the POS are combined and sorted by posting date and then the grouping value.

**Evidence** [pos_register.py L53–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L53-L61) `get_pos_entries`

**Tests cited** `TestPOSRegister.test_pos_invoices_are_listed_with_sales_invoices`

---

<a id="e-acc-rpt-other-196"></a>

### E-ACC-RPT-OTHER-196 · Which POS invoices are read

`permission` · trigger `report:POS Register` · applies to POS Register report · confidence high

A type the user cannot select is skipped. Submitted documents the user is permitted to see are read; Sales Invoices only when they are POS (`is_pos`) and not consolidated. The grand total is the base grand total.

**Evidence** [pos_register.py L64–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L64-L91) `get_invoice_entries`

**Tests cited** `TestPOSRegister.test_sales_invoices_made_at_the_pos_are_listed`, `TestPOSRegister.test_subtotals_include_only_permitted_invoices`

---

<a id="e-acc-rpt-other-197"></a>

### E-ACC-RPT-OTHER-197 · Paid amount of a POS invoice

`calculation` · trigger `report:POS Register` · applies to POS Register report · confidence high

Grouped by payment method, there is one row per payment line with a non-zero amount, a Cash line reduced by the change given (`base_change_amount`). Otherwise the paid amount is base paid amount minus base change.

**Formula**

paid = base paid amount - base change amount

**Evidence** [pos_register.py L93–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L93-L105) `get_invoice_entries`

**Tests cited** `TestPOSRegister.test_change_is_deducted_in_company_currency`

---

<a id="e-acc-rpt-other-198"></a>

### E-ACC-RPT-OTHER-198 · Grand total counted once per invoice

`calculation` · trigger `report:POS Register` · applies to POS Register report · confidence high

When an invoice appears on several payment rows, its grand total is kept on the first row and set to 0 on the others.

**Evidence** [pos_register.py L108–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L108-L115) `show_grand_total_once`; [pos_register.py L59–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L59-L60) `get_pos_entries`

**Tests cited** `TestPOSRegister.test_payment_method_grouping_counts_each_grand_total_once`

---

<a id="e-acc-rpt-other-199"></a>

### E-ACC-RPT-OTHER-199 · POS subtotal rows

`calculation` · trigger `report:POS Register` · applies to POS Register report · confidence high

A subtotal row adds the grand totals and paid amounts of the group and is marked bold, followed by a blank row.

**Evidence** [pos_register.py L125–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L125-L136) `add_subtotal_row`

---

<a id="e-acc-rpt-other-200"></a>

### E-ACC-RPT-OTHER-200 · POS Register required filters

`validation` · trigger `report:POS Register` · applies to POS Register report · confidence high

Company, From Date and To Date are required and the range must be ordered.

**Refused when**

- No company is selected.
- From Date or To Date is missing.
- The From Date is later than the To Date.

**Evidence** [pos_register.py L139–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L139-L148) `validate_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-acc-rpt-other-201"></a>

### E-ACC-RPT-OTHER-201 · POS Register filter and grouping conflicts

`validation` · trigger `report:POS Register` · applies to POS Register report · confidence high

A field cannot be both filtered and grouped: POS profile, customer, cashier and payment method.

**Refused when**

- A POS profile filter is combined with grouping by POS Profile.
- A customer filter is combined with grouping by Customer.
- A cashier filter is combined with grouping by Cashier.
- A payment method filter is combined with grouping by Payment Method.

**Evidence** [pos_register.py L150–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L150-L160) `validate_filters`

---

<a id="e-acc-rpt-other-202"></a>

### E-ACC-RPT-OTHER-202 · POS Register conditions

`report` · trigger `report:POS Register` · applies to POS Register report · confidence high

Invoices are limited to the company and date range inclusive, and optionally to a POS profile, cashier, customer, returns only (when `is_return` is ticked) and invoices having the chosen payment method.

**Evidence** [pos_register.py L163–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L163-L192) `get_conditions`

---

<a id="e-acc-rpt-other-203"></a>

### E-ACC-RPT-OTHER-203 · Purchase Invoice Trends uses the trend engine

`report` · trigger `report:Purchase Invoice Trends` · applies to Purchase Invoice Trends report · confidence high

The report builds its columns and data with the shared trend engine for the Purchase Invoice document type.

**Evidence** [purchase_invoice_trends.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_invoice_trends/purchase_invoice_trends.py#L8-L15) `execute`

---

<a id="e-acc-rpt-other-204"></a>

### E-ACC-RPT-OTHER-204 · Ledger view needs a supplier

`validation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

After the date range check, asking for payments (`include_payments`) without a supplier is refused. With a supplier, payment and journal rows are added to the invoices.

**Refused when**

- The ledger view is requested without a supplier.
- The From Date is later than the To Date.

**Evidence** [purchase_register.py L28–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L28-L31) `execute`; [purchase_register.py L34–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L34-L47) `_execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-acc-rpt-other-205"></a>

### E-ACC-RPT-OTHER-205 · No records and related data

`report` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

With no rows the user is told no record was found and only columns are returned. Otherwise expense, internal transfer, tax and order or receipt data and supplier group and tax id are gathered.

**Refused when**

- No invoices or payments match: a message says no record was found.

**Evidence** [purchase_register.py L49–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L49-L62) `_execute`

---

<a id="e-acc-rpt-other-206"></a>

### E-ACC-RPT-OTHER-206 · Ledger view opening and running balance

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

In the ledger view the first row is the supplier opening balance before From Date. Rows are sorted by posting date and the balance runs from the opening balance, adding debit minus credit.

**Formula**

balance = previous + debit - credit

**Evidence** [purchase_register.py L64–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L64-L76) `_execute`; [purchase_register.py L163–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L163-L171) `_execute`

**Tests cited** `TestPurchaseRegister.test_purchase_register_ledger_view`

---

<a id="e-acc-rpt-other-207"></a>

### E-ACC-RPT-OTHER-207 · Purchase register row identity fields

`report` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

Each row carries voucher type and number, date, supplier, supplier group, tax id, payable account, payment mode, supplier bill number and date, remarks, purchase orders and receipts, and the company currency. Project is joined from the lines for Purchase Invoices and taken from the voucher otherwise.

**Evidence** [purchase_register.py L79–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L79-L103) `_execute`

---

<a id="e-acc-rpt-other-208"></a>

### E-ACC-RPT-OTHER-208 · Expense, unrealized and tax columns

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

Each expense account has a column, forced to 0 for an internal transfer, and net total is their sum or, when that is zero, the base net total. Unrealized profit and loss accounts have their own columns. Tax accounts not already shown as expense are listed and summed into total tax. Grand and rounded totals are in company currency.

**Evidence** [purchase_register.py L106–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L106-L147) `_execute`

**Tests cited** `TestPurchaseRegister.test_internal_transfer_invoice_columns`, `TestPurchaseRegister.test_purchase_register_ignores_tax_rows_from_other_doctype`

---

<a id="e-acc-rpt-other-209"></a>

### E-ACC-RPT-OTHER-209 · Debit, credit and outstanding of a purchase row

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

Purchase Invoice rows take debit and credit from the invoice settlement rules, and outstanding converted to company currency and rounded to the outstanding amount precision (default 2). Other rows carry their own debit and credit.

**Evidence** [purchase_register.py L134–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L134-L161) `_execute`

---

<a id="e-acc-rpt-other-210"></a>

### E-ACC-RPT-OTHER-210 · Outstanding in company currency

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

When the party account currency is the company currency the outstanding is used as is; otherwise it is multiplied by the conversion rate (1 when empty).

**Formula**

outstanding = outstanding amount * conversion rate

**Evidence** [purchase_register.py L174–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L174-L179) `get_outstanding_in_company_currency`

**Tests cited** `TestPurchaseRegister.test_purchase_currency_conversion`

---

<a id="e-acc-rpt-other-211"></a>

### E-ACC-RPT-OTHER-211 · Payable credit of an invoice

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

The credit is 0 for an internal transfer; else the base rounded total when there is a rounding adjustment and a rounded total; else the base grand total.

**Evidence** [purchase_register.py L182–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L182-L190) `get_payable_credit`

---

<a id="e-acc-rpt-other-212"></a>

### E-ACC-RPT-OTHER-212 · Internal transfer test

`data-model` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

An invoice is an internal transfer when the supplier is internal and the company it represents is the invoicing company.

**Evidence** [purchase_register.py L193–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L193-L195) `is_internal_transfer`

**Tests cited** `TestPurchaseRegister.test_ledger_view_shows_nothing_payable_for_internal_transfer_invoices`

---

<a id="e-acc-rpt-other-213"></a>

### E-ACC-RPT-OTHER-213 · Payable debit settled by the invoice itself

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

The debit is the base write-off amount plus, for a paid invoice, the base paid amount.

**Formula**

debit = write-off amount + paid amount

**Evidence** [purchase_register.py L198–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L198-L204) `get_in_invoice_payable_debit`

**Tests cited** `TestPurchaseRegister.test_write_off_settles_the_payable_of_paid_and_unpaid_invoices`, `TestPurchaseRegister.test_paid_rounded_invoice_leaves_nothing_owed`

---

<a id="e-acc-rpt-other-214"></a>

### E-ACC-RPT-OTHER-214 · Columns of the purchase register

`report` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

Every layout starts with voucher type, voucher, posting date, supplier and supplier name, then expense account columns, unrealized account columns, Net Total, tax account columns and Total Tax, and ends with remarks. Outside the ledger view (`include_payments` not set) it also shows caller-supplied extra columns, supplier group, tax id, payable account, payment mode, project, bill number and date, purchase order, receipt, currency, grand total, rounded total and outstanding. The ledger view shows payable account, debit, credit and balance instead.

**Evidence** [purchase_register.py L207–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L207-L352) `get_columns`

---

<a id="e-acc-rpt-other-215"></a>

### E-ACC-RPT-OTHER-215 · Account columns of the purchase register

`report` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

Columns exist only for accounts used by the listed records: expense accounts on submitted purchase invoice lines, tax accounts from purchase tax rows of category Total or Valuation and Total, and unrealized profit and loss accounts of internal supplier invoices. In the ledger view, advance tax accounts of payment entries are added. A tax account that is also an expense account gets no separate tax column.

**Edge cases**

- In the ledger view the tax accounts are merged as a set, so their column order is not fixed.

**Evidence** [purchase_register.py L355–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L355-L431) `get_account_columns`; [utils.py L266–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L266-L286) `get_taxes_query`

---

<a id="e-acc-rpt-other-216"></a>

### E-ACC-RPT-OTHER-216 · Purchase invoices listed

`report` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

Submitted Purchase Invoices are read with the supplier and payment mode filters. `supplier_group` includes its descendant groups and is matched against the supplier master. User permission conditions on Purchase Invoice apply. Rows come newest first by posting date and name. In the ledger view only invoices whose payable account is one of the supplier party accounts are kept.

**Evidence** [purchase_register.py L434–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L434-L508) `get_invoices`; [purchase_register.py L511–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L511-L517) `get_conditions`

**Tests cited** `TestPurchaseRegister.test_group_filters_include_children`, `TestPurchaseRegister.test_supplier_group_filter_uses_supplier_master`, `TestPurchaseRegister.test_group_filters_need_no_access_to_the_tree`

---

<a id="e-acc-rpt-other-217"></a>

### E-ACC-RPT-OTHER-217 · Common register filters

`report` · trigger `report:Sales and Purchase Register` · applies to Sales Register report, Purchase Register report · confidence high

Company and the inclusive posting date range filter the voucher header. For invoices, cost center, warehouse and item group (each with descendants) and `brand` are matched on the lines through a distinct join. For payments and journals only the cost center is applied, on journal account rows for journals. Accounting dimension filters apply to all but journal entries.

**Edge cases**

- Line-level item filters do not narrow the payment rows of the ledger view.

**Evidence** [utils.py L402–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L402-L455) `apply_common_conditions`; [utils.py L458–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L458-L460) `get_with_descendants`; [utils.py L485–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L485-L496) `filter_invoices_based_on_dimensions`; [purchase_register.py L488–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L488-L492) `get_invoices`

**Tests cited** `TestItemWiseSalesRegister.test_journal_with_cost_center_filter`

---

<a id="e-acc-rpt-other-218"></a>

### E-ACC-RPT-OTHER-218 · Payment and journal rows of the ledger view

`report` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

The purchase ledger view adds the payment entries and journal entries of the supplier against any of its party accounts, advance accounts included.

**Evidence** [purchase_register.py L520–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L520-L529) `get_payments`

---

<a id="e-acc-rpt-other-219"></a>

### E-ACC-RPT-OTHER-219 · Payment entry rows in a register

`calculation` · trigger `report:Sales and Purchase Register` · applies to Sales Register report, Purchase Register report · confidence high

Submitted payment entries of the party whose paid from or paid to account is a party account are listed. The net total is the paid amount and the grand total is the paid amount after tax plus deductions other than exchange gain or loss, converted by the source rate for Receive and otherwise the target rate (1 when empty). Debit and credit are the company-currency sums on the party account from the general ledger entries of the payment that are not cancelled.

**Formula**

grand total = paid amount after tax + deductions / exchange rate

**Evidence** [utils.py L328–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L328-L377) `get_payment_entries`; [utils.py L380–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L380-L399) `set_party_ledger_amounts`; [purchase_register.py L520–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L520-L529) `get_payments`

**Tests cited** `TestItemWiseSalesRegister.test_ledger_view_matches_party_gl`

---

<a id="e-acc-rpt-other-220"></a>

### E-ACC-RPT-OTHER-220 · Journal entry rows in a register

`report` · trigger `report:Sales and Purchase Register` · applies to Sales Register report, Purchase Register report · confidence high

Each account row of a submitted journal entry that has the party and one of its party accounts becomes a row with its own debit and credit; the net and grand totals shown are the journal total amount.

**Evidence** [utils.py L289–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L289-L325) `get_journal_entries`; [purchase_register.py L520–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L520-L529) `get_payments`

**Tests cited** `TestPurchaseRegister.test_ledger_view_shows_journal_credit_to_the_supplier_as_credit`

---

<a id="e-acc-rpt-other-221"></a>

### E-ACC-RPT-OTHER-221 · Ledger view opening balance

`calculation` · trigger `report:Sales and Purchase Register` · applies to Sales Register report, Purchase Register report · confidence high

The opening row sums debit, credit and their difference over general ledger entries of the party on its party accounts, posted before From Date and not cancelled. The user must have read access to the party.

**Refused when**

- The user may not read the selected customer or supplier.

**Formula**

balance = sum(debit) - sum(credit)

**Evidence** [utils.py L499–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L499-L517) `get_opening_row`; [sales_register.py L66–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L66-L78) `_execute`

**Tests cited** `TestPurchaseRegister.test_ledger_view_needs_access_to_the_supplier`

---

<a id="e-acc-rpt-other-222"></a>

### E-ACC-RPT-OTHER-222 · Expense amounts per invoice and account

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

The base net amounts of purchase invoice lines are summed for each invoice and expense account.

**Evidence** [purchase_register.py L532–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L532-L550) `get_invoice_expense_map`

---

<a id="e-acc-rpt-other-223"></a>

### E-ACC-RPT-OTHER-223 · Unrealized amount of internal purchase invoices

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

For invoices of an internal supplier whose represented company is the invoicing company, the unrealized profit and loss account column takes the base net total of the invoice.

**Evidence** [purchase_register.py L553–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L553-L568) `get_internal_invoice_map`

---

<a id="e-acc-rpt-other-224"></a>

### E-ACC-RPT-OTHER-224 · Purchase tax amounts per account

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence medium

Tax amounts after discount of category Total or Valuation and Total, non-zero, are summed per invoice, account and add or deduct flag, negated for deductions. The ledger view adds advance taxes. An amount on an account that is also an expense account is added into that expense column; otherwise it becomes the tax column value.

**Edge cases**

- When one tax account has both added and deducted rows on an invoice and is not an expense account, the later group replaces the earlier instead of netting.

**Porting notes**

- Re-implementations should net both signs.

**Evidence** [purchase_register.py L571–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L571-L600) `get_invoice_tax_map`

---

<a id="e-acc-rpt-other-225"></a>

### E-ACC-RPT-OTHER-225 · Advance taxes on payment entries

`calculation` · trigger `report:Sales and Purchase Register` · applies to Sales Register report, Purchase Register report · confidence high

Advance tax rows with a charge type of On Paid Amount or Actual and a non-zero base tax amount are summed per payment and account, negated unless the row adds tax.

**Evidence** [utils.py L463–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L463-L482) `get_advance_taxes_and_charges`; [purchase_register.py L586–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L586-L587) `get_invoice_tax_map`

---

<a id="e-acc-rpt-other-226"></a>

### E-ACC-RPT-OTHER-226 · Orders, receipts and projects of a purchase row

`report` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

Each invoice collects the purchase orders and projects of its lines. The receipt of a line is the one on the line, else all submitted receipts of its purchase order line.

**Edge cases**

- Only the receipt list of the first line that has one is kept for an invoice; receipts of later lines are not added.

**Evidence** [purchase_register.py L603–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L603-L638) `get_invoice_po_pr_map`

**Tests cited** `TestPurchaseRegister.test_purchase_register`

---

<a id="e-acc-rpt-other-227"></a>

### E-ACC-RPT-OTHER-227 · Parent account lookup helper

`data-model` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence medium

A helper maps each payable account (`credit_to`) of the listed invoices to its parent account. No caller was found in the report.

**Evidence** [purchase_register.py L641–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L641-L653) `get_account_details`

---

<a id="e-acc-rpt-other-228"></a>

### E-ACC-RPT-OTHER-228 · Received Items To Be Billed report

`report` · trigger `report:Received Items To Be Billed` · applies to Received Items To Be Billed report · confidence high

The report runs the shared unbilled-items computation for Purchase Receipt with supplier as party, posting date as date field, ordering by name descending and `purchase_receipt` as the reference filter.

**Evidence** [received_items_to_be_billed.py L11–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/received_items_to_be_billed/received_items_to_be_billed.py#L11-L15) `execute`; [received_items_to_be_billed.py L83–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/received_items_to_be_billed/received_items_to_be_billed.py#L83-L91) `get_args`

**Tests cited** `TestReceivedItemsToBeBilled.test_unbilled_receipt_appears_with_pending_amount`, `TestReceivedItemsToBeBilled.test_billed_receipt_drops_out_of_report`, `TestReceivedItemsToBeBilled.test_reference_field_filter_limits_to_single_receipt`, `TestReceivedItemsToBeBilled.test_posting_date_cutoff_excludes_later_receipts`

---

<a id="e-acc-rpt-other-229"></a>

### E-ACC-RPT-OTHER-229 · Columns of Received Items To Be Billed

`report` · trigger `report:Received Items To Be Billed` · applies to Received Items To Be Billed report · confidence high

Columns are receipt, date, supplier and name, item code, then amount, billed, returned and pending amounts in the company default currency, then item name, description and project.

**Evidence** [received_items_to_be_billed.py L18–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/received_items_to_be_billed/received_items_to_be_billed.py#L18-L80) `get_column`

---

<a id="e-acc-rpt-other-230"></a>

### E-ACC-RPT-OTHER-230 · Sales Invoice Trends uses the trend engine

`report` · trigger `report:Sales Invoice Trends` · applies to Sales Invoice Trends report · confidence high

With missing filters treated as empty, columns and rows are built by the shared trend engine for Sales Invoice.

**Evidence** [sales_invoice_trends.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_invoice_trends/sales_invoice_trends.py#L8-L15) `execute`

**Tests cited** `TestSalesInvoiceTrends.test_yearly_item_amount_and_total`, `TestSalesInvoiceTrends.test_restricted_user_sees_only_permitted_sales`

---

<a id="e-acc-rpt-other-231"></a>

### E-ACC-RPT-OTHER-231 · Commission totals per sales partner

`calculation` · trigger `report:Sales Partners Commission` · applies to Sales Partners Commission report · confidence high

After the date range check, for Sales Invoice and POS Invoice (each only if the user may read it) the invoices the user can see are summed per partner: base net total as invoiced amount, amount eligible for commission and total commission. The two document types are added together.

**Refused when**

- The From Date is later than the To Date.

**Edge cases**

- Credit notes carry negative amounts and reduce the totals.

**Evidence** [sales_partners_commission.py L13–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_partners_commission/sales_partners_commission.py#L13-L17) `execute`; [sales_partners_commission.py L20–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_partners_commission/sales_partners_commission.py#L20-L32) `get_data`; [sales_partners_commission.py L35–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_partners_commission/sales_partners_commission.py#L35-L48) `get_partner_totals`

**Tests cited** `TestSalesPartnersCommission.test_credit_note_reverses_commission`, `TestSalesPartnersCommission.test_user_sees_commission_on_permitted_customers_only`

---

<a id="e-acc-rpt-other-232"></a>

### E-ACC-RPT-OTHER-232 · Invoices counted for commission

`report` · trigger `report:Sales Partners Commission` · applies to Sales Partners Commission report · confidence high

Only submitted invoices of the company with non-zero total commission are counted, within the posting date range; either end of the range may be left open.

**Evidence** [sales_partners_commission.py L51–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_partners_commission/sales_partners_commission.py#L51-L59) `get_invoice_filters`

**Tests cited** `TestSalesPartnersCommission.test_company_and_date_filters`

---

<a id="e-acc-rpt-other-233"></a>

### E-ACC-RPT-OTHER-233 · Average commission rate

`calculation` · trigger `report:Sales Partners Commission` · applies to Sales Partners Commission report · confidence high

The average rate is total commission as a percentage of the eligible amount, left empty when the eligible amount is zero.

**Formula**

average rate = total commission * 100 / eligible amount

**Evidence** [sales_partners_commission.py L62–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_partners_commission/sales_partners_commission.py#L62-L70) `get_row`

---

<a id="e-acc-rpt-other-234"></a>

### E-ACC-RPT-OTHER-234 · Columns of the commission report

`report` · trigger `report:Sales Partners Commission` · applies to Sales Partners Commission report · confidence high

Columns are sales partner, invoiced amount excluding tax, amount eligible for commission, total commission and average commission rate.

**Evidence** [sales_partners_commission.py L73–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_partners_commission/sales_partners_commission.py#L73-L109) `get_columns`

---

<a id="e-acc-rpt-other-235"></a>

### E-ACC-RPT-OTHER-235 · Two views of the sales payment summary

`report` · trigger `report:Sales Payment Summary` · applies to Sales Payment Summary report · confidence high

After the date range check, ticking `is_pos` gives the POS view with date, owner, payment mode, sales and returns, taxes, payments, warehouse and cost center; otherwise the same columns without the last two.

**Refused when**

- The From Date is later than the To Date.

**Evidence** [sales_payment_summary.py L12–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L12-L22) `execute`; [sales_payment_summary.py L38–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L38-L49) `get_columns`; [sales_payment_summary.py L25–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L25-L35) `get_pos_columns`

---

<a id="e-acc-rpt-other-236"></a>

### E-ACC-RPT-OTHER-236 · POS view rows

`calculation` · trigger `report:Sales Payment Summary` · applies to Sales Payment Summary report · confidence high

Submitted invoices are summed by owner, posting date and warehouse: base net total, base taxes and payments as base paid amount less base change. Warehouse and cost center come from one line of each invoice and the payment mode from one payment row of it.

**Edge cases**

- With several payment modes or warehouses on an invoice only one of each is taken, and payment mode is not part of the grouping.

**Porting notes**

- Aggregate from lines and payment rows rather than picking an arbitrary one.

**Evidence** [sales_payment_summary.py L52–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L52-L68) `get_pos_sales_payment_data`; [sales_payment_summary.py L129–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L129-L163) `get_pos_invoice_data`

**Tests cited** `TestSalesPaymentSummary.test_pos_view_deducts_change_from_payments`, `TestSalesPaymentSummary.test_pos_view_includes_foreign_currency_invoices`, `TestSalesPaymentSummary.test_sales_and_taxes_are_in_company_currency`

---

<a id="e-acc-rpt-other-237"></a>

### E-ACC-RPT-OTHER-237 · Summary rows by owner and date

`report` · trigger `report:Sales Payment Summary` · applies to Sales Payment Summary report · confidence high

Outside the POS view one row per owner and posting date shows base net total and base taxes, with the payment modes joined by commas and payments as the sum of collected amounts per mode. With `payment_detail`, the sales row shows zero payments and each mode follows on its own row with its amount.

**Edge cases**

- Detail rows carry one more value than the columns.

**Evidence** [sales_payment_summary.py L71–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L71-L105) `get_sales_payment_data`; [sales_payment_summary.py L166–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L166-L184) `get_sales_invoice_data`

**Tests cited** `TestSalesPaymentSummary.test_sales_and_taxes_are_in_company_currency`, `TestSalesPaymentSummary.test_journal_entry_payment_on_a_later_day_is_reported_against_the_invoice`

---

<a id="e-acc-rpt-other-238"></a>

### E-ACC-RPT-OTHER-238 · Invoice filters of the payment summary

`report` · trigger `report:Sales Payment Summary` · applies to Sales Payment Summary report · confidence high

Invoices are filtered by inclusive date range, company, customer, owner and POS flag, each only when given.

**Evidence** [sales_payment_summary.py L108–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L108-L121) `get_conditions`; [sales_payment_summary.py L223–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L223-L231) `get_invoices`

---

<a id="e-acc-rpt-other-239"></a>

### E-ACC-RPT-OTHER-239 · Payment summary limited to permitted invoices

`permission` · trigger `report:Sales Payment Summary` · applies to Sales Payment Summary report · confidence high

A user without read access to Sales Invoice, or with record restrictions on it, sees only the submitted invoices of the company and period that the permission system lists; when there are none nothing matches.

**Evidence** [sales_payment_summary.py L311–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L311-L315) `is_restricted_user`; [sales_payment_summary.py L318–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L318-L328) `get_permitted_invoices`; [sales_payment_summary.py L122–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L122-L126) `get_conditions`

**Tests cited** `TestSalesPaymentSummary.test_rows_are_limited_to_permitted_invoices`, `TestSalesPaymentSummary.test_unrestricted_user_gets_no_invoice_name_filter`

---

<a id="e-acc-rpt-other-240"></a>

### E-ACC-RPT-OTHER-240 · Payment modes attributed to sales

`report` · trigger `report:Sales Payment Summary` · applies to Sales Payment Summary report · confidence high

Payment modes of an owner and date come from invoice payment rows, from submitted payment entries referring to the invoices, and from the voucher type of submitted journal entries against them other than exchange gain or loss. Duplicates are removed.

**Edge cases**

- Payments are reported on the invoice posting date, not the payment date.

**Evidence** [sales_payment_summary.py L187–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L187-L220) `get_mode_of_payments`

**Tests cited** `TestSalesPaymentSummary.test_get_mode_of_payments`

---
