---
title: "E-ACC-RPT-OTHER: rules 122 to 244"
description: "Rule catalogue for Registers, margin, tax and other accounting reports, part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Registers, margin, tax and other accounting reports](/kb/accounting/e-acc-rpt-other/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-rpt-other-122"></a>

### E-ACC-RPT-OTHER-122 · Cost of supplier-delivered and non-stock lines

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

A supplier-delivered line (`delivered_by_supplier`) is costed at its quantity times the drop-ship buying rate of its sales order line when a rate is recorded, even if it is 0; without a recorded rate costing continues as for other lines. A non-stock item on a line that has a project or cost center is then costed at quantity times the last purchase rate. A non-stock item without project and cost center follows the stock costing order.

**Evidence** [gross_profit.py L945–955](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L945-L955) `GrossProfitGenerator.get_buying_amount`; [gross_profit.py L1054–1058](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1054-L1058) `GrossProfitGenerator.get_drop_ship_buying_amount`

**Tests cited** `TestGrossProfit.test_drop_ship`, `TestGrossProfit.test_non_stock_item_uses_discounted_purchase_rate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-123"></a>

### E-ACC-RPT-OTHER-123 · Cost of stock lines: order of sources

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

Otherwise the warehouse is the delivered warehouse or else the line warehouse. A line that updated stock or came from a delivery note, with ledger entries present, is costed from the ledger of that voucher. Else, delivery note figures for the line are used: total incoming value over total quantity, or the incoming rate when the quantity is zero. Else a line from a sales order uses the average incoming rate of the submitted deliveries of that order line when it is non-zero. In every remaining case the line quantity is multiplied by the incoming rate at the line date. How that order-line average is weighted by quantity, and which delivery lines it reads, is stated in [E-ACC-RPT-OTHER-126](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-126).

**Porting notes**

- Incoming rates are cached by item, warehouse, date, time and serial and batch bundle.

**Evidence** [gross_profit.py L955–984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L955-L984) `GrossProfitGenerator.get_buying_amount`; [gross_profit.py L1060–1079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1060-L1079) `GrossProfitGenerator.get_buying_amount_from_so_dn`; [gross_profit.py L1081–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1081-L1101) `GrossProfitGenerator.get_average_buying_rate`

**Tests cited** `TestGrossProfit.test_different_rates_in_si_and_dn`, `TestGrossProfit.test_sales_order_delivered_in_parts_uses_qty_weighted_rate`

---

<a id="e-acc-rpt-other-124"></a>

### E-ACC-RPT-OTHER-124 · Drop-ship buying rate from supplier invoices

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

For supplier-delivered lines (`delivered_by_supplier`) that have a sales order line, the buying rate is taken from the submitted Purchase Invoice lines raised against the submitted Purchase Order lines of that sales order line, with no date limit and including negative lines of purchase returns. It is the sum of quantity times base net rate divided by the summed stock quantity, set only when that quantity is not zero. Order lines left without a rate are passed to the Purchase Order rate lookup.

**Formula**

rate = sum(qty * base_net_rate) / sum(stock_qty)

**Evidence** [gross_profit.py L986–1024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L986-L1024) `GrossProfitGenerator.load_drop_ship_buying_rates`

**Tests cited** `TestGrossProfit.test_drop_ship_partial_billing_and_return`

---

<a id="e-acc-rpt-other-125"></a>

### E-ACC-RPT-OTHER-125 · Drop-ship rate from the purchase order when not yet invoiced

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

Sales order lines that got no rate from supplier invoices take it from their submitted Purchase Order lines: summed base net amount over summed stock quantity, or 0 when the quantity is zero.

**Formula**

rate = sum(base_net_amount) / sum(stock_qty)

**Evidence** [gross_profit.py L1026–1052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1026-L1052) `GrossProfitGenerator.load_drop_ship_order_rates`

**Tests cited** `TestGrossProfit.test_drop_ship_not_yet_billed_by_supplier`

---

<a id="e-acc-rpt-other-126"></a>

### E-ACC-RPT-OTHER-126 · Average incoming rate from sales order deliveries

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

The rate is the quantity-weighted incoming rate of submitted Delivery Note lines of the same item, sales order and order line: the sum of stock quantity times `incoming_rate` over the summed stock quantity. It is 0 when there are no such lines or the quantity nets to zero.

**Formula**

rate = sum(stock_qty * incoming_rate) / sum(stock_qty)

**Evidence** [gross_profit.py L1060–1079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1060-L1079) `GrossProfitGenerator.get_buying_amount_from_so_dn`

---

<a id="e-acc-rpt-other-127"></a>

### E-ACC-RPT-OTHER-127 · Incoming rate at the line date

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

The incoming rate is asked of the stock valuation routine with the line's values, the voucher type and number of the line, the company, the item and the serial and batch bundle, with zero valuation allowed. The result is cached per item, warehouse, posting date, posting time and bundle, so later lines with the same key reuse it whatever their quantity. The routine returns the standard rate for Standard Cost items; a serial or batch based rate when the line carries serial or batch data and that valuation is not switched off; otherwise the rate from the previous stock ledger entry (FIFO or LIFO stock queue, or Moving Average valuation rate), and when that yields none, a general valuation-rate fallback.

**Porting notes**

- The lookup writes the voucher type, voucher number, item and company into the line record it is given.

**Evidence** [gross_profit.py L1081–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1081-L1101) `GrossProfitGenerator.get_average_buying_rate`; [utils.py L443–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L443-L452) `_get_incoming_rate`; [utils.py L453–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L453-L510) `_get_incoming_rate`; [utils.py L511–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L511-L537) `_get_incoming_rate`

**Tests cited** `TestGrossProfit.test_undelivered_invoices_use_valuation_rate_of_their_date`

---

<a id="e-acc-rpt-other-128"></a>

### E-ACC-RPT-OTHER-128 · Last purchase rate for non-stock items

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

The last purchase rate is the base net rate per stock unit (rate divided by conversion factor) on a submitted, non-return Purchase Invoice for the item with the latest posting date on or before `to_date`, filtered by the sales line's project and cost center when it has them; 0 when there is none. The search is not restricted to the company, and ties on the date are resolved by the database. The result is cached per item, project and cost center.

**Formula**

rate = base_net_rate / conversion_factor

**Evidence** [gross_profit.py L1103–1108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1103-L1108) `GrossProfitGenerator.get_last_purchase_rate`; [gross_profit.py L1110–1137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1110-L1137) `GrossProfitGenerator.query_last_purchase_rate`

---

<a id="e-acc-rpt-other-129"></a>

### E-ACC-RPT-OTHER-129 · Which invoice lines are loaded

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

Lines are loaded in two passes. The first takes non-return invoices and, when `include_returned_invoices` is ticked, also returns that are not made against any invoice. The second takes returns that are made against an invoice, whether or not that setting is ticked, but only when the original invoice is not already among the loaded ones. The second pass rows are appended after the first.

**Edge cases**

- A return against an invoice that is in the result is netted into it rather than listed separately.

**Evidence** [gross_profit.py L1139–1164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1139-L1164) `GrossProfitGenerator.load_invoice_items`; [gross_profit.py L1315–1316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1315-L1316) `GrossProfitGenerator.prepare_vouchers_to_ignore`

**Tests cited** `TestGrossProfit.test_standalone_cr_notes`

---

<a id="e-acc-rpt-other-130"></a>

### E-ACC-RPT-OTHER-130 · Base invoice line query

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

Only submitted Sales Invoices that are not opening entries are read, inner-joined to their lines and to the Item master (so a line with no item record is left out), with the user permission conditions on Sales Invoice. The line project falls back to the invoice project, the quantity is the stock quantity (`stock_qty`), and the warehouse of a linked delivery note line is carried as delivered warehouse. Rows are ordered by posting date and time, newest first.

**Evidence** [gross_profit.py L1166–1254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1166-L1254) `GrossProfitGenerator.prepare_invoice_query`

**Tests cited** `TestGrossProfit.test_restricted_user_sees_only_permitted_customers`, `TestGrossProfit.test_project_group_uses_item_project`

---

<a id="e-acc-rpt-other-131"></a>

### E-ACC-RPT-OTHER-131 · Sales person and payment term expansion

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

When grouped by Sales Person, each line is repeated per sales team member of the invoice and carries the allocated amount, the member's allocated percentage of the line base net amount; a line without a team is kept by the query with no sales person. When grouped by Payment Term, lines of non-return invoices are joined to every payment schedule row and so repeated per term; returns are labelled Sales Return and invoices with no schedule No Terms. A schedule row that names no payment term is also labelled No Terms.

**Formula**

allocated = allocated_percentage * base_net_amount / 100

**Evidence** [gross_profit.py L1225–1248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1225-L1248) `GrossProfitGenerator.prepare_invoice_query`

**Tests cited** `TestGrossProfit.test_payment_term_group_keeps_invoice_without_schedule`

---

<a id="e-acc-rpt-other-132"></a>

### E-ACC-RPT-OTHER-132 · Header and item filters of Gross Profit

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

Company, date range (inclusive), single invoice and item code filters narrow the lines. `item_group` includes its sub-groups, `sales_person` keeps invoices whose sales team includes the person, and `warehouse` includes the warehouses below it in the tree.

**Evidence** [gross_profit.py L1256–1285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1256-L1285) `GrossProfitGenerator.apply_common_filters`; [gross_profit.py L1304–1313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1304-L1313) `GrossProfitGenerator.apply_common_filters`; [stock_ledger.py L899–910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L899-L910) `get_item_group_condition`

---

<a id="e-acc-rpt-other-133"></a>

### E-ACC-RPT-OTHER-133 · Cost center, project and dimension filters

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

`cost_center` and `project` arrive as lists and are matched on the invoice line, cost centers including their children. Each accounting dimension filter is also matched on the line, including children for tree dimensions.

**Evidence** [gross_profit.py L1287–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1287-L1302) `GrossProfitGenerator.apply_common_filters`

---

<a id="e-acc-rpt-other-134"></a>

### E-ACC-RPT-OTHER-134 · Delivery note cost figures per invoice line

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

For the loaded invoices, submitted Delivery Note lines made from them are summed per invoice line (`si_detail`): total incoming value (stock quantity times incoming rate) and total stock quantity.

**Evidence** [gross_profit.py L1318–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1318-L1343) `GrossProfitGenerator.get_delivery_notes`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-135"></a>

### E-ACC-RPT-OTHER-135 · Invoice tree

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

For invoice grouping, lines are arranged under one header row per invoice, built from the first of its lines, with the lines at indent 1 in their original order and invoices in order of first appearance. When a line item has packed items on that Sales Invoice under the same item code, one child row per packed item follows it one level deeper. The packed items are picked by item code, not by line, so two lines of the same bundle item each get the packed rows of both.

**Evidence** [gross_profit.py L1345–1370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1345-L1370) `GrossProfitGenerator.group_items_by_invoice`

---

<a id="e-acc-rpt-other-136"></a>

### E-ACC-RPT-OTHER-136 · Values on header and bundle rows

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

An invoice header row takes customer, posting date and time, and the invoice project, but its cost center comes from the first line read; it has no item or quantity, and its initial selling figure, the invoice base net total, is later replaced by the sum of its lines. A packed item row is one level below its line and names the bundle item as its parent invoice. It takes its item from the packed item, its quantity as the packed quantity, its warehouse from the packed item or else the line, an empty item group and brand, the line's delivery links, item row and serial and batch bundle, and the invoice as its voucher.

**Evidence** [gross_profit.py L1372–1402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1372-L1402) `GrossProfitGenerator.get_invoice_row`; [gross_profit.py L1404–1435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1404-L1435) `GrossProfitGenerator.get_bundle_item_row`; [gross_profit.py L587–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L587-L591) `GrossProfitGenerator.process`

---

<a id="e-acc-rpt-other-137"></a>

### E-ACC-RPT-OTHER-137 · Stock ledger entries used for costing

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

The ledger of an item and warehouse in the company is read once, excluding cancelled entries, newest first, and the position of the first entry of each voucher row is indexed. Without an item or warehouse there are none.

**Porting notes**

- The whole ledger history of each item and warehouse pair is loaded: a performance hazard.

**Evidence** [gross_profit.py L1437–1466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1437-L1466) `GrossProfitGenerator.get_stock_ledger_entries`; [gross_profit.py L1468–1478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1468-L1478) `GrossProfitGenerator.get_sle_positions`

---

<a id="e-acc-rpt-other-138"></a>

### E-ACC-RPT-OTHER-138 · Packed items loaded for bundles

`data-model` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

All submitted Packed Item rows, of every document with no company or date restriction, are read and grouped by parent document type, document and bundle item. Each carries the negated packed quantity and a selling amount of rate times quantity.

**Porting notes**

- The unrestricted read grows with the whole history of the site.

**Formula**

base_amount = rate * qty

**Evidence** [gross_profit.py L1480–1505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1480-L1505) `GrossProfitGenerator.load_product_bundle`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-139"></a>

### E-ACC-RPT-OTHER-139 · Bundle deliveries made from the invoice

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

Delivery bundles are looked up only when there are loaded lines and some Delivery Note has packed items. The invoice lines considered are those that do not update stock, have no delivery note row and whose item appears as a bundle item on any delivery note. Submitted delivery rows made from those invoices (with an invoice row reference) whose delivery note has packed items for the item are recorded against the invoice row.

**Evidence** [gross_profit.py L1507–1542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1507-L1542) `GrossProfitGenerator.load_bundle_deliveries`

---

<a id="e-acc-rpt-other-140"></a>

### E-ACC-RPT-OTHER-140 · Bundle deliveries linked through the sales order

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

For those bundle lines that have a sales order line, submitted delivery lines of that order line that were not made against any invoice and have packed items are recorded against the order line.

**Evidence** [gross_profit.py L1545–1564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1545-L1564) `GrossProfitGenerator.load_bundle_deliveries`

**Tests cited** `TestGrossProfit.test_bundle_so_to_si_and_so_to_dn`

---

<a id="e-acc-rpt-other-141"></a>

### E-ACC-RPT-OTHER-141 · Non-stock items

`data-model` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

Items with `is_stock_item` 0 are collected to decide which lines are costed from purchase rates.

**Evidence** [gross_profit.py L1566–1567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1566-L1567) `GrossProfitGenerator.load_non_stock_items`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-142"></a>

### E-ACC-RPT-OTHER-142 · Items inactive per territory

`report` · trigger `report:Inactive Sales Items` · applies to Inactive Sales Items report · confidence high

For every selected territory and every eligible item, the latest sale of the item in that territory or any of its descendant territories (read ignoring permissions) is found, taking the one with the fewest days since. The item is left out for that territory when that sale is no more than the filter `days` days old, the filter being read as a whole number. Otherwise a row shows territory, item group, item and item name, plus customer, date, line quantity and days since the last sale when one exists; never-sold items have these blank.

**Edge cases**

- A sale dated in the future gives a negative number of days and therefore hides the item.

**Evidence** [inactive_sales_items.py L14–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/inactive_sales_items/inactive_sales_items.py#L14-L17) `execute`; [inactive_sales_items.py L63–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/inactive_sales_items/inactive_sales_items.py#L63-L95) `get_data`; [inactive_sales_items.py L98–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/inactive_sales_items/inactive_sales_items.py#L98-L100) `get_last_sale`

**Tests cited** `TestInactiveSalesItems.test_group_territory_includes_sales_of_child_territories`

---

<a id="e-acc-rpt-other-143"></a>

### E-ACC-RPT-OTHER-143 · Sales considered for inactivity

`validation` · trigger `report:Inactive Sales Items` · applies to Inactive Sales Items report · confidence high

The filter `based_on` must be Sales Order or Sales Invoice. All submitted documents of that type are read with their lines, returns excluded for invoices, with no company, date or permission filter. The sale date is the order date or posting date, and days are counted from it to the current date of the database. Only the most recent line per item and territory is kept, so the quantity shown is that of a single line.

**Refused when**

- `based_on` is neither Sales Order nor Sales Invoice: the value is reported as invalid.

**Porting notes**

- The query has no company filter and applies no record permissions.

**Evidence** [inactive_sales_items.py L103–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/inactive_sales_items/inactive_sales_items.py#L103-L145) `get_sales_details`

**Tests cited** `TestInactiveSalesItems.test_credit_note_is_not_an_order`

---

<a id="e-acc-rpt-other-144"></a>

### E-ACC-RPT-OTHER-144 · Territories listed

`report` · trigger `report:Inactive Sales Items` · applies to Inactive Sales Items report · confidence high

The territory filter selects that one territory; without it every territory is listed.

**Evidence** [inactive_sales_items.py L148–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/inactive_sales_items/inactive_sales_items.py#L148-L155) `get_territories`

---

<a id="e-acc-rpt-other-145"></a>

### E-ACC-RPT-OTHER-145 · Eligible items

`report` · trigger `report:Inactive Sales Items` · applies to Inactive Sales Items report · confidence high

Only enabled stock items that are not templates are listed, optionally limited to an item group with its sub-groups or to one item, and to items open to the companies the user is restricted to. Items are ordered by name.

**Evidence** [inactive_sales_items.py L158–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/inactive_sales_items/inactive_sales_items.py#L158-L179) `get_items`; [company_restriction.py L83–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L83-L97) `get_allowed_masters_condition`

**Tests cited** `TestInactiveSalesItems.test_item_group_includes_child_groups`, `TestInactiveSalesItems.test_item_templates_are_excluded`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-146"></a>

### E-ACC-RPT-OTHER-146 · Invalid Ledger Entries filter checks

`validation` · trigger `report:Invalid Ledger Entries` · applies to Invalid Ledger Entries report · confidence high

The report refuses to run without filters or a company, or when the From Date is later than the To Date.

**Refused when**

- No filters are passed.
- No company is selected.
- The From Date is later than the To Date.

**Evidence** [invalid_ledger_entries.py L11–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.py#L11-L23) `execute`; [invalid_ledger_entries.py L72–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.py#L72-L79) `validate_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestInvalidLedgerEntries.test_missing_filters_raises`

---

<a id="e-acc-rpt-other-147"></a>

### E-ACC-RPT-OTHER-147 · Vouchers referenced by active ledger rows

`report` · trigger `report:Invalid Ledger Entries` · applies to Invalid Ledger Entries report · confidence high

The report collects the distinct voucher type and number pairs, both as voucher and as against voucher, from general ledger entries that are not cancelled and payment ledger entries that are not delinked, for the company and posting date range. Pairs with an empty type or number are skipped. The account and voucher number filters also narrow this collection, as stated in [E-ACC-RPT-OTHER-148](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-148).

**Evidence** [invalid_ledger_entries.py L42–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.py#L42-L50) `get_data`; [invalid_ledger_entries.py L95–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.py#L95-L109) `get_active_vouchers_for_period`; [invalid_ledger_entries.py L112–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.py#L112-L129) `get_ledger_vouchers`

**Tests cited** `TestInvalidLedgerEntries.test_orphaned_gl_entries_flagged`, `TestInvalidLedgerEntries.test_period_filter_excludes_out_of_range`, `TestInvalidLedgerEntries.test_cancelled_gl_entries_not_flagged`

---

<a id="e-acc-rpt-other-148"></a>

### E-ACC-RPT-OTHER-148 · Account and voucher number filters

`report` · trigger `report:Invalid Ledger Entries` · applies to Invalid Ledger Entries report · confidence high

The `account` filter, a single value or a list, limits the ledger rows scanned. The `voucher_no` filter is matched against whichever voucher number column is being collected.

**Evidence** [invalid_ledger_entries.py L82–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.py#L82-L92) `build_query_filters`

**Tests cited** `TestInvalidLedgerEntries.test_account_filter_scopes_scan`, `TestInvalidLedgerEntries.test_voucher_no_filter_scopes_scan`, `TestInvalidLedgerEntries.test_account_filter_accepts_a_scalar`

---

<a id="e-acc-rpt-other-149"></a>

### E-ACC-RPT-OTHER-149 · A voucher is invalid unless it is submitted

`report` · trigger `report:Invalid Ledger Entries` · applies to Invalid Ledger Entries report · confidence high

For each voucher type, the referenced numbers that do not match a submitted document (`docstatus` 1) are listed by type and number, so cancelled, draft and deleted vouchers all appear. Numbers are sorted within a type.

**Evidence** [invalid_ledger_entries.py L53–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.py#L53-L62) `identify_cancelled_vouchers`; [invalid_ledger_entries.py L65–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.py#L65-L69) `get_submitted_vouchers`

**Tests cited** `TestInvalidLedgerEntries.test_payment_allocated_to_cancelled_invoice_flagged`, `TestInvalidLedgerEntries.test_gl_entries_of_deleted_voucher_flagged`, `TestInvalidLedgerEntries.test_healthy_voucher_not_flagged`

---

<a id="e-acc-rpt-other-150"></a>

### E-ACC-RPT-OTHER-150 · Purchase register rows and totals

`report` · trigger `report:Item-wise Purchase Register` · applies to Item-wise Purchase Register report · confidence high

After the date range check, one row is produced per purchase invoice line; with no lines the report is empty. Item name and group come from the line, else the Item master. Amount is the base net amount and rate is that amount per stock unit, or the amount itself when the stock quantity is zero. Money is in the company currency.

**Refused when**

- The From Date is later than the To Date.

**Formula**

rate = base_net_amount / stock_qty

**Evidence** [item_wise_purchase_register.py L20–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L20-L23) `execute`; [item_wise_purchase_register.py L26–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L26-L86) `_execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestItemWisePurchaseRegister.test_basic_report_output`

---

<a id="e-acc-rpt-other-151"></a>

### E-ACC-RPT-OTHER-151 · Columns of Inactive Sales Items

`report` · trigger `report:Inactive Sales Items` · applies to Inactive Sales Items report · confidence high

The columns are territory, item group, item, item name, customer, last order date (`last_order_date`), quantity and days since last order (`days_since_last_order`). The same labels are used whether the report is based on orders or invoices.

**Evidence** [inactive_sales_items.py L20–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/inactive_sales_items/inactive_sales_items.py#L20-L60) `get_columns`; [inactive_sales_items.py L14–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/inactive_sales_items/inactive_sales_items.py#L14-L17) `execute`

---

<a id="e-acc-rpt-other-152"></a>

### E-ACC-RPT-OTHER-152 · Columns of Invalid Ledger Entries

`report` · trigger `report:Invalid Ledger Entries` · applies to Invalid Ledger Entries report · confidence high

The report has two columns, voucher type and voucher number, the latter linking to a document of the row's voucher type.

**Evidence** [invalid_ledger_entries.py L26–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.py#L26-L39) `get_columns`

---

<a id="e-acc-rpt-other-153"></a>

### E-ACC-RPT-OTHER-153 · Expense account and receipt reference of a purchase line

`report` · trigger `report:Item-wise Purchase Register` · applies to Item-wise Purchase Register report · confidence high

On each purchase register line the expense account is the invoice's unrealized profit and loss account, else the line expense account, else the `stock_received_but_not_billed` account of the invoice company. The purchase receipt is the receipt named on the line; otherwise, when the line has a purchase order line (`po_detail`), it is every submitted Purchase Receipt that has a line for that order line, joined by commas, with no date or return filter. It is empty when there is neither.

**Evidence** [item_wise_purchase_register.py L54–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L54-L63) `_execute`; [item_wise_purchase_register.py L361–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L361-L362) `get_aii_accounts`; [item_wise_purchase_register.py L365–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L365-L385) `get_purchase_receipts_against_purchase_order`

**Tests cited** `TestItemWisePurchaseRegister.test_purchase_receipts_for_invoice_made_from_order`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-154"></a>

### E-ACC-RPT-OTHER-154 · Taxes and line total in the purchase register

`calculation` · trigger `report:Item-wise Purchase Register` · applies to Item-wise Purchase Register report · confidence high

Each tax column has a rate and amount per line, 0 when the line has none. Amounts flagged as other charges are totalled separately from taxes. The line total is base net amount plus tax plus other charges. With `group_by` set, the rows are grouped and subtotalled and no separate framework total row is added.

**Formula**

total = base_net_amount + total_tax + total_other_charges

**Evidence** [item_wise_purchase_register.py L88–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L88-L117) `_execute`; [item_wise_purchase_register.py L39–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L39-L48) `_execute`

**Tests cited** `TestItemWisePurchaseRegister.test_total_includes_other_charges`

---

<a id="e-acc-rpt-other-155"></a>

### E-ACC-RPT-OTHER-155 · Columns of the purchase register

`report` · trigger `report:Item-wise Purchase Register` · applies to Item-wise Purchase Register report · confidence high

The purchase register shows item code and item name (hidden when grouping by Item), item group (hidden when grouping by Item or Item Group), description, invoice, posting date, supplier and supplier name (hidden when grouping by Supplier), any columns supplied by a calling report, then payable account (`credit_to`), mode of payment, project, company, purchase order, purchase receipt, expense account, stock quantity, stock unit, rate (a float in the row currency) and amount (a currency). A percentage of grand total column is added when any grouping is chosen; the tax and total columns are appended after it.

**Evidence** [item_wise_purchase_register.py L120–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L120-L265) `get_columns`; [item_wise_purchase_register.py L29–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L29-L45) `_execute`

---

<a id="e-acc-rpt-other-156"></a>

### E-ACC-RPT-OTHER-156 · Purchase line filters

`report` · trigger `report:Item-wise Purchase Register` · applies to Item-wise Purchase Register report · confidence high

Each purchase register filter applies only when it has a value. Company, supplier and mode of payment must equal the invoice value; From Date and To Date bound the posting date inclusively; `item_code` matches the line; and `item_group` matches the line's item group against the chosen group and all its descendants.

**Evidence** [item_wise_purchase_register.py L268–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L268-L289) `apply_conditions`

**Tests cited** `TestItemWisePurchaseRegister.test_item_group_filter_includes_child_groups`

---

<a id="e-acc-rpt-other-157"></a>

### E-ACC-RPT-OTHER-157 · Purchase lines read

`permission` · trigger `report:Item-wise Purchase Register` · applies to Item-wise Purchase Register report · confidence high

The purchase register reads the lines of every submitted Purchase Invoice that passes the filters, joining the Item master where one exists so that lines without an item are kept. There is no filter on returns or opening entries, so both are listed. The user permission conditions on Purchase Invoice apply, and ordering is decided by the grouping.

**Evidence** [item_wise_purchase_register.py L292–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L292-L358) `get_items`

---

<a id="e-acc-rpt-other-158"></a>

### E-ACC-RPT-OTHER-158 · Sales register rows

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

After the date range check, one row is produced per sales invoice line, or nothing when there are no lines. Item name and group come from the line, else the Item master. Customer name and group come from the current Customer record, else the invoice. Mode of payment lists the payment modes recorded on the invoice.

**Refused when**

- The From Date is later than the To Date.

**Evidence** [item_wise_sales_register.py L23–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L23-L26) `execute`; [item_wise_sales_register.py L29–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L29-L82) `_execute`; [item_wise_sales_history.py L176–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L176-L183) `get_customer_details`; [sales_register.py L675–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L675-L689) `get_mode_of_payments`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestItemWiseSalesRegister.test_basic_report_output`

---

<a id="e-acc-rpt-other-159"></a>

### E-ACC-RPT-OTHER-159 · Rate, amount, taxes and total of a sales line

`calculation` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

When the stock unit differs from the line unit and the stock quantity is non-zero, the rate is base net rate times quantity divided by stock quantity; otherwise it is the base net rate. Amount is the base net amount. Tax amounts are split into taxes and other charges, and the total is amount plus both, in the company currency. With `group_by`, rows are grouped with subtotals.

**Formula**

rate = base_net_rate * qty / stock_qty

**Evidence** [item_wise_sales_register.py L84–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L84-L120) `_execute`

---

<a id="e-acc-rpt-other-160"></a>

### E-ACC-RPT-OTHER-160 · Grouped output with subtotals and grand total

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

Grouped output assumes the lines arrive ordered by the group value. The grand total of line totals is computed first and each row gets its percentage of it. When the group value changes, the finished subtotal and a blank row are written and the subtotal is added into the grand total. After the last row, the last subtotal has its percentage recomputed from its own total, then it, a blank row and the grand total row (labelled Total) are written. Subtotal and grand total rows are marked `bold`.

**Edge cases**

- If a group value appears again after other groups, its earlier subtotal row is reused: it keeps accumulating, is written again and is added to the grand total again.

**Porting notes**

- A port should group by value rather than rely on the query ordering.

**Evidence** [item_wise_sales_register.py L129–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L129-L158) `get_grouped_data`; [item_wise_sales_register.py L729–777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L729-L777) `add_total_row`

**Tests cited** `TestItemWiseSalesRegister.test_percent_of_grand_total_follows_filters`, `TestItemWiseSalesRegister.test_grouped_report_with_zero_grand_total`

---

<a id="e-acc-rpt-other-161"></a>

### E-ACC-RPT-OTHER-161 · Percentage of grand total

`calculation` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

The percentage is the value over the grand total times 100, or 0 when the grand total is zero.

**Formula**

percent = value / grand total * 100

**Evidence** [item_wise_sales_register.py L161–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L161-L162) `get_percent`

**Tests cited** `TestItemWiseSalesRegister.test_grouped_report_with_zero_grand_total`

---

<a id="e-acc-rpt-other-162"></a>

### E-ACC-RPT-OTHER-162 · Subtotal accumulation

`calculation` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

Subtotal and grand total rows add stock quantity, amount, total tax, other charges, total, percentage and each tax amount column.

**Evidence** [item_wise_sales_register.py L812–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L812-L823) `add_sub_total_row`

**Tests cited** `TestItemWiseSalesRegister.test_subtotal_rows_include_other_charges`

---

<a id="e-acc-rpt-other-163"></a>

### E-ACC-RPT-OTHER-163 · Group key and label

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

Grouping by Item keys on item code and writes the subtotal label in the `invoice` column. Grouping by Invoice keys on the line's invoice (`parent`), and every other grouping keys on the field named after the grouping; these write the label in the `item_code` column. The label is item code and name for Item when they differ (else the code), party and party name for Customer or Supplier when they differ (else the party), and otherwise the group value.

**Edge cases**

- Keys and labels come from the invoice query record, not from the displayed row, so a customer group or customer name shown on a line from the current master can differ from the one used for its subtotal.

**Evidence** [item_wise_sales_register.py L798–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L798-L809) `get_group_by_and_display_fields`; [item_wise_sales_register.py L780–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L780-L795) `get_display_value`; [item_wise_sales_register.py L136–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L136-L149) `get_grouped_data`; [item_wise_sales_register.py L67–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L67-L68) `_execute`

---

<a id="e-acc-rpt-other-164"></a>

### E-ACC-RPT-OTHER-164 · Income account shown on a sales line

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

A line with deferred revenue (`enable_deferred_revenue`) shows the deferred revenue account; else an invoice to an internal customer shows the unrealized profit and loss account; else the line income account.

**Evidence** [item_wise_sales_register.py L165–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L165-L171) `get_income_account`

---

<a id="e-acc-rpt-other-165"></a>

### E-ACC-RPT-OTHER-165 · Columns of the sales register

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

The sales register shows item code and name (hidden when grouping by Item), item group (hidden for Item or Item Group), description, invoice, posting date, customer group (hidden for Customer), customer and customer name (hidden for Customer or Customer Group), any columns supplied by a calling report, receivable account (`debit_to`), mode of payment, territory (hidden for Territory), project, company, sales order, delivery document (linking by `delivery_doctype`), income account, cost center, stock quantity, stock unit, rate (a float in the row currency) and amount. A percentage of grand total column is added for any grouping.

**Evidence** [item_wise_sales_register.py L174–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L174-L280) `get_columns`; [item_wise_sales_register.py L282–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L282-L354) `get_columns`

---

<a id="e-acc-rpt-other-166"></a>

### E-ACC-RPT-OTHER-166 · Sales line filters: party, dates, payment and warehouse

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

Company and customer match the invoice, the date range is inclusive, and `mode_of_payment` keeps invoices with that payment mode. A group warehouse selects the warehouses strictly inside it in the tree; a non-group warehouse is matched exactly.

**Evidence** [item_wise_sales_register.py L357–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L357-L385) `apply_conditions`

---

<a id="e-acc-rpt-other-167"></a>

### E-ACC-RPT-OTHER-167 · Sales line filters: item attributes and income account

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

`brand` and `item_code` match the line. A group `item_group` includes its descendants. `income_account` matches the line income account, the deferred revenue account or the invoice unrealized profit and loss account. Extra conditions supplied by a calling report are matched on invoice fields.

**Evidence** [item_wise_sales_register.py L387–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L387-L411) `apply_conditions`; [item_wise_sales_register.py L357–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L357-L357) `apply_conditions`

---

<a id="e-acc-rpt-other-168"></a>

### E-ACC-RPT-OTHER-168 · Ordering by grouping

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

The sales and purchase line queries are ordered by grouping. Without grouping, rows are ordered by posting date and then item group, both descending. Invoice grouping orders by invoice descending, Item and Item Group ascending by that field, and Customer, Customer Group, Territory and Supplier descending by that field.

**Evidence** [item_wise_sales_register.py L414–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L414-L431) `apply_order_by_conditions`; [item_wise_purchase_register.py L356–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.py#L356-L356) `get_items`

---

<a id="e-acc-rpt-other-169"></a>

### E-ACC-RPT-OTHER-169 · Sales lines read

`permission` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

The sales register reads the lines of submitted Sales Invoices, joining the Item master where one exists, under the user permission conditions on Sales Invoice. There is no filter on returns or opening entries, so both are listed. A missing territory or customer group reads as Not Specified. The `customer` and `customer_group` filters match the invoice value exactly, and extra columns requested by a calling report are read from the invoice or from the document type they name.

**Edge cases**

- The customer group filter here does not include child groups.

**Evidence** [item_wise_sales_register.py L434–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L434-L512) `get_items`

---

<a id="e-acc-rpt-other-170"></a>

### E-ACC-RPT-OTHER-170 · Delivery document of a sales line

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

A line made from a delivery note shows that Delivery Note. Otherwise, when the invoice updates stock, the invoice itself is shown as the delivery document. Otherwise all submitted Delivery Notes with a line for the sales order line are listed, joined by commas, with no date or return filter; the cell is empty when there are none.

**Evidence** [item_wise_sales_register.py L515–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L515-L523) `get_delivery_document`; [item_wise_sales_register.py L526–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L526-L544) `get_delivery_notes_against_sales_order`

**Tests cited** `TestItemWiseSalesRegister.test_delivery_notes_for_invoice_made_from_order`, `TestItemWiseSalesRegister.test_update_stock_invoice_is_its_own_delivery`, `TestItemWiseSalesRegister.test_update_stock_invoice_for_partly_delivered_order`

---

<a id="e-acc-rpt-other-171"></a>

### E-ACC-RPT-OTHER-171 · Grand total of submitted documents helper

`calculation` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

A helper sums `base_grand_total` of all submitted documents of a given type posted between `from_date` and `to_date`, without a company filter, a missing sum counting as 0. No caller of it was found in the application.

**Evidence** [item_wise_sales_register.py L547–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L547-L557) `get_grand_total`

---

<a id="e-acc-rpt-other-172"></a>

### E-ACC-RPT-OTHER-172 · Tax rows gathered per invoice line

`report` · trigger `report:Item-wise Sales Register; get_tax_details_query is also used by the VAT Audit Report` · applies to Item-wise Sales Register report · confidence high

Taxes come from the item-wise tax detail records of the listed lines, joined to their tax rows and account type. For purchases only rows of category Total or Valuation and Total with a non-zero amount are used.

**Evidence** [item_wise_sales_register.py L560–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L560-L589) `get_tax_accounts`; [item_wise_sales_register.py L705–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L705-L726) `get_tax_details_query`; [vat_audit_report.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L12-L12) `<module>`

---

<a id="e-acc-rpt-other-173"></a>

### E-ACC-RPT-OTHER-173 · Tax columns and per line tax amounts

`calculation` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

Tax columns are keyed by the tax account (`account_head`), or the description when there is none, and a column appears only when some line has a non-zero amount for it. Each amount is rounded to the tax amount precision (default 2) and then added per line and account. A zero rate reads as NA. The amount counts as other charges when the account type of the first tax row seen for that line and account is not Tax. Columns are sorted by key, each with a rate and an amount, followed by total tax, total other charges, total and a hidden currency column.

**Evidence** [item_wise_sales_register.py L589–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L589-L673) `get_tax_accounts`

**Tests cited** `TestItemWiseSalesRegister.test_tax_columns_are_split_by_account`

---

<a id="e-acc-rpt-other-174"></a>

### E-ACC-RPT-OTHER-174 · Combining rates on the same account

`calculation` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

Several tax rows on one account for a line have their rates added; if any of them has no rate the result is NA.

**Evidence** [item_wise_sales_register.py L697–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L697-L702) `combine_tax_rates`

**Tests cited** `TestItemWiseSalesRegister.test_tax_rows_on_same_account_combine_rates`

---

<a id="e-acc-rpt-other-175"></a>

### E-ACC-RPT-OTHER-175 · Stable column keys for accounts

`report` · trigger `report:Item-wise Sales Register` · applies to Item-wise Sales Register report · confidence high

The column key is the scrubbed account name. When another account in the books scrubs to the same key, a suffix of 8 hexadecimal characters of a SHA-256 hash of the account name is appended, so each account keeps its own column whatever the filters.

**Evidence** [item_wise_sales_register.py L676–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L676-L687) `get_column_key`; [item_wise_sales_register.py L690–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L690-L694) `has_scrubbed_name_clash`

**Tests cited** `TestItemWiseSalesRegister.test_accounts_with_same_scrubbed_name_keep_their_own_columns`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-176"></a>

### E-ACC-RPT-OTHER-176 · Unbilled rows: amounts

`calculation` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

After the company permission check, each delivery or receipt line shows its base amount, the billed amount, the returned amount and the pending amount. Billed is the stored `billed_amt` minus what invoices dated after the as-on date billed, times the conversion rate (1 when empty). Returned is base rate times returned quantity over the conversion factor. Precision is that of `billed_amt`, default 2.

**Refused when**

- The user may not select Company, or has Company user permissions that do not include the requested company: the report is refused.

**Formula**

pending = base amount - (billed amount - billed later) * conversion rate - base rate * returned quantity / conversion factor

**Evidence** [non_billed_report.py L40–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L40-L93) `get_ordered_to_be_billed_data`; [trial_balance.py L51–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L51-L66) `validate_company_permission`

---

<a id="e-acc-rpt-other-177"></a>

### E-ACC-RPT-OTHER-177 · Unbilled rows: which lines qualify

`report` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence medium

A line qualifies when its document is submitted, belongs to the company, is dated on or before the as-on date and is not Closed; a Completed document is kept only if it has billing after that date. The line `amount` must be positive and the item must be a stock item or a fixed asset. In addition, either order-level billing moved after the date, or `base_amount` minus the billed amount minus the returned amount is above 0, where the billed amount is first rounded to the precision of `billed_amt` (2 when that precision is empty or 0) and the returned amount is not rounded. For Delivery Notes, lines billed in full by quantity are then excluded (see [E-ACC-RPT-OTHER-179](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-179)), and after the query the later order billing is removed, which can drop further rows (see [E-ACC-RPT-OTHER-178](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-178)). The reference filter narrows to one document, and rows are ordered by the field and direction the calling report supplies.

**Conditions**

- The billed amount is rounded before the pending test.
- The quantity exclusion applies only where the document type links set `billed_by_qty`.

**Edge cases**

- Return documents drop out because their line amounts are not positive.

**Evidence** [non_billed_report.py L94–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L94-L116) `get_ordered_to_be_billed_data`; [non_billed_report.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L61-L61) `get_ordered_to_be_billed_data`; [non_billed_report.py L108–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L108-L108) `get_ordered_to_be_billed_data`; [non_billed_report.py L44–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L44-L49) `get_ordered_to_be_billed_data`

**Tests cited** `TestReceivedItemsToBeBilled.test_reference_field_filter_limits_to_single_receipt`, `TestReceivedItemsToBeBilled.test_posting_date_cutoff_excludes_later_receipts`, `TestReceivedItemsToBeBilled.test_fixed_asset_receipt_is_listed`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-acc-rpt-other-178"></a>

### E-ACC-RPT-OTHER-178 · Removing order billing applied after the date

`calculation` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

For each row where part of the billing was spread from the order only after the as-on date, that difference is subtracted from the billed amount and added to the pending amount; a negative difference therefore raises billed and lowers pending. Such a row is dropped if its amount minus the rounded billed amount minus the returned amount is then not above 0. Other rows are kept unchanged.

**Evidence** [non_billed_report.py L119–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L119-L130) `deduct_order_billed_later`

---

<a id="e-acc-rpt-other-179"></a>

### E-ACC-RPT-OTHER-179 · Delivery lines billed in full by quantity

`report` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

For Delivery Notes, a line whose invoiced quantity as on the date reaches its quantity net of returns is left out even if the amount billed is lower.

**Formula**

keep when billed quantity &lt; quantity - returned quantity / conversion factor

**Evidence** [non_billed_report.py L133–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L133-L145) `exclude_billed_in_full_by_qty`; [non_billed_report.py L113–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L113-L114) `get_ordered_to_be_billed_data`

**Tests cited** `TestDeliveredItemsToBeBilled.test_delivery_note_billed_in_full_at_a_lower_rate_drops_out`

---

<a id="e-acc-rpt-other-180"></a>

### E-ACC-RPT-OTHER-180 · Invoices counted against a delivery or receipt line

`report` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

Billing per delivery or receipt line sums, in the invoice's own currency, the lines of submitted invoices linked to it, through `dn_detail` for Delivery Notes and `pr_detail` for Purchase Receipts. Return invoices are skipped unless they are flagged to update billing (`update_billed_amount_in_delivery_note` or `update_billed_amount_in_purchase_receipt`). Billing after the date counts invoices posted later than the as-on date.

**Evidence** [non_billed_report.py L148–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L148-L151) `get_billed_after`; [non_billed_report.py L154–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L154-L167) `get_billed_against_rows`; [non_billed_report.py L15–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L15-L37) `<module>`

**Tests cited** `TestReceivedItemsToBeBilled.test_billing_after_the_as_on_date_is_not_deducted`, `TestReceivedItemsToBeBilled.test_later_debit_note_not_updating_billing_is_ignored`

---

<a id="e-acc-rpt-other-181"></a>

### E-ACC-RPT-OTHER-181 · Returned quantity as on the date

`calculation` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

Returned quantity per original line is the negated sum of `stock_qty` over submitted returns posted on or before the as-on date, linked through `dn_detail` for Delivery Notes and `purchase_receipt_item` for Purchase Receipts. For Purchase Receipts, rows flagged `return_qty_from_rejected_warehouse` are excluded, so only returns of accepted quantity count.

**Evidence** [non_billed_report.py L170–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L170-L185) `get_returned_as_on`; [non_billed_report.py L15–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L15-L37) `<module>`

**Tests cited** `TestReceivedItemsToBeBilled.test_returning_rejected_qty_keeps_the_pending_amount`

---

<a id="e-acc-rpt-other-182"></a>

### E-ACC-RPT-OTHER-182 · Project column source

`report` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

For supplier documents the project is read from the line, for customer documents from the header.

**Evidence** [non_billed_report.py L188–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L188-L191) `get_project_field`

---

<a id="e-acc-rpt-other-183"></a>

### E-ACC-RPT-OTHER-183 · Order billing that reached a line after the date

`calculation` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

Some invoices are raised against an order line rather than a delivery or receipt, and that billing is spread over the line's deliveries or receipts. The report examines order lines billed by invoices after the as-on date and, for Delivery Notes, lines delivered from an invoice after it; with none, nothing is adjusted. It computes the spread twice, with all billing and with billing up to the date, using the per-order-line totals and the billing already linked to each row. For each row the difference is multiplied by the row conversion rate, rounded to the precision of the billed amount, and recorded only when not zero.

**Formula**

billed later = round((share today - share as on date) * conversion rate, precision)

**Evidence** [order_billing_as_on.py L18–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L18-L24) `OrderBillingAsOn.__init__`; [order_billing_as_on.py L26–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L26-L54) `OrderBillingAsOn.get_billed_later`; [order_billing_as_on.py L56–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L56-L66) `OrderBillingAsOn.get_line_billed_later`; [order_billing_as_on.py L72–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L72-L80) `OrderBillingAsOn.spread`

**Tests cited** `TestReceivedItemsToBeBilled.test_order_billing_after_the_as_on_date_is_not_deducted`, `TestReceivedItemsToBeBilled.test_order_billing_at_another_rate_after_the_as_on_date_is_spread_by_qty`, `TestReceivedItemsToBeBilled.test_fractional_order_billing_later_is_converted_before_rounding`

---

<a id="e-acc-rpt-other-184"></a>

### E-ACC-RPT-OTHER-184 · Invoice credits on delivery lines from invoices

`calculation` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

For Delivery Notes, a line made from an invoice (`si_detail`) has that invoice line's credits deducted from its amount: all credits for the present figure, and credits posted up to the as-on date for the as-on figure, which is 0 when the invoice and delivery were not both posted by then. A credit is a submitted return invoice line against that invoice line that does not update stock, updates billing in both delivery note and sales order, and names no delivery note line. The credit total is allocated once across the deliveries of the invoice line, each taking at most its own amount.

**Evidence** [order_billing_as_on.py L37–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L37-L47) `OrderBillingAsOn.get_billed_later`; [delivery_note.py L1284–1319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1284-L1319) `get_invoice_credits`; [order_billing_as_on.py L171–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L171-L184) `OrderBillingAsOn.get_rows`

**Tests cited** `TestDeliveredItemsToBeBilled.test_credit_note_after_the_as_on_date_is_not_deducted_from_a_later_delivery`

---

<a id="e-acc-rpt-other-185"></a>

### E-ACC-RPT-OTHER-185 · Order lines that need the computation

`report` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

The computation of later order billing examines an order line when a submitted invoice line that names the order line belongs to an invoice posted strictly after the as-on date. For Delivery Notes (the only type with an invoiced-row link, `invoiced_row_link`) an order line is also examined when a submitted, non-return delivery posted after the as-on date has a line that carries both an invoice-line link and the order line, even if no invoice follows. The two lists are merged without duplicates. When the merged list is empty, the result is empty and no further query runs.

**Conditions**

- The invoice search requires a non-empty order-line link on the invoice line; it applies no company, return or billing-flag filter.
- The delivery search runs only when `invoiced_row_link` is set for the document type.

**Evidence** [order_billing_as_on.py L82–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L82-L93) `OrderBillingAsOn.get_order_lines_billed_after`; [order_billing_as_on.py L95–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L95-L111) `OrderBillingAsOn.get_order_lines_delivered_from_invoice_after`; [order_billing_as_on.py L29–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L29-L33) `OrderBillingAsOn.get_billed_later`

---

<a id="e-acc-rpt-other-186"></a>

### E-ACC-RPT-OTHER-186 · Amounts billed per order line or per delivery or receipt line

`report` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

Both billing queries read lines of submitted invoices and group them by a link. A return invoice is counted only when its billing flag (the field named by `billing_flag`) equals 1. Each query sums the line `amount` over all invoices (`amount`) and over only those posted on or before the as-on date (`amount_then`). The order-line query takes only the examined order lines, only invoices that do not update stock (`update_stock` is 0) and only lines with no delivery or receipt row link, and it also sums the line quantity in total (`qty`) and up to the date (`qty_then`). The row query takes only the lines whose delivery or receipt row link is one of the given row names, has no stock-update condition and sums no quantity; it returns nothing without querying when there are no rows.

**Conditions**

- The invoice is submitted and, when it is a return, its billing flag equals 1.
- Order-line query only: the invoice does not update stock, the order line is one of the examined ones and the line has no delivery or receipt row link.

**Edge cases**

- The sums use the invoice line `amount`, not a base amount; conversion is applied later to the difference.

**Formula**

amount = sum(line amount); amount_then = sum(line amount where invoice posting date &lt;= as-on date); order-line query only: qty = sum(line qty), qty_then = sum(line qty where posting date &lt;= as-on date)

**Evidence** [order_billing_as_on.py L113–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L113-L123) `OrderBillingAsOn.get_billed_against_order_lines`; [order_billing_as_on.py L125–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L125-L130) `OrderBillingAsOn.get_billed_against_rows`; [order_billing_as_on.py L132–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L132-L147) `OrderBillingAsOn.get_billed_query`; [order_billing_as_on.py L149–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L149-L150) `OrderBillingAsOn.sum_till_date`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-acc-rpt-other-187"></a>

### E-ACC-RPT-OTHER-187 · Order of spreading over deliveries

`report` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

The lines that receive the order billing are the lines of submitted, non-return deliveries or receipts that belong to the examined order lines, whatever their posting date. They are ordered by posting date, posting time, document name and line number (`idx`), and each carries its amount, quantity and conversion rate (1 when null). For Delivery Notes each line also carries its invoice line (`si_detail`), and `invoice_as_on_date` is filled only when the Sales Invoice named in `against_sales_invoice` and the delivery are both posted on or before the as-on date.

**Conditions**

- The invoice join is added only when `invoiced_row_link` is set, which the class takes from the document type links.

**Edge cases**

- Deliveries posted after the as-on date also take part in the as-on spread; only the billed totals are limited by date.
- No company filter is applied; the order lines alone select the rows.

**Evidence** [order_billing_as_on.py L152–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L152-L185) `OrderBillingAsOn.get_rows`

---

<a id="e-acc-rpt-other-188"></a>

### E-ACC-RPT-OTHER-188 · Choosing the spreading method

`calculation` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

For one order line, a pool is opened with the amount and quantity billed against that order line, with missing values read as zero. For Purchase Receipt each line takes its share by the receipt fill ([E-ACC-RPT-OTHER-190](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-190)). For other documents, that is Delivery Note, the pool is first reduced by the deliveries that were made from invoices and each line then takes its share by the delivery fill ([E-ACC-RPT-OTHER-189](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-189)). Lines take in the order in which they were read, and each is given the billed figure that invoices made against that line hold for the requested field (zero when none). The rows are grouped by order line so that each order line has its own pool.

**Steps**

1. Group the delivery or receipt lines by `order_detail`, keeping their order.
2. Open a pool from the order line amount and quantity.
3. For a delivery, first run `bill_deliveries_from_invoice`.
4. Give each line its share and return the shares keyed by line name.

**Evidence** [order_billing_as_on.py L68–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L68-L80) `OrderBillingAsOn.spread`; [order_billing_as_on.py L191–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L191-L193) `OrderBillingPool.__init__`; [order_billing_as_on.py L227–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L227-L231) `group_by_order_line`

---

<a id="e-acc-rpt-other-189"></a>

### E-ACC-RPT-OTHER-189 · Delivery fill, first in first out

`calculation` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

Before the first-in, first-out fill of delivery lines, every line made from an invoice (it has an `si_detail`) is served: the values of the requested line field (`amount`, or `amount_then` for the as-on spread) of all such lines are summed and taken out of the pool, which does not go below 0. Such a line then takes exactly its own value of that field. Every other line takes nothing when the pool is 0 or less or when the amount billed directly on the line already reaches the line `amount`; otherwise it takes the smaller of the line amount less that direct billing and what is left in the pool, and the pool is reduced by it.

**Edge cases**

- The line `amount` of a delivery made from an invoice has already had invoice credits deducted by the caller, and its `amount_then` is 0 when `invoice_as_on_date` is empty.
- The cap on other lines uses the same line `amount` in both the present and the as-on spread.

**Formula**

pool = max(pool - sum(field value of lines made from invoices), 0); share = min(amount - billed, pool)

**Evidence** [order_billing_as_on.py L195–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L195-L200) `OrderBillingPool.bill_deliveries_from_invoice`; [order_billing_as_on.py L202–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L202-L210) `OrderBillingPool.take_for_delivery`; [order_billing_as_on.py L42–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L42-L47) `OrderBillingAsOn.get_billed_later`

---

<a id="e-acc-rpt-other-190"></a>

### E-ACC-RPT-OTHER-190 · Receipt fill by quantity or amount

`calculation` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

A receipt line takes nothing when the pool amount is zero or when the amount billed directly on the line already reaches the line amount. A line with no direct billing, while the pool quantity is greater than the line quantity, takes the pool amount times the line quantity divided by the pool quantity, and the line quantity is taken off the pool quantity. Every other line takes the smaller of its unbilled amount and the pool amount, and the pool quantity is multiplied by one minus the share over the pool amount. In both cases the share is then taken off the pool amount. No rounding is applied inside the fill.

**Edge cases**

- The share taken by quantity is not capped at the line amount.
- A negative pool amount (net returns against the order line) is not treated as empty, so a negative share can be given.
- A pool quantity not greater than the line quantity sends the line to the amount branch.

**Formula**

by quantity: share = pool amount * line qty / pool qty; otherwise: share = min(amount - billed, pool amount), pool qty = pool qty * (1 - share / pool amount)

**Evidence** [order_billing_as_on.py L212–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L212-L224) `OrderBillingPool.take_for_receipt`

**Tests cited** `TestReceivedItemsToBeBilled.test_order_billing_at_another_rate_after_the_as_on_date_is_spread_by_qty`, `TestReceivedItemsToBeBilled.test_fractional_order_billing_later_is_converted_before_rounding`

---

<a id="e-acc-rpt-other-191"></a>

### E-ACC-RPT-OTHER-191 · Payment type and party type must agree

`validation` · trigger `report:Payment Period Based On Invoice Date` · applies to Payment Period Based On Invoice Date report · confidence high

The report first refuses a date range whose From Date is after the To Date, then refuses the Incoming payment type combined with party type Supplier, and the Outgoing payment type combined with party type Customer. The payment type is compared with the translated words, and the party type with the literal names. The party type filter is used for this check only.

**Refused when**

- Incoming is chosen with party type Supplier.
- Outgoing is chosen with party type Customer.
- The From Date is later than the To Date.

**Edge cases**

- The date check is skipped when either date is empty, and missing filters are treated as an empty set.

**Evidence** [payment_period_based_on_invoice_date.py L18–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L18-L27) `execute`; [payment_period_based_on_invoice_date.py L75–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L75-L83) `validate_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestPaymentPeriodBasedOnInvoiceDate.test_invalid_payment_type_party_type_combo_throws`

---

<a id="e-acc-rpt-other-192"></a>

### E-ACC-RPT-OTHER-192 · Ageing each payment from the invoice date

`calculation` · trigger `report:Payment Period Based On Invoice Date` · applies to Payment Period Based On Invoice Date report · confidence high

For each listed payment that names an invoice, the report takes the payment posting date as the ageing date and the invoice posting date as the start, and sets `age` to the days between them. The whole payment amount goes into one of four ranges built from the limits 30, 60 and 90: the first range whose limit is greater than or equal to the age, otherwise the fourth. The delay in payment is the payment date minus the invoice due date in days, added to the row only when the invoice has a due date.

**Steps**

1. Start every range at 0 and treat the payment amount as the figure to place.
2. When the payment names an invoice and that invoice has a posting date, compute the age and place the amount.
3. When the invoice has a due date, append the delay.

**Edge cases**

- A payment made before the invoice date has a negative age and falls in the first range.
- A payment whose invoice date is not found has no age and stays 0 in every range.
- A payment before the due date gives a negative delay; without a due date the delay cell is left out of the row.

**Formula**

age = payment date - invoice date; delay = payment date - due date

**Evidence** [payment_period_based_on_invoice_date.py L28–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L28-L72) `execute`; [accounts_receivable.py L860–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L860-L872) `ReceivablePayableReport.get_ageing_data`

**Tests cited** `TestPaymentPeriodBasedOnInvoiceDate.test_paid_amount_lands_in_0_30_bucket`, `TestPaymentPeriodBasedOnInvoiceDate.test_paid_amount_lands_in_30_60_bucket`, `TestPaymentPeriodBasedOnInvoiceDate.test_payment_over_90_days_lands_in_90_above_bucket`

---

<a id="e-acc-rpt-other-193"></a>

### E-ACC-RPT-OTHER-193 · Columns of the payment period report

`report` · trigger `report:Payment Period Based On Invoice Date` · applies to Payment Period Based On Invoice Date report · confidence high

The report shows, in this order: payment document type and document, party type and party, posting date, invoice (a Purchase Invoice link when the payment type is Outgoing, otherwise a Sales Invoice link), invoice posting date, due date, amount, remarks, age, the ranges labelled 0-30, 30-60, 60-90 and 90 Above, and delay in payment in days.

**Evidence** [payment_period_based_on_invoice_date.py L86–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L86-L146) `get_columns`

**Tests cited** `TestPaymentPeriodBasedOnInvoiceDate.test_columns_expose_expected_age_buckets`

---

<a id="e-acc-rpt-other-194"></a>

### E-ACC-RPT-OTHER-194 · Payment ledger rows counted as payments

`report` · trigger `report:Payment Period Based On Invoice Date` · applies to Payment Period Based On Invoice Date report · confidence high

The ledger part of the report lists payment ledger entries that are not delinked, whose voucher is a Payment Entry or a Journal Entry. When the payment type is Outgoing they must be against a Purchase Invoice for party type Supplier; for any other value they must be against a Sales Invoice for party type Customer. The party, From Date, To Date (both inclusive) and company filters apply when given. The amount shown is the ledger `amount` with its sign reversed, so a payment is positive and a refund negative. The rows of payments recorded on invoices ([E-ACC-RPT-OTHER-196](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-196)) are appended after these.

**Edge cases**

- No ordering is applied to the ledger rows.
- An empty payment type selects Sales Invoices here, while the invoice dates are then read from Purchase Invoices ([E-ACC-RPT-OTHER-197](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-197)), so those rows get no age.

**Evidence** [payment_period_based_on_invoice_date.py L149–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L149-L173) `get_conditions`; [payment_period_based_on_invoice_date.py L188–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L188-L207) `get_entries`

**Tests cited** `TestPaymentPeriodBasedOnInvoiceDate.test_only_payments_are_listed`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-195"></a>

### E-ACC-RPT-OTHER-195 · Party restrictions on payment rows

`permission` · trigger `report:Payment Period Based On Invoice Date` · applies to Payment Period Based On Invoice Date report · confidence high

The ledger rows are limited by the user permission conditions on Payment Ledger Entry. In addition, the user's permissions for the party type (Customer or Supplier) are read, and those that apply to Payment Ledger Entry or to all document types (empty `applicable_for`) become the only parties allowed. This explicit restriction is needed because the party is a dynamic link that the general conditions skip. When no such permission exists, no party restriction is added.

**Evidence** [payment_period_based_on_invoice_date.py L175–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L175-L179) `get_conditions`; [payment_period_based_on_invoice_date.py L182–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L182-L185) `get_allowed_parties`; [permissions.py L814–821](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L821) `filter_allowed_docs_for_doctype`

**Tests cited** `TestPaymentPeriodBasedOnInvoiceDate.test_user_sees_payments_of_permitted_customers_only`, `TestPaymentPeriodBasedOnInvoiceDate.test_customer_permission_for_other_doctype_does_not_restrict`

---

<a id="e-acc-rpt-other-196"></a>

### E-ACC-RPT-OTHER-196 · Payments recorded on the invoice itself

`report` · trigger `report:Payment Period Based On Invoice Date` · applies to Payment Period Based On Invoice Date report · confidence high

Payments recorded on the invoice itself are added from submitted invoices of the chosen company. For the Outgoing type these are Purchase Invoices marked paid (`is_paid`), with the amount `base_paid_amount`; otherwise they are POS Sales Invoices (`is_pos`), with the amount `base_paid_amount` less `base_change_amount`. Rows with a zero amount are left out. The party and inclusive date filters and the user's permission conditions on the invoice type apply. Each row is aged against itself, except that a return with `return_against` and without `update_outstanding_for_self` is aged against the original invoice.

**Edge cases**

- Returns with a negative paid amount are included.
- Without a company filter the company condition matches no invoice.

**Formula**

amount = base paid amount - base change amount (Sales); base paid amount (Purchase)

**Evidence** [payment_period_based_on_invoice_date.py L210–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L210-L255) `get_paid_invoice_entries`

**Tests cited** `TestPaymentPeriodBasedOnInvoiceDate.test_cash_invoice_payments_are_listed`

---

<a id="e-acc-rpt-other-197"></a>

### E-ACC-RPT-OTHER-197 · Invoice dates used for ageing

`report` · trigger `report:Payment Period Based On Invoice Date` · applies to Payment Period Based On Invoice Date report · confidence high

For ageing, the report loads the name, posting date and due date of all submitted invoices of the company, without party or date limits: Sales Invoices when the payment type is Incoming, otherwise Purchase Invoices. A payment's invoice is looked up by name in this set.

**Porting notes**

- Every submitted invoice of the company is loaded.

**Evidence** [payment_period_based_on_invoice_date.py L258–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L258-L274) `get_invoice_posting_date_map`

---

<a id="e-acc-rpt-other-198"></a>

### E-ACC-RPT-OTHER-198 · POS Register flow and grouping

`report` · trigger `report:POS Register` · applies to POS Register report · confidence high

With no filters at all the POS Register returns no columns and no rows. Otherwise it validates the filters, reads the entries and, unless they are grouped by payment method, writes on each row the payment modes of its invoice joined by commas. Without grouping the rows are returned as they are. With grouping, rows are collected by the grouping value in the order each value first appears, each group is followed by its subtotal and a blank row, and the grouping column is moved to the first position. No report total row is added here.

**Steps**

1. Return empty columns and data when filters are missing.
2. Validate, build columns and read the entries.
3. Concatenate payment modes unless grouping by `mode_of_payment`.
4. Group, subtotal and move the grouping column first.

**Evidence** [pos_register.py L16–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L16-L50) `execute`; [pos_register.py L118–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L118-L122) `concat_mode_of_payments`; [sales_register.py L675–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L675-L689) `get_mode_of_payments`

---

<a id="e-acc-rpt-other-199"></a>

### E-ACC-RPT-OTHER-199 · Grouping field of the POS Register

`report` · trigger `report:POS Register` · applies to POS Register report · confidence high

The group-by choice POS Profile groups on `pos_profile`, Cashier on the invoice owner (`owner`), Customer on `customer` and Payment Method on `mode_of_payment`. Any other value, including an empty one, means no grouping. The choice is compared with these untranslated words.

**Evidence** [pos_register.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L195-L207) `get_group_by_field`

---

<a id="e-acc-rpt-other-200"></a>

### E-ACC-RPT-OTHER-200 · Invoices combined and ordered

`report` · trigger `report:POS Register` · applies to POS Register report · confidence high

The report reads POS Invoices and then Sales Invoices, joins the two lists and sorts them by posting date and, within a date, by the grouping value read as text (by posting date again when not grouped). When grouped by payment method, the grand total is then kept once per invoice ([E-ACC-RPT-OTHER-203](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-203)).

**Edge cases**

- Rows equal on both keys keep the order in which they were read, POS Invoices first.

**Evidence** [pos_register.py L53–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L53-L61) `get_pos_entries`

**Tests cited** `TestPOSRegister.test_pos_invoices_are_listed_with_sales_invoices`

---

<a id="e-acc-rpt-other-201"></a>

### E-ACC-RPT-OTHER-201 · Which POS invoices are read

`permission` · trigger `report:POS Register` · applies to POS Register report · confidence high

Each of the two document types is skipped entirely when the user lacks select permission on it. Otherwise only submitted documents that the user's permissions let the user see are read. Sales Invoices must also be POS sales (`is_pos` equal to 1) and not consolidated (`is_consolidated` equal to 0), because consolidated invoices only merge POS Invoices that are listed already. The grand total shown is `base_grand_total`, in company currency, and the report filters of [E-ACC-RPT-OTHER-207](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-207) are applied.

**Evidence** [pos_register.py L64–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L64-L91) `get_invoice_entries`

**Tests cited** `TestPOSRegister.test_sales_invoices_made_at_the_pos_are_listed`, `TestPOSRegister.test_subtotals_include_only_permitted_invoices`

---

<a id="e-acc-rpt-other-202"></a>

### E-ACC-RPT-OTHER-202 · Paid amount of a POS invoice

`calculation` · trigger `report:POS Register` · applies to POS Register report · confidence high

When grouped by payment method, the report makes one row per payment line (`Sales Invoice Payment` with the invoice's type as parent type). The row's paid amount is the line `base_amount`, less the invoice's change (`base_change_amount`) when the line type is Cash, and rows that come to zero are dropped. In every other case there is one row per invoice whose paid amount is `base_paid_amount` less `base_change_amount`.

**Edge cases**

- An invoice without payment lines does not appear when grouped by payment method.
- An invoice with two Cash lines has the change deducted from each.

**Formula**

per payment line: paid = base amount - (change if Cash else 0); per invoice: paid = base paid amount - base change amount

**Evidence** [pos_register.py L93–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L93-L105) `get_invoice_entries`

**Tests cited** `TestPOSRegister.test_change_is_deducted_in_company_currency`

---

<a id="e-acc-rpt-other-203"></a>

### E-ACC-RPT-OTHER-203 · Grand total counted once per invoice

`calculation` · trigger `report:POS Register` · applies to POS Register report · confidence high

When grouped by payment method, an invoice has one row per payment. Going through the sorted rows, the first row of each invoice (identified by invoice type and name) keeps the grand total and every later row of that invoice gets 0, so group subtotals do not count it twice.

**Edge cases**

- The whole grand total of a split payment is therefore counted in the group of the method whose row sorts first.

**Evidence** [pos_register.py L108–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L108-L115) `show_grand_total_once`; [pos_register.py L59–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L59-L60) `get_pos_entries`

**Tests cited** `TestPOSRegister.test_payment_method_grouping_counts_each_grand_total_once`

---

<a id="e-acc-rpt-other-204"></a>

### E-ACC-RPT-OTHER-204 · POS subtotal rows

`calculation` · trigger `report:POS Register` · applies to POS Register report · confidence high

Each group is followed by a subtotal row that carries the grouping value, the sum of the group's grand totals and the sum of its paid amounts, marked bold, and then by an empty row. No rounding is applied to the sums.

**Evidence** [pos_register.py L125–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L125-L136) `add_subtotal_row`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-205"></a>

### E-ACC-RPT-OTHER-205 · POS Register required filters

`validation` · trigger `report:POS Register` · applies to POS Register report · confidence high

When filters are present, the POS Register requires a company, then both a From Date and a To Date, and refuses a From Date later than the To Date.

**Refused when**

- No company is selected.
- From Date or To Date is missing.
- The From Date is later than the To Date.

**Evidence** [pos_register.py L139–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L139-L148) `validate_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-acc-rpt-other-206"></a>

### E-ACC-RPT-OTHER-206 · POS Register filter and grouping conflicts

`validation` · trigger `report:POS Register` · applies to POS Register report · confidence high

The POS Register refuses to filter and group on the same field. The four cases are POS profile, customer, cashier (`owner`) and payment method.

**Refused when**

- A POS profile filter is combined with grouping by POS Profile.
- A customer filter is combined with grouping by Customer.
- A cashier filter is combined with grouping by Cashier.
- A payment method filter is combined with grouping by Payment Method.

**Edge cases**

- This check compares the group-by value with translated words, while the grouping itself ([E-ACC-RPT-OTHER-199](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-199)) compares with untranslated ones; in a translated session the refusal may not fire.

**Evidence** [pos_register.py L150–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L150-L160) `validate_filters`

---

<a id="e-acc-rpt-other-207"></a>

### E-ACC-RPT-OTHER-207 · POS Register conditions

`report` · trigger `report:POS Register` · applies to POS Register report · confidence high

Invoices are limited to the company and to posting dates from the From Date to the To Date inclusive. Optional filters restrict to a POS profile, a cashier (`owner`), a customer, to returns only (when `is_return` is ticked; unticked shows sales and returns alike) and to invoices that have at least one payment line with the chosen mode of payment.

**Edge cases**

- The payment method filter selects invoices, so the row still shows the invoice's whole paid amount and all its payment modes.

**Evidence** [pos_register.py L163–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L163-L192) `get_conditions`

---

<a id="e-acc-rpt-other-208"></a>

### E-ACC-RPT-OTHER-208 · Purchase Invoice Trends uses the trend engine

`report` · trigger `report:Purchase Invoice Trends` · applies to Purchase Invoice Trends report · confidence high

The Purchase Invoice Trends report builds its columns and then its rows with the shared trend engine for Purchase Invoice, treating missing filters as empty. The engine first fills an empty fiscal year with the one of today and an empty company with the user's default. It then requires Fiscal Year, Based On, Period and Company, an existing fiscal year, different Based On and Group By values, and a Period Based On that is empty, `bill_date` or `posting_date`. Choosing `bill_date` buckets an invoice by its bill date, falling back to the posting date. Only submitted invoices are read.

**Refused when**

- Fiscal Year, Based On, Period or Company is still empty after the defaults.
- The fiscal year does not exist.
- Based On and Group By are the same.
- Period Based On is something other than the posting date or the billing date.

**Evidence** [purchase_invoice_trends.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_invoice_trends/purchase_invoice_trends.py#L8-L15) `execute`; [trends.py L68–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L68-L87) `validate_filters`; [trends.py L99–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L99-L107) `get_trans_date`; [trends.py L106–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L106-L107) `get_conditions`

---

<a id="e-acc-rpt-other-209"></a>

### E-ACC-RPT-OTHER-209 · Ledger view needs a supplier

`validation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

The Purchase Register refuses a From Date later than the To Date (checked only when both are given), and refuses the ledger view (`include_payments`) without a supplier. It then reads the purchase invoices and, in the ledger view, appends the supplier's payment entries and journal entries.

**Refused when**

- The ledger view is requested without a supplier.
- The From Date is later than the To Date.

**Edge cases**

- The company filter is not mandatory in the server code; the ledger view still needs one to find the party accounts.

**Evidence** [purchase_register.py L28–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L28-L31) `execute`; [purchase_register.py L34–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L34-L47) `_execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-acc-rpt-other-210"></a>

### E-ACC-RPT-OTHER-210 · No records and related data

`report` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

When neither invoices nor payment rows are found, the user is told that no record was found and only the columns are returned, with no opening row even in the ledger view. Otherwise the report gathers the expense amounts, internal transfer amounts, tax amounts, orders, receipts and projects, and the supplier group and tax id from the Supplier records, and reads the company's default currency.

**Refused when**

- No invoices or payments match: a message says no record was found.

**Evidence** [purchase_register.py L49–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L49-L62) `_execute`

---

<a id="e-acc-rpt-other-211"></a>

### E-ACC-RPT-OTHER-211 · Ledger view opening and running balance

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

In the ledger view the first row is the supplier's opening balance before the From Date ([E-ACC-RPT-OTHER-237](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-237)), with its debit, credit and balance read as 0 when empty. The other rows are sorted by posting date, keeping their earlier order within a date. Starting from the opening balance, each following row adds its debit and subtracts its credit to give its running balance. Outside the ledger view there is no opening row or balance.

**Edge cases**

- An empty From Date is read as today by the date helper.

**Formula**

balance = previous + debit - credit

**Evidence** [purchase_register.py L64–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L64-L76) `_execute`; [purchase_register.py L163–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L163-L171) `_execute`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Tests cited** `TestPurchaseRegister.test_purchase_register_ledger_view`

---

<a id="e-acc-rpt-other-212"></a>

### E-ACC-RPT-OTHER-212 · Purchase register row identity fields

`report` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

Each row carries the voucher type and number, posting date, supplier and supplier name, any caller-supplied extra column values, supplier group and tax id (both taken from the Supplier record), payable account (`credit_to`), mode of payment, bill number and date, remarks, the distinct purchase orders and receipts joined by commas, and the company currency. The project is the distinct line projects joined by commas for a Purchase Invoice, and the voucher's own project for other rows.

**Edge cases**

- The joined lists are built from sets, so their order is not fixed.

**Evidence** [purchase_register.py L79–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L79-L103) `_execute`

---

<a id="e-acc-rpt-other-213"></a>

### E-ACC-RPT-OTHER-213 · Expense, unrealized and tax columns

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

For every expense account column the row takes the amount collected for the invoice and that account, forced to 0 when the invoice is an internal transfer. Net total is the sum of these, and when that sum is 0 (including every internal transfer) it is the voucher's `base_net_total`. Each unrealized profit and loss account column takes the internal amount for that invoice and account, or 0. Each tax account that is not an expense account takes its collected tax, and these are added into total tax. Grand total and rounded total are `base_grand_total` and `base_rounded_total`.

**Edge cases**

- An internal transfer therefore shows zero expense columns but its base net total as net total, and its tax columns are not zeroed.
- Tax on an account that is also an expense account counts in net total, not in total tax.

**Formula**

net total = sum(expense columns) or base net total; total tax = sum(tax columns not among expense accounts)

**Evidence** [purchase_register.py L106–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L106-L147) `_execute`

**Tests cited** `TestPurchaseRegister.test_internal_transfer_invoice_columns`, `TestPurchaseRegister.test_purchase_register_ignores_tax_rows_from_other_doctype`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-214"></a>

### E-ACC-RPT-OTHER-214 · Debit, credit and outstanding of a purchase row

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

For a Purchase Invoice row, debit is what the invoice settles itself ([E-ACC-RPT-OTHER-218](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-218)), credit is the payable it creates ([E-ACC-RPT-OTHER-216](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-216)), and outstanding is converted to company currency ([E-ACC-RPT-OTHER-215](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-215)) and rounded to the precision of the Purchase Invoice field `outstanding_amount` for the company currency, or 2 when none is found. Payment entry and journal entry rows carry their own debit and credit and have no outstanding figure.

**Evidence** [purchase_register.py L134–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L134-L161) `_execute`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-215"></a>

### E-ACC-RPT-OTHER-215 · Outstanding in company currency

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

The outstanding amount of an invoice is held in the party account currency. When that currency (`party_account_currency`) equals the company currency it is used as it is; otherwise it is multiplied by the invoice conversion rate, or by 1 when the rate is empty. A missing outstanding amount reads as 0.

**Open questions**

- Without a company filter the company currency lookup may return nothing, so every outstanding would be multiplied by the conversion rate; the lookup behaviour was not checked.

**Formula**

outstanding = outstanding amount * conversion rate

**Evidence** [purchase_register.py L174–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L174-L179) `get_outstanding_in_company_currency`

**Tests cited** `TestPurchaseRegister.test_purchase_currency_conversion`

---

<a id="e-acc-rpt-other-216"></a>

### E-ACC-RPT-OTHER-216 · Payable credit of an invoice

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

The credit shown for a purchase invoice is 0 for an internal transfer. Otherwise it is `base_rounded_total` when both `base_rounding_adjustment` and `base_rounded_total` are non-zero, and `base_grand_total` in all other cases.

**Evidence** [purchase_register.py L182–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L182-L190) `get_payable_credit`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-217"></a>

### E-ACC-RPT-OTHER-217 · Internal transfer test

`data-model` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

An invoice is an internal transfer when the supplier is internal and the company it represents is the invoicing company.

**Evidence** [purchase_register.py L193–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L193-L195) `is_internal_transfer`

**Tests cited** `TestPurchaseRegister.test_ledger_view_shows_nothing_payable_for_internal_transfer_invoices`

---

<a id="e-acc-rpt-other-218"></a>

### E-ACC-RPT-OTHER-218 · Payable debit settled by the invoice itself

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

The debit shown for a purchase invoice is its write-off amount in company currency (`base_write_off_amount`, 0 when empty), plus `base_paid_amount` when the invoice is marked paid (`is_paid`). Internal transfers are not treated differently here.

**Formula**

debit = write-off amount + paid amount

**Evidence** [purchase_register.py L198–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L198-L204) `get_in_invoice_payable_debit`

**Tests cited** `TestPurchaseRegister.test_write_off_settles_the_payable_of_paid_and_unpaid_invoices`, `TestPurchaseRegister.test_paid_rounded_invoice_leaves_nothing_owed`

---

<a id="e-acc-rpt-other-219"></a>

### E-ACC-RPT-OTHER-219 · Columns of the purchase register

`report` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

Every layout starts with voucher type, voucher, posting date, supplier and supplier name, then expense account columns, unrealized account columns, Net Total, tax account columns and Total Tax, and ends with remarks. Outside the ledger view (`include_payments` not set) it also shows caller-supplied extra columns, supplier group, tax id, payable account, payment mode, project, bill number and date, purchase order, receipt, currency, grand total, rounded total and outstanding. The ledger view shows payable account, debit, credit and balance instead.

**Edge cases**

- The column list is built even when no record is found, without account columns.

**Evidence** [purchase_register.py L207–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L207-L352) `get_columns`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-220"></a>

### E-ACC-RPT-OTHER-220 · Account columns of the purchase register

`report` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

Account columns exist only for accounts used by the listed records, and none are built when there are no records. Expense accounts are the distinct non-empty accounts on submitted purchase invoice lines, ordered by name. Tax accounts are the distinct accounts on submitted purchase tax rows of category Total or Valuation and Total. Unrealized profit and loss accounts are those set on the listed submitted invoices of internal suppliers. In the ledger view the accounts of advance tax rows of Payment Entries with charge type On Paid Amount or Actual are added. A tax account that is also an expense account gets no separate tax column.

**Edge cases**

- In the ledger view the tax accounts are merged as a set, so their column order is not fixed.
- The column for an unrealized account can hold only zeros, because the amounts also require the company to equal the represented company.

**Evidence** [purchase_register.py L355–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L355-L431) `get_account_columns`; [utils.py L266–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L266-L286) `get_taxes_query`

---

<a id="e-acc-rpt-other-221"></a>

### E-ACC-RPT-OTHER-221 · Purchase invoices listed

`report` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

The invoice rows are submitted Purchase Invoices, limited by supplier and mode of payment when given and by the common register filters ([E-ACC-RPT-OTHER-222](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-222)). The `supplier_group` filter takes the group and all groups under it and matches the group on the Supplier record. The user's permission conditions on Purchase Invoice are applied, and rows are read newest first by posting date and then name. In the ledger view only invoices whose payable account (`credit_to`) is one of the supplier's party accounts, including the advance account, are kept.

**Evidence** [purchase_register.py L434–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L434-L508) `get_invoices`; [purchase_register.py L511–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L511-L517) `get_conditions`

**Tests cited** `TestPurchaseRegister.test_group_filters_include_children`, `TestPurchaseRegister.test_supplier_group_filter_uses_supplier_master`, `TestPurchaseRegister.test_group_filters_need_no_access_to_the_tree`

---

<a id="e-acc-rpt-other-222"></a>

### E-ACC-RPT-OTHER-222 · Common register filters

`report` · trigger `report:Sales and Purchase Register` · applies to Sales Register report, Purchase Register report · confidence high

Company and the inclusive From Date and To Date filter the voucher header, each only when given. For invoices, cost center, warehouse and item group (each with the nodes under it) and `brand` are matched on the lines; using any of them joins the lines and returns each voucher once. For payment and journal rows only the cost center is applied, on the journal account row for journals and on the header for payments. Accounting dimension filters are applied to every voucher table except Journal Entry, with tree dimensions expanded to include their children.

**Edge cases**

- Line-level item filters and dimension filters on journals do not narrow those ledger-view rows.

**Evidence** [utils.py L402–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L402-L455) `apply_common_conditions`; [utils.py L458–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L458-L460) `get_with_descendants`; [utils.py L485–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L485-L496) `filter_invoices_based_on_dimensions`; [purchase_register.py L488–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L488-L492) `get_invoices`

**Tests cited** `TestItemWiseSalesRegister.test_journal_with_cost_center_filter`

---

<a id="e-acc-rpt-other-223"></a>

### E-ACC-RPT-OTHER-223 · Payment and journal rows of the ledger view

`report` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

In the ledger view the Purchase Register adds the supplier's payment entries and journal entries against any of the supplier's party accounts, the advance account included. These rows follow the common register filters only: the supplier group and mode of payment filters and the invoice permission conditions of the invoice query are not passed to them.

**Evidence** [purchase_register.py L520–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L520-L529) `get_payments`; [purchase_register.py L41–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L41-L43) `_execute`

---

<a id="e-acc-rpt-other-224"></a>

### E-ACC-RPT-OTHER-224 · Payment entry rows in a register

`calculation` · trigger `report:Sales and Purchase Register` · applies to Sales Register report, Purchase Register report · confidence high

Submitted payment entries of the party whose paid-from or paid-to account is one of the party accounts are listed; the row's party account is `paid_from` if that is a party account, else `paid_to`. The net total is `paid_amount`. The grand total is `paid_amount_after_tax` plus the entry's deductions that are not exchange gain or loss, divided by the exchange rate: the source rate for a Receive entry and otherwise the target rate, 1 when empty. Debit and credit are the sums of the debit and credit of the entry's uncancelled general ledger rows for that party on the party accounts, 0 when there are none.

**Edge cases**

- The division applies to the deductions only.

**Formula**

grand total = paid amount after tax + (deductions / exchange rate)

**Evidence** [utils.py L328–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L328-L377) `get_payment_entries`; [utils.py L380–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L380-L399) `set_party_ledger_amounts`; [purchase_register.py L520–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L520-L529) `get_payments`

**Tests cited** `TestItemWiseSalesRegister.test_ledger_view_matches_party_gl`

---

<a id="e-acc-rpt-other-225"></a>

### E-ACC-RPT-OTHER-225 · Journal entry rows in a register

`report` · trigger `report:Sales and Purchase Register` · applies to Sales Register report, Purchase Register report · confidence high

Each account row of a submitted journal entry whose party is the chosen party and whose account is one of the party accounts becomes a register row with that row's debit, credit and project. Both the net total and the grand total show the journal's `total_amount`. The party name column repeats the party identifier, and the common register filters apply.

**Evidence** [utils.py L289–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L289-L325) `get_journal_entries`; [purchase_register.py L520–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L520-L529) `get_payments`

**Tests cited** `TestPurchaseRegister.test_ledger_view_shows_journal_credit_to_the_supplier_as_credit`

---

<a id="e-acc-rpt-other-226"></a>

### E-ACC-RPT-OTHER-226 · Expense amounts per invoice and account

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

For the listed invoices, the line amounts in company currency (`base_net_amount`) are summed for each invoice and each `expense_account`, and an empty sum reads as 0. A row column takes the sum for its account.

**Evidence** [purchase_register.py L532–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L532-L550) `get_invoice_expense_map`

---

<a id="e-acc-rpt-other-227"></a>

### E-ACC-RPT-OTHER-227 · Unrealized amount of internal purchase invoices

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

For the listed invoices of an internal supplier (`is_internal_supplier`) whose company equals the represented company (`represents_company`), the invoice's `base_net_total` is recorded against its unrealized profit and loss account. Invoices with no such account are skipped.

**Evidence** [purchase_register.py L553–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L553-L568) `get_internal_invoice_map`

---

<a id="e-acc-rpt-other-228"></a>

### E-ACC-RPT-OTHER-228 · Purchase tax amounts per account

`calculation` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence medium

Purchase tax rows of the listed invoices with category Total or Valuation and Total and a non-zero tax amount after discount in company currency are summed per invoice, account and add-or-deduct flag, and deductions are negated. In the ledger view the advance taxes of payment entries ([E-ACC-RPT-OTHER-229](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-229)) are added to the list. An amount on an account that is one of the expense accounts is added into the invoice's figure for that expense account, netting with what is there; any other amount becomes the invoice's tax column value for the account.

**Edge cases**

- When one tax account that is not an expense account has both added and deducted rows on an invoice, the group processed later replaces the earlier one instead of netting.
- A payment entry has no expense figures, so an advance tax on an account that is also an expense account would make the lookup by voucher name fail and stop the report.

**Porting notes**

- Re-implementations should net both signs.

**Evidence** [purchase_register.py L571–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L571-L600) `get_invoice_tax_map`

---

<a id="e-acc-rpt-other-229"></a>

### E-ACC-RPT-OTHER-229 · Advance taxes on payment entries

`calculation` · trigger `report:Sales and Purchase Register` · applies to Sales Register report, Purchase Register report · confidence high

Advance tax rows belonging to the listed records, with charge type On Paid Amount or Actual and a non-zero `base_tax_amount`, are summed per voucher, account and add-or-deduct flag. The sum is kept positive for Add and negated otherwise.

**Evidence** [utils.py L463–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L463-L482) `get_advance_taxes_and_charges`; [purchase_register.py L586–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L586-L587) `get_invoice_tax_map`

---

<a id="e-acc-rpt-other-230"></a>

### E-ACC-RPT-OTHER-230 · Orders, receipts and projects of a purchase row

`report` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

For each listed invoice the report collects the purchase orders and the projects named on its lines. A line's receipt is the one named on the line; when the line has none but has a purchase order line (`po_detail`), it is every submitted Purchase Receipt that has a line for that order line. Only the first non-empty receipt list found for an invoice is kept.

**Edge cases**

- Only the receipt list of the first line that has one is kept for an invoice; receipts of later lines are not added.

**Porting notes**

- The receipt lookup runs one query per invoice line without a receipt.

**Evidence** [purchase_register.py L603–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L603-L638) `get_invoice_po_pr_map`

**Tests cited** `TestPurchaseRegister.test_purchase_register`

---

<a id="e-acc-rpt-other-231"></a>

### E-ACC-RPT-OTHER-231 · Parent account lookup helper

`data-model` · trigger `report:Purchase Register` · applies to Purchase Register report · confidence high

A helper maps each payable account (`credit_to`) of the given invoices to its parent account. A search of the application found no caller for it in the Purchase Register.

**Evidence** [purchase_register.py L641–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L641-L653) `get_account_details`

---

<a id="e-acc-rpt-other-232"></a>

### E-ACC-RPT-OTHER-232 · Received Items To Be Billed report

`report` · trigger `report:Received Items To Be Billed` · applies to Received Items To Be Billed report · confidence high

The report runs the shared unbilled-items computation for Purchase Receipt with supplier as party, posting date as date field, ordering by name descending and `purchase_receipt` as the reference filter.

**Edge cases**

- The report screen requires a company and an as-on date, the latter preset to today.

**Evidence** [received_items_to_be_billed.py L11–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/received_items_to_be_billed/received_items_to_be_billed.py#L11-L15) `execute`; [received_items_to_be_billed.py L83–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/received_items_to_be_billed/received_items_to_be_billed.py#L83-L91) `get_args`; [received_items_to_be_billed.js L6–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/received_items_to_be_billed/received_items_to_be_billed.js#L6-L27) `<module>`

**Tests cited** `TestReceivedItemsToBeBilled.test_unbilled_receipt_appears_with_pending_amount`, `TestReceivedItemsToBeBilled.test_billed_receipt_drops_out_of_report`, `TestReceivedItemsToBeBilled.test_reference_field_filter_limits_to_single_receipt`, `TestReceivedItemsToBeBilled.test_posting_date_cutoff_excludes_later_receipts`

---

<a id="e-acc-rpt-other-233"></a>

### E-ACC-RPT-OTHER-233 · Billing made straight against order lines

`calculation` · trigger `report:Delivered and Received Items To Be Billed` · applies to Delivered and Received Items To Be Billed report · confidence high

For each examined order line the report totals the invoice lines that were billed against the order line itself. A line counts when its invoice does not update stock (`update_stock` is 0) and the line has no link to a delivery or receipt line. Besides the amounts, it sums the quantity over all invoices (`qty`) and over invoices posted on or before the as-on date (`qty_then`). Submission and return conditions are those of the shared billing query.

**Conditions**

- The invoice is submitted.
- A return counts only when its `billing_flag` field equals 1.

**Edge cases**

- An order line with no such billing has no entry, and the pool built for it starts at zero.

**Formula**

qty = sum(line qty); qty_then = sum(line qty where posting date &lt;= as-on date)

**Evidence** [order_billing_as_on.py L113–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L113-L123) `OrderBillingAsOn.get_billed_against_order_lines`; [order_billing_as_on.py L132–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L132-L147) `OrderBillingAsOn.get_billed_query`; [order_billing_as_on.py L149–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L149-L150) `OrderBillingAsOn.sum_till_date`; [order_billing_as_on.py L191–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/order_billing_as_on.py#L191-L193) `OrderBillingPool.__init__`

---

<a id="e-acc-rpt-other-237"></a>

### E-ACC-RPT-OTHER-237 · Ledger view opening balance

`calculation` · trigger `report:Sales and Purchase Register` · applies to Sales Register report, Purchase Register report · confidence high

The opening row of a register's ledger view first checks that the user may read the selected party. It then sums debit, credit and debit less credit over general ledger entries of that party on its party accounts (the advance account included) that are posted strictly before the From Date and not cancelled. The row is labelled Opening in place of an account. The other report filters, such as cost center or mode of payment, do not narrow it.

**Refused when**

- The user may not read the selected customer or supplier.

**Edge cases**

- With no matching entries the sums are empty and the caller shows 0.
- The caller passes the From Date through `getdate`, which gives today for an empty date.

**Formula**

balance = sum(debit) - sum(credit)

**Evidence** [utils.py L499–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L499-L517) `get_opening_row`; [sales_register.py L66–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L66-L78) `_execute`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Tests cited** `TestPurchaseRegister.test_ledger_view_needs_access_to_the_supplier`

---

<a id="e-acc-rpt-other-238"></a>

### E-ACC-RPT-OTHER-238 · Columns of Received Items To Be Billed

`report` · trigger `report:Received Items To Be Billed` · applies to Received Items To Be Billed report · confidence high

Columns are receipt, date, supplier and name, item code, then amount, billed, returned and pending amounts in the company default currency, then item name, description and project.

**Evidence** [received_items_to_be_billed.py L18–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/received_items_to_be_billed/received_items_to_be_billed.py#L18-L80) `get_column`

---

<a id="e-acc-rpt-other-239"></a>

### E-ACC-RPT-OTHER-239 · Sales Invoice Trends uses the trend engine

`report` · trigger `report:Sales Invoice Trends` · applies to Sales Invoice Trends report · confidence high

The Sales Invoice Trends report builds its columns and then its rows with the shared trend engine for Sales Invoice, treating missing filters as empty. The engine first fills an empty fiscal year with the one of today and an empty company with the user's default. It then requires Fiscal Year, Based On, Period and Company, an existing fiscal year, different Based On and Group By values, and a Period Based On that is empty, `bill_date` or `posting_date`. Only submitted invoices are read.

**Refused when**

- Fiscal Year, Based On, Period or Company is still empty after the defaults.
- The fiscal year does not exist.
- Based On and Group By are the same.
- Period Based On is something other than the posting date or the billing date.

**Evidence** [sales_invoice_trends.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_invoice_trends/sales_invoice_trends.py#L8-L15) `execute`; [trends.py L68–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L68-L87) `validate_filters`; [trends.py L106–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L106-L107) `get_conditions`

**Tests cited** `TestSalesInvoiceTrends.test_yearly_item_amount_and_total`, `TestSalesInvoiceTrends.test_restricted_user_sees_only_permitted_sales`

---

<a id="e-acc-rpt-other-240"></a>

### E-ACC-RPT-OTHER-240 · Commission totals per sales partner

`calculation` · trigger `report:Sales Partners Commission` · applies to Sales Partners Commission report · confidence high

The Sales Partners Commission report refuses a From Date later than the To Date. For Sales Invoice and then POS Invoice, skipping a type the user may not read, it sums per `sales_partner` over the invoices the user can see the base net total (as invoiced amount), the amount eligible for commission and the total commission. The two types' figures for a partner are added, empty values counting as 0, and each row carries the company's default currency. Which invoices are counted, by status, company, commission amount and date, is stated in [E-ACC-RPT-OTHER-241](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-241).

**Refused when**

- The From Date is later than the To Date.

**Edge cases**

- Partners appear in Sales Invoice order by name first, then partners found only on POS Invoices.
- Credit notes carry negative amounts and reduce the totals.
- The screen requires a company, preset to the user's default; neither date is preset or required.

**Evidence** [sales_partners_commission.py L13–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_partners_commission/sales_partners_commission.py#L13-L17) `execute`; [sales_partners_commission.py L20–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_partners_commission/sales_partners_commission.py#L20-L32) `get_data`; [sales_partners_commission.py L35–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_partners_commission/sales_partners_commission.py#L35-L48) `get_partner_totals`; [sales_partners_commission.js L6–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_partners_commission/sales_partners_commission.js#L6-L26) `<module>`; [sales_partners_commission.js L4–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_partners_commission/sales_partners_commission.js#L4-L25) `<module>`

**Tests cited** `TestSalesPartnersCommission.test_credit_note_reverses_commission`, `TestSalesPartnersCommission.test_user_sees_commission_on_permitted_customers_only`

---

<a id="e-acc-rpt-other-241"></a>

### E-ACC-RPT-OTHER-241 · Invoices counted for commission

`report` · trigger `report:Sales Partners Commission` · applies to Sales Partners Commission report · confidence high

Only submitted invoices of the chosen company whose total commission is not 0 are counted. With both dates the posting date must lie between them; with only one date it is an inclusive lower or upper limit; with neither there is no date limit. Sales Invoices made by consolidating POS Invoices are not counted twice, because consolidation clears their sales partner and sets their total commission to 0.

**Evidence** [sales_partners_commission.py L51–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_partners_commission/sales_partners_commission.py#L51-L59) `get_invoice_filters`; [pos_invoice_merge_log.py L395–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L395-L398) `POSInvoiceMergeLog.merge_pos_invoice_into`

**Tests cited** `TestSalesPartnersCommission.test_company_and_date_filters`

---

<a id="e-acc-rpt-other-242"></a>

### E-ACC-RPT-OTHER-242 · Average commission rate

`calculation` · trigger `report:Sales Partners Commission` · applies to Sales Partners Commission report · confidence high

The average rate is total commission as a percentage of the eligible amount, left empty when the eligible amount is zero.

**Formula**

average rate = total commission * 100 / eligible amount

**Evidence** [sales_partners_commission.py L62–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_partners_commission/sales_partners_commission.py#L62-L70) `get_row`

---

<a id="e-acc-rpt-other-243"></a>

### E-ACC-RPT-OTHER-243 · Columns of the commission report

`report` · trigger `report:Sales Partners Commission` · applies to Sales Partners Commission report · confidence high

Columns are sales partner, invoiced amount excluding tax, amount eligible for commission, total commission and average commission rate.

**Evidence** [sales_partners_commission.py L73–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_partners_commission/sales_partners_commission.py#L73-L109) `get_columns`

---

<a id="e-acc-rpt-other-244"></a>

### E-ACC-RPT-OTHER-244 · Two views of the sales payment summary

`report` · trigger `report:Sales Payment Summary` · applies to Sales Payment Summary report · confidence high

The Sales Payment Summary refuses a From Date later than the To Date. When `is_pos` is ticked it returns the POS view, with date, owner, payment mode, sales and returns, taxes, payments, warehouse and cost center, built by [E-ACC-RPT-OTHER-245](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-245). Otherwise it returns the first six of those columns and builds the rows by owner and date ([E-ACC-RPT-OTHER-246](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-246)).

**Refused when**

- The From Date is later than the To Date.

**Evidence** [sales_payment_summary.py L12–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L12-L22) `execute`; [sales_payment_summary.py L38–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L38-L49) `get_columns`; [sales_payment_summary.py L25–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L25-L35) `get_pos_columns`

---
