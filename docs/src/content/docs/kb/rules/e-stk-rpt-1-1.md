---
title: "E-STK-RPT-1: rules 001 to 121"
description: "Rule catalogue for Stock reports (part 1), part 1 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 3 for [Stock reports (part 1)](/kb/inventory/e-stk-rpt-1/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rpt-1-001"></a>

### E-STK-RPT-1-001 · Available Batch Report filters and pickers

`report` · trigger `client` · applies to Available Batch Report · confidence high

The Available Batch Report filter form offers Company (`company`, defaulting to the system default company, optional), On This Date (`to_date`, mandatory, default today), Item (`item_code`), Warehouse (`warehouse`), Warehouse Type (`warehouse_type`), Batch No (`batch_no`) and two checkboxes, Include Expired Batches (`include_expired_batches`) and Show Item Name (`show_item_name`), both unticked by default. The Item picker lists only items with `has_batch_no` set to 1 and `disabled` set to 0. The Warehouse picker is narrowed to the chosen warehouse type and company, each only when it has a value. The Batch picker is narrowed to the chosen item when one is selected.

**Porting notes**

- These constraints are applied by the browser filter form only; the server report must be reviewed separately for what it enforces.

**Evidence** [available_batch_report.js L5–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_batch_report/available_batch_report.js#L5-L90) `<module>`

---

<a id="e-stk-rpt-1-002"></a>

### E-STK-RPT-1-002 · Available Serial No filters and pickers

`report` · trigger `client` · applies to Available Serial No · confidence high

The Available Serial No filter form requires Company (`company`, default the user's default company), From Date (`from_date`, default one month before today) and To Date (`to_date`, default today). It also offers Warehouse (`warehouse`), limited to warehouses of the selected company; Item (`item_code`), whose picker uses the standard item search restricted to items with `has_serial_no` set to 1; free-text Voucher number (`voucher_no`); and Valuation Field Type (`valuation_field_type`), a choice of Currency or Float that defaults to Currency. The standard item search returns only items that are not disabled, are not templates (`has_variants` 0) and have no end of life date (`end_of_life`) or one later than today; it matches the typed text against the item search fields and barcodes, and also against the description when the estimated number of items is below 50000.

**Porting notes**

- These constraints are applied by the browser filter form only; the server report must be reviewed separately for what it enforces.

**Evidence** [available_serial_no.js L5–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.js#L5-L67) `<module>`; [queries.py L241–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L241-L358) `item_query`

---

<a id="e-stk-rpt-1-003"></a>

### E-STK-RPT-1-003 · Available Serial No quantity highlighting

`report` · trigger `client` · applies to Available Serial No · confidence high

On screen, the Available Serial No report colours the outgoing quantity (`out_qty`) red when the row's value is below zero, and colours the incoming quantity (`in_qty`) green when it is above zero. All other cells, including zero values, keep the standard formatting.

**Evidence** [available_serial_no.js L68–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.js#L68-L77) `<module>`

---

<a id="e-stk-rpt-1-004"></a>

### E-STK-RPT-1-004 · Available Serial No adds inventory dimension filters

`report` · trigger `client` · applies to Available Serial No, Inventory Dimension · confidence high

When the Available Serial No script loads, it asks the server for all configured inventory dimensions and adds one multi-select filter per dimension at list index 10 of the report filters, labelled with and searching the records of that dimension's reference document type. If a filter with the same field name already exists, no new filter is added; the existing one is turned into such a multi-select instead. Nothing changes when no dimension exists. The server returns the dimensions in creation order, with the target field name as the filter's field name.

**Edge cases**

- The request is asynchronous, so the extra filters appear only after the server answers.

**Evidence** [available_serial_no.js L80–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.js#L80-L80) `<module>`; [utils.js L358–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L358-L394) `<module>`; [inventory_dimension.py L482–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L482-L496) `get_inventory_dimensions`

---

<a id="e-stk-rpt-1-005"></a>

### E-STK-RPT-1-005 · Multi-select filter search result limit

`defaulting` · trigger `client` · applies to Available Serial No, Item Shortage Report, Item Variant Details, Serial and Batch Summary, Serial No and Batch Traceability · confidence high

Multi-select filters that use the shared link search helper `get_link_options` ask for at most the number of results set in the system default `link_field_results_limit`. The value is converted to an integer, and when the default is missing or converts to zero the limit is 10.

**Settings**

- System default `link_field_results_limit` sets the maximum number of suggestions; the fallback is 10.

**Evidence** [utils.js L541–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L541-L544) `<module>`; [item_shortage_report.js L15–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_shortage_report/item_shortage_report.js#L15-L24) `<module>`

---

<a id="e-stk-rpt-1-006"></a>

### E-STK-RPT-1-006 · Current fiscal year used as a filter default

`defaulting` · trigger `client` · applies to Batch Item Expiry Status, Batch-Wise Balance History, Incorrect Serial No Valuation, Itemwise Recommended Reorder Level, Delivery Note Trends, Purchase Receipt Trends · confidence high

Report filters that default to a fiscal year call the shared helper `get_fiscal_year` with today's date. The helper returns nothing while site setup is incomplete. When today falls within the fiscal year cached at login (`current_fiscal_year`, inclusive of both ends) it returns that year's name, or, when dates are requested, the cached list whose second element is the start date and third the end date. Because the date passed is today, no server lookup is made when the cached year does not cover it, and the default is left empty.

**Edge cases**

- If no cached fiscal year covers today, a mandatory date filter that relies on this default starts blank and the user must fill it.
- While site setup is incomplete the helper returns no value at all, so a filter definition that reads an element of the result has nothing to read it from.

**Evidence** [utils.js L546–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L546-L586) `<module>`; [batch_item_expiry_status.js L7–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_item_expiry_status/batch_item_expiry_status.js#L7-L13) `<module>`

---

<a id="e-stk-rpt-1-007"></a>

### E-STK-RPT-1-007 · Batch Item Expiry Status filters

`report` · trigger `client` · applies to Batch Item Expiry Status · confidence high

The Batch Item Expiry Status filter form requires From Date (`from_date`, default the start date of the current fiscal year) and To Date (`to_date`, default 30 days after today). The optional Item filter (`item`) lists only items with `has_batch_no` set to 1.

**Porting notes**

- These constraints are applied by the browser filter form only; the server report must be reviewed separately for what it enforces.

**Evidence** [batch_item_expiry_status.js L5–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_item_expiry_status/batch_item_expiry_status.js#L5-L34) `<module>`

---

<a id="e-stk-rpt-1-008"></a>

### E-STK-RPT-1-008 · Batch-Wise Balance History filters

`report` · trigger `client` · applies to Batch-Wise Balance History · confidence high

The Batch-Wise Balance History filter form requires Company (`company`, user's default company), From Date (`from_date`, start of the current fiscal year) and To Date (`to_date`, today). The optional Item Code filter (`item_code`) lists only items with `has_batch_no` set to 1. The Warehouse picker is narrowed by the chosen Warehouse Type (`warehouse_type`) and company when they have values. The Batch picker (`batch_no`) always filters batches on the chosen item code.

**Edge cases**

- With no item selected the batch picker still sends the item condition with an empty value; its effect depends on the framework.

**Porting notes**

- These constraints are applied by the browser filter form only; the server report must be reviewed separately for what it enforces.

**Open questions**

- What the framework's batch search returns when the item condition has no value.

**Evidence** [batch_wise_balance_history.js L5–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.js#L5-L80) `<module>`

---

<a id="e-stk-rpt-1-009"></a>

### E-STK-RPT-1-009 · Batch cell drills down to Stock Ledger

`report` · trigger `client` · applies to Batch-Wise Balance History · confidence high

In the Batch-Wise Balance History report, a non-empty Batch cell is shown as the batch identifier and is made clickable. Clicking it opens the Stock Ledger report with only the `batch_no` filter passed along, set to that batch.

**Evidence** [batch_wise_balance_history.js L81–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.js#L81-L99) `<module>`

---

<a id="e-stk-rpt-1-010"></a>

### E-STK-RPT-1-010 · BOM Search filters

`report` · trigger `client` · applies to BOM Search · confidence high

The BOM Search filter form offers five optional Item filters (`item1` to `item5`), each a link to any Item, and a checkbox to also search sub-assemblies (`search_sub_assemblies`), unticked by default.

**Evidence** [bom_search.js L5–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/bom_search/bom_search.js#L5-L41) `<module>`

---

<a id="e-stk-rpt-1-011"></a>

### E-STK-RPT-1-011 · COGS By Item Group filters

`report` · trigger `client` · applies to COGS By Item Group · confidence medium

The COGS By Item Group filter form has Company (`company`, user's default company), From Date (`from_date`, first day of the current year as given by `year_start`) and To Date (`to_date`, today). All three are flagged with the `mandatory` property, not the `reqd` property that other report filters use.

**Open questions**

- Whether the framework enforces the `mandatory` property in the filter form; the other reports of this package use a different property.

**Evidence** [cogs_by_item_group.js L5–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.js#L5-L28) `<module>`

---

<a id="e-stk-rpt-1-012"></a>

### E-STK-RPT-1-012 · Delayed Item and Delayed Order report filters

`report` · trigger `client` · applies to Delayed Item Report, Delayed Order Report · confidence high

The Delayed Item Report and the Delayed Order Report have the same filter form. Company (`company`, system default company), From Date (`from_date`, first day of the current month), To Date (`to_date`, today) and Based On (`based_on`) are mandatory. Based On is either Delivery Note or Sales Invoice and defaults to Sales Invoice. Sales Order, Customer, Customer Group and Item Group are optional link filters.

**Porting notes**

- These constraints are applied by the browser filter form only; the server report must be reviewed separately for what it enforces.

**Evidence** [delayed_item_report.js L5–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_item_report/delayed_item_report.js#L5-L60) `<module>`; [delayed_order_report.js L5–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_order_report/delayed_order_report.js#L5-L60) `<module>`

---

<a id="e-stk-rpt-1-013"></a>

### E-STK-RPT-1-013 · Delivery Note Trends filters

`report` · trigger `client` · applies to Delivery Note Trends · confidence high

The Delivery Note Trends report reuses the shared sales trend filters. Company (`company`) defaults to the user's default company and is not flagged mandatory. Period (`period`) is Monthly, Quarterly, Half-Yearly or Yearly, default Monthly. Based On (`based_on`) is Item, Item Group, Customer, Customer Group, Territory or Project, default Item. Group By (`group_by`) is blank, Item or Customer, default blank. Fiscal Year (`fiscal_year`) defaults to the fiscal year containing today, and Item (`item_code`) is a multi-select.

**Edge cases**

- On a dashboard, the Based On choice is read-only (`dashboard_config`).

**Evidence** [delivery_note_trends.js L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delivery_note_trends/delivery_note_trends.js#L4-L4) `<module>`; [sales_trends_filters.js L4–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_trends_filters.js#L4-L66) `<module>`

---

<a id="e-stk-rpt-1-014"></a>

### E-STK-RPT-1-014 · Purchase Receipt Trends filters

`report` · trigger `client` · applies to Purchase Receipt Trends · confidence high

The Purchase Receipt Trends report reuses the shared purchase trend filters. Company (`company`, user's default company) is mandatory. Period (`period`) is Monthly, Quarterly, Half-Yearly or Yearly, default Monthly. Fiscal Year (`fiscal_year`) defaults to the fiscal year containing today. Based On (`based_on`) is Item, Item Group, Supplier, Supplier Group or Project, default Item. Group By (`group_by`) is blank, Item or Supplier, default blank, and Item (`item_code`) is a multi-select. The Top Suppliers dashboard chart runs this report Monthly, Based On Supplier, by posting date, for the user's default company.

**Edge cases**

- On a dashboard, the Based On choice is read-only (`dashboard_config`).

**Evidence** [purchase_receipt_trends.js L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/purchase_receipt_trends/purchase_receipt_trends.js#L4-L4) `<module>`; [purchase_trends_filters.js L4–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/purchase_trends_filters.js#L4-L66) `<module>`; [purchase_trends_filters.js L4–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/purchase_trends_filters.js#L4-L66) `<module>`; [top_suppliers.json L1–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/dashboard_chart/top_suppliers/top_suppliers.json#L1-L25) `<module>`; [purchase_receipt_trends.py L10–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/purchase_receipt_trends/purchase_receipt_trends.py#L10-L19) `execute`

---

<a id="e-stk-rpt-1-015"></a>

### E-STK-RPT-1-015 · FIFO Queue vs Qty After Transaction filters

`report` · trigger `client` · applies to FIFO Queue vs Qty After Transaction Comparison · confidence high

The FIFO Queue vs Qty After Transaction Comparison form offers Item (`item_code`), Item Group (`item_group`), Warehouse (`warehouse`), From Posting Date (`from_date`) and To Posting Date (`to_date`), none of them mandatory or defaulted. The Item picker lists only stock items without serial numbers (`is_stock_item` is 1 and `has_serial_no` is 0).

**Porting notes**

- These constraints are applied by the browser filter form only; the server report must be reviewed separately for what it enforces.

**Evidence** [fifo_queue_vs_qty_after_transaction_comparison.js L7–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/fifo_queue_vs_qty_after_transaction_comparison/fifo_queue_vs_qty_after_transaction_comparison.js#L7-L41) `<module>`

---

<a id="e-stk-rpt-1-016"></a>

### E-STK-RPT-1-016 · FIFO comparison difference highlighting tolerance

`report` · trigger `client` · applies to FIFO Queue vs Qty After Transaction Comparison · confidence high

On screen, the columns `fifo_qty_diff` and `fifo_value_diff` are shown in red when the absolute value of the difference is strictly greater than 0.001. Differences of 0.001 or less keep the standard formatting.

**Evidence** [fifo_queue_vs_qty_after_transaction_comparison.js L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/fifo_queue_vs_qty_after_transaction_comparison/fifo_queue_vs_qty_after_transaction_comparison.js#L4-L4) `<module>`; [fifo_queue_vs_qty_after_transaction_comparison.js L42–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/fifo_queue_vs_qty_after_transaction_comparison/fifo_queue_vs_qty_after_transaction_comparison.js#L42-L48) `<module>`

---

<a id="e-stk-rpt-1-017"></a>

### E-STK-RPT-1-017 · Incorrect Balance Qty After Transaction filters

`report` · trigger `client` · applies to Incorrect Balance Qty After Transaction · confidence high

The Incorrect Balance Qty After Transaction form requires Company (`company`, user's default company). Item Code (`item_code`) and Warehouse (`warehouse`) are optional, and the Warehouse picker lists only warehouses of the selected company.

**Porting notes**

- These constraints are applied by the browser filter form only; the server report must be reviewed separately for what it enforces.

**Evidence** [incorrect_balance_qty_after_transaction.js L5–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_balance_qty_after_transaction/incorrect_balance_qty_after_transaction.js#L5-L31) `<module>`

---

<a id="e-stk-rpt-1-018"></a>

### E-STK-RPT-1-018 · Incorrect Serial and Batch Bundle row selection and fix button

`automation` · trigger `client` · applies to Incorrect Serial and Batch Bundle, Serial and Batch Bundle · confidence high

The Incorrect Serial and Batch Bundle report offers optional Item Code (`item_code`) and Warehouse (`warehouse`) filters and shows a checkbox on every row. A primary button for fixing bundle entries collects the checked rows and sends their full row data as `selected_rows` to the server method `fix_sabb_entries`, freezing the screen until it returns, then refreshes the report. What the fix does is defined by that server method.

**Refused when**

- The browser refuses the action when no row is checked and asks the user to select at least one row.

**Evidence** [incorrect_serial_and_batch_bundle.js L5–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_and_batch_bundle/incorrect_serial_and_batch_bundle.js#L5-L50) `<module>`

---

<a id="e-stk-rpt-1-019"></a>

### E-STK-RPT-1-019 · Incorrect Serial No Valuation filters

`report` · trigger `client` · applies to Incorrect Serial No Valuation · confidence high

The Incorrect Serial No Valuation form requires From Date (`from_date`) and To Date (`to_date`), which default to the start and end dates of the current fiscal year. The optional Item Code filter (`item_code`) lists only items with `has_serial_no` set to 1.

**Porting notes**

- These constraints are applied by the browser filter form only; the server report must be reviewed separately for what it enforces.

**Evidence** [incorrect_serial_no_valuation.js L5–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_no_valuation/incorrect_serial_no_valuation.js#L5-L33) `<module>`

---

<a id="e-stk-rpt-1-020"></a>

### E-STK-RPT-1-020 · Incorrect Stock Value Report filters

`report` · trigger `client` · applies to Incorrect Stock Value Report · confidence high

The Incorrect Stock Value Report form requires Company (`company`, user's default company) and Account (`account`). The Account picker lists only accounts of the selected company whose `account_type` is Stock. From Date (`from_date`) is optional and defaults to the first day of the current month.

**Porting notes**

- These constraints are applied by the browser filter form only; the server report must be reviewed separately for what it enforces.

**Evidence** [incorrect_stock_value_report.js L5–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.js#L5-L36) `<module>`

---

<a id="e-stk-rpt-1-021"></a>

### E-STK-RPT-1-021 · Item Price Stock, Item Prices and Item Where Used filters

`report` · trigger `client` · applies to Item Price Stock, Item Prices, Item Where Used · confidence high

Item Price Stock has a single optional Item filter (`item_code`). Item Prices has one filter (`items`) choosing Enabled Items only, Disabled Items only or All Items, defaulting to Enabled Items only. Item Where Used requires an Item (`item`) and optionally takes a Company (`company`) and a Section (`section`), which is blank, Where Used or References.

**Evidence** [item_price_stock.js L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_price_stock/item_price_stock.js#L4-L12) `<module>`; [item_prices.js L5–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.js#L5-L13) `<module>`; [item_where_used.js L5–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.js#L5-L25) `<module>`

---

<a id="e-stk-rpt-1-022"></a>

### E-STK-RPT-1-022 · Item Shortage Report filters

`report` · trigger `client` · applies to Item Shortage Report · confidence high

The Item Shortage Report form requires Company (`company`, system default company) and offers an optional multi-select of warehouses (`warehouse`). The warehouse suggestions are searched by the typed text only and are not restricted to the selected company in the browser.

**Porting notes**

- These constraints are applied by the browser filter form only; the server report must be reviewed separately for what it enforces.

**Evidence** [item_shortage_report.js L5–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_shortage_report/item_shortage_report.js#L5-L25) `<module>`

---

<a id="e-stk-rpt-1-023"></a>

### E-STK-RPT-1-023 · Item Variant Details filters and tree display

`report` · trigger `client` · applies to Item Variant Details · confidence high

The Item Variant Details form offers multi-selects for Items (`item`), Item Groups (`item_group`) and Warehouses (`warehouse`), all optional. The Items suggestions include only items with `has_variants` set to 1, that is template items. The result is displayed as a tree in which each row's parent is given by its `template` value.

**Evidence** [item_variant_details.js L4–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.js#L4-L30) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-024"></a>

### E-STK-RPT-1-024 · Item Wise Consumption filters

`report` · trigger `client` · applies to Item Wise Consumption · confidence high

The Item Wise Consumption form offers Supplier (`supplier`), From Date (`from_date`, default first day of the current month) and To Date (`to_date`, default last day of the current month). None of the three is mandatory.

**Evidence** [item_wise_consumption.js L5–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.js#L5-L27) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-025"></a>

### E-STK-RPT-1-025 · Itemwise Recommended Reorder Level filters

`report` · trigger `client` · applies to Itemwise Recommended Reorder Level · confidence high

The Itemwise Recommended Reorder Level form requires Item Group (`item_group`). From Date (`from_date`, default start of the current fiscal year), To Date (`to_date`, default today) and Brand (`brand`) are optional.

**Porting notes**

- These constraints are applied by the browser filter form only; the server report must be reviewed separately for what it enforces.

**Evidence** [itemwise_recommended_reorder_level.js L5–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.js#L5-L31) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-026"></a>

### E-STK-RPT-1-026 · Landed Cost Report filters and source voucher picker

`report` · trigger `client` · applies to Landed Cost Report, Landed Cost Voucher · confidence high

The Landed Cost Report form requires Company (`company`, user's default company), From Date (`from_date`, one month before today) and To Date (`to_date`, today). Raw Material Voucher Type (`raw_material_voucher_type`) is optional: blank, Purchase Receipt, Purchase Invoice, Stock Entry or Subcontracting Receipt. Raw Material Voucher No (`raw_material_voucher_no`) searches documents of the chosen type that are submitted (`docstatus` 1) and belong to the selected company. For Purchase Invoice the search is further limited to invoices with `update_stock` set to 1.

**Porting notes**

- These constraints are applied by the browser filter form only; the server report must be reviewed separately for what it enforces.

**Evidence** [landed_cost_report.js L5–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.js#L5-L59) `<module>`; [landed_cost_report.js L4–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.js#L4-L59) `<module>`

---

<a id="e-stk-rpt-1-027"></a>

### E-STK-RPT-1-027 · Negative Batch Report filters

`report` · trigger `client` · applies to Negative Batch Report · confidence high

The Negative Batch Report form offers Company (`company`, system default company), Item Code (`item_code`) and Warehouse (`warehouse`), none mandatory. The Item picker lists only items with `has_batch_no` set to 1. The Warehouse picker lists only warehouses of the selected company that are not group nodes (`is_group` 0) and not disabled (`disabled` 0).

**Porting notes**

- These constraints are applied by the browser filter form only; the server report must be reviewed separately for what it enforces.

**Evidence** [negative_batch_report.js L5–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.js#L5-L41) `<module>`

---

<a id="e-stk-rpt-1-028"></a>

### E-STK-RPT-1-028 · Product Bundle Balance filters

`report` · trigger `client` · applies to Product Bundle Balance · confidence high

The Product Bundle Balance form requires Company (`company`, user's default company) and Date (`date`, default today). Item (`item_code`), Item Group (`item_group`), Brand (`brand`) and Warehouse (`warehouse`) are optional. The Item picker uses the standard item search limited to non-stock items (`is_stock_item` 0). The standard item search returns only items that are not disabled, are not templates (`has_variants` 0) and have no end of life date (`end_of_life`) or one later than today; it matches the typed text against the item search fields and barcodes, and also against the description when the estimated number of items is below 50000.

**Porting notes**

- These constraints are applied by the browser filter form only; the server report must be reviewed separately for what it enforces.

**Evidence** [product_bundle_balance.js L5–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.js#L5-L55) `<module>`; [queries.py L241–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L241-L358) `item_query`

---

<a id="e-stk-rpt-1-029"></a>

### E-STK-RPT-1-029 · Product Bundle Balance row presentation

`report` · trigger `client` · applies to Product Bundle Balance · confidence high

The Product Bundle Balance report opens with its tree collapsed to the first level (`initial_depth` 0). Rows that have no `parent_item`, which are the top-level rows, are shown in bold.

**Evidence** [product_bundle_balance.js L56–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.js#L56-L65) `<module>`

---

<a id="e-stk-rpt-1-030"></a>

### E-STK-RPT-1-030 · Reserved Stock report filters

`report` · trigger `client` · applies to Reserved Stock, Stock Reservation Entry · confidence high

The Reserved Stock form requires Company (`company`, user's default company), From Date (`from_date`, one month before today) and To Date (`to_date`, today). Optional filters are Item (`item_code`, stock items only), Warehouse (`warehouse`, non-group warehouses of the company), Stock Reservation Entry (submitted entries of the company) and Project (`project`, projects of the company). Reservation Based On (`reservation_based_on`) is blank, Qty, or Serial and Batch. Status (`status`) is blank, Partially Reserved, Reserved, Partially Delivered or Delivered. The voucher filters are described in rule [E-STK-RPT-1-031](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-031): Voucher Type offers Sales Order, Work Order and Production Plan and is prefilled with Sales Order, and the source voucher type offers Pick List and Purchase Receipt.

**Porting notes**

- These constraints are applied by the browser filter form only; the server report must be reviewed separately for what it enforces.

**Evidence** [reserved_stock.js L5–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.js#L5-L62) `<module>`; [reserved_stock.js L116–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.js#L116-L138) `<module>`; [reserved_stock.js L4–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.js#L4-L138) `<module>`; [reserved_stock.js L63–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.js#L63-L115) `<module>`

---

<a id="e-stk-rpt-1-031"></a>

### E-STK-RPT-1-031 · Reserved Stock voucher filters

`report` · trigger `client` · applies to Reserved Stock, Stock Reservation Entry · confidence high

The Reserved Stock report's Voucher Type (`voucher_type`) is limited to Sales Order, Work Order or Production Plan and defaults to Sales Order. Voucher No (`voucher_no`) searches submitted documents of that type in the selected company. From Voucher Type (`from_voucher_type`) is limited to Pick List or Purchase Receipt and has no default, and From Voucher No (`from_voucher_no`) searches submitted documents of that type in the selected company.

**Porting notes**

- These constraints are applied by the browser filter form only; the server report must be reviewed separately for what it enforces.

**Evidence** [reserved_stock.js L63–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.js#L63-L115) `<module>`

---

<a id="e-stk-rpt-1-032"></a>

### E-STK-RPT-1-032 · Reserved Stock status and delivery highlighting

`report` · trigger `client` · applies to Reserved Stock · confidence high

On screen, the Reserved Stock status is coloured orange for Partially Reserved, blue for Reserved, purple for Partially Delivered and green for Delivered; other statuses are not coloured. The delivered quantity (`delivered_qty`) is red when it is not above zero, blue when it is above zero but less than the reserved quantity (`reserved_qty`), and green when it equals or exceeds the reserved quantity.

**Evidence** [reserved_stock.js L140–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.js#L140-L173) `<module>`

---

<a id="e-stk-rpt-1-033"></a>

### E-STK-RPT-1-033 · Serial and Batch Summary filters and dependent pickers

`report` · trigger `client` · applies to Serial and Batch Summary, Serial and Batch Bundle · confidence high

The Serial and Batch Summary form has no mandatory filter. Company (`company`) defaults to the user's default company, From Date (`from_date`) to one month before today and To Date (`to_date`) to today; Item (`item_code`) and Warehouse (`warehouse`) are free link filters. Voucher Type (`voucher_type`) choices come from the server query `get_voucher_type`, and Voucher No (`voucher_no`) is a multi-select of documents of the chosen type that offers nothing until a type is chosen. The Serial No and Batch No pickers call the server queries `get_serial_nos` and `get_batch_nos`, passing the chosen item code, voucher type and voucher numbers.

**Evidence** [serial_and_batch_summary.js L5–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.js#L5-L95) `<module>`

---

<a id="e-stk-rpt-1-034"></a>

### E-STK-RPT-1-034 · Serial No and Batch Traceability filters

`report` · trigger `client` · applies to Serial No and Batch Traceability, Serial and Batch Bundle · confidence high

The traceability form offers Item Code (`item_code`), searched through the Serial and Batch Bundle item query, which lists only enabled items that are tracked by serial number (`has_serial_no`) or by batch (`has_batch_no`), matches the typed text against the item identifier, and applies the user's Item permissions; a multi-select of batches (`batches`) limited to enabled batches (`disabled` 0); a multi-select of serial numbers (`serial_nos`); and a direction (`traceability_direction`) of Backward, Forward or Both, defaulting to Backward. When an item is chosen, both multi-selects suggest only that item's batches or serial numbers. No filter is mandatory in the form.

**Evidence** [serial_no_and_batch_traceability.js L5–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.js#L5-L57) `<module>`; [serial_and_batch_bundle.py L2705–2717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2705-L2717) `item_query`

---

<a id="e-stk-rpt-1-035"></a>

### E-STK-RPT-1-035 · Traceability cell links and direction colouring

`report` · trigger `client` · applies to Serial No and Batch Traceability · confidence high

In the traceability report, a row without an `item_code` shows an empty quantity (`qty`) cell. Non-empty `batch_no` and `serial_no` cells become links to the Batch or Serial No record. A link stays uncoloured when the user filtered on specific values of that kind and this value is not among them, or when the chosen item differs from the row's item. Otherwise it is green when the row's `direction` is Backward and red for any other direction.

**Evidence** [serial_no_and_batch_traceability.js L59–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.js#L59-L115) `<module>`

---

<a id="e-stk-rpt-1-036"></a>

### E-STK-RPT-1-036 · Serial No Ledger filters

`report` · trigger `client` · applies to Serial No Ledger · confidence high

The Serial No Ledger form requires Item Code (`item_code`), limited to items with `has_serial_no` set to 1. Warehouse (`warehouse`) is narrowed to the company only if a company filter value exists; the form itself defines no company filter. The Serial No picker (`serial_no`) is limited to serial numbers of the chosen item, and also to the chosen warehouse when one is set. As On Date (`posting_date`) defaults to today and Posting Time (`posting_time`) to the current time.

**Porting notes**

- These constraints are applied by the browser filter form only; the server report must be reviewed separately for what it enforces.

**Evidence** [serial_no_ledger.js L5–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.js#L5-L68) `<module>`

---

<a id="e-stk-rpt-1-037"></a>

### E-STK-RPT-1-037 · Roles allowed to run the batch, serial number and bundle reports

`permission` · trigger `report:Available Batch Report` · applies to Available Batch Report, Available Serial No, Batch Item Expiry Status, Batch-Wise Balance History, Incorrect Serial and Batch Bundle, Incorrect Serial No Valuation, Negative Batch Report, Serial and Batch Summary, Serial No and Batch Traceability, Serial No Ledger, Serial No Service Contract Expiry, Serial No Status, Serial No Warranty Expiry · confidence high

Each of the batch, serial number and bundle reports is open only to the roles listed in its report definition. Available Batch Report and Available Serial No and Batch Item Expiry Status and Batch-Wise Balance History: Stock User, Accounts Manager. Incorrect Serial and Batch Bundle: Stock User, Purchase Manager, Delivery Manager, System Manager, Delivery User, Manufacturing User, Purchase User, Stock Manager, Manufacturing Manager, Maintenance User. Incorrect Serial No Valuation: Stock User, Accounts Manager, Accounts User, Stock Manager. Negative Batch Report and Serial No and Batch Traceability: System Manager, Purchase User, Purchase Manager, Stock User, Stock Manager, Delivery User, Delivery Manager, Manufacturing User, Manufacturing Manager. Serial and Batch Summary: System Manager, Sales User, Purchase User, Stock User, Maintenance User. Serial No Ledger: Stock User, Purchase User, Sales User. Serial No Service Contract Expiry and Serial No Status and Serial No Warranty Expiry: Item Manager, Stock Manager, Stock User.

**Evidence** [available_batch_report.json L24–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_batch_report/available_batch_report.json#L24-L31) `<module>`; [available_serial_no.json L20–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.json#L20-L27) `<module>`; [batch_item_expiry_status.json L19–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_item_expiry_status/batch_item_expiry_status.json#L19-L26) `<module>`; [batch_wise_balance_history.json L19–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.json#L19-L26) `<module>`; [incorrect_serial_and_batch_bundle.json L24–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_and_batch_bundle/incorrect_serial_and_batch_bundle.json#L24-L55) `<module>`; [incorrect_serial_no_valuation.json L23–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_no_valuation/incorrect_serial_no_valuation.json#L23-L36) `<module>`; [negative_batch_report.json L25–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.json#L25-L53) `<module>`; [serial_and_batch_summary.json L22–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.json#L22-L38) `<module>`; [serial_no_and_batch_traceability.json L24–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.json#L24-L52) `<module>`; [serial_no_ledger.json L23–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.json#L23-L33) `<module>`; [serial_no_service_contract_expiry.json L23–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_service_contract_expiry/serial_no_service_contract_expiry.json#L23-L33) `<module>`; [serial_no_status.json L23–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_status/serial_no_status.json#L23-L33) `<module>`; [serial_no_warranty_expiry.json L23–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_warranty_expiry/serial_no_warranty_expiry.json#L23-L33) `<module>`; [available_batch_report.js L4–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_batch_report/available_batch_report.js#L4-L5) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-038"></a>

### E-STK-RPT-1-038 · Roles allowed to run the item, price, BOM and replenishment reports

`permission` · trigger `report:BOM Search` · applies to BOM Search, COGS By Item Group, Delayed Item Report, Item Balance (Simple), Item Price Stock, Item Prices, Item Shortage Report, Item Variant Details, Item Where Used, Item Wise Consumption, Item-wise Price List Rate, Items To Be Requested, Itemwise Recommended Reorder Level, Requested Items To Be Transferred · confidence high

Each of the item, price, BOM and replenishment reports is open only to the roles listed in its report definition. BOM Search: Manufacturing Manager, Manufacturing User. COGS By Item Group: Accounts User, Accounts Manager, Auditor. Delayed Item Report: Accounts User, Sales User, Stock Manager, Stock User, Maintenance User. Item Balance (Simple) and Item Shortage Report: Sales User, Purchase User, Stock User. Item Price Stock and Itemwise Recommended Reorder Level: Item Manager, Stock Manager, Stock User, Sales User, Purchase User, Maintenance User, Accounts User, Manufacturing User. Item Prices and Item Wise Consumption: Stock User, Accounts Manager. Item Variant Details: Maintenance User, Accounts User, Stock User, Stock Manager, Purchase User, Sales User, Manufacturing User, Item Manager. Item Where Used: Stock User, Stock Manager, Manufacturing User, Manufacturing Manager, Item Manager. Item-wise Price List Rate: Sales Master Manager, Purchase Master Manager. Items To Be Requested: Purchase Manager, Stock Manager, Stock User, Purchase User. Requested Items To Be Transferred: Stock User, Manufacturing User, Manufacturing Manager, Stock Manager.

**Evidence** [bom_search.json L20–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/bom_search/bom_search.json#L20-L27) `<module>`; [cogs_by_item_group.json L22–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.json#L22-L32) `<module>`; [delayed_item_report.json L21–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_item_report/delayed_item_report.json#L21-L37) `<module>`; [item_balance_(simple).json L19–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_balance_(simple)/item_balance_(simple).json#L19-L29) `<module>`; [item_price_stock.json L19–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_price_stock/item_price_stock.json#L19-L44) `<module>`; [item_prices.json L19–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.json#L19-L26) `<module>`; [item_shortage_report.json L22–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_shortage_report/item_shortage_report.json#L22-L32) `<module>`; [item_variant_details.json L19–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.json#L19-L44) `<module>`; [item_where_used.json L20–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.json#L20-L36) `<module>`; [item_wise_consumption.json L19–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.json#L19-L26) `<module>`; [item_wise_price_list_rate.json L19–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_price_list_rate/item_wise_price_list_rate.json#L19-L26) `<module>`; [items_to_be_requested.json L19–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/items_to_be_requested/items_to_be_requested.json#L19-L32) `<module>`; [itemwise_recommended_reorder_level.json L19–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.json#L19-L44) `<module>`; [requested_items_to_be_transferred.json L20–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/requested_items_to_be_transferred/requested_items_to_be_transferred.json#L20-L33) `<module>`; [bom_search.js L4–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/bom_search/bom_search.js#L4-L5) `<module>`

---

<a id="e-stk-rpt-1-039"></a>

### E-STK-RPT-1-039 · Roles allowed to run the order, trend, valuation, cost and reservation reports

`permission` · trigger `report:Delayed Order Report` · applies to Delayed Order Report, Delivery Note Trends, FIFO Queue vs Qty After Transaction Comparison, Incorrect Balance Qty After Transaction, Incorrect Stock Value Report, Landed Cost Report, Material Requests for which Supplier Quotations are not created, Product Bundle Balance, Purchase Receipt Trends, Reserved Stock · confidence high

Each of the order, trend, valuation, cost and reservation reports is open only to the roles listed in its report definition. Delayed Order Report: Accounts User, Sales User, Stock Manager, Stock User, Maintenance User. Delivery Note Trends: Stock User, Stock Manager, Sales User, Accounts User. FIFO Queue vs Qty After Transaction Comparison: Administrator. Incorrect Balance Qty After Transaction: Stock User, Stock Manager, Purchase User. Incorrect Stock Value Report: Stock User, Accounts Manager. Landed Cost Report: Stock Manager, Stock User, Purchase Manager, Purchase User. Material Requests for which Supplier Quotations are not created: Purchase Manager, Stock Manager, Stock User, Purchase User. Product Bundle Balance: Stock User. Purchase Receipt Trends: Stock Manager, Stock User, Purchase User, Accounts User. Reserved Stock: System Manager, Stock Manager, Stock User, Sales Manager, Sales User, Purchase Manager, Purchase User.

**Evidence** [delayed_order_report.json L21–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_order_report/delayed_order_report.json#L21-L37) `<module>`; [delivery_note_trends.json L23–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delivery_note_trends/delivery_note_trends.json#L23-L36) `<module>`; [fifo_queue_vs_qty_after_transaction_comparison.json L23–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/fifo_queue_vs_qty_after_transaction_comparison/fifo_queue_vs_qty_after_transaction_comparison.json#L23-L27) `<module>`; [incorrect_balance_qty_after_transaction.json L22–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_balance_qty_after_transaction/incorrect_balance_qty_after_transaction.json#L22-L32) `<module>`; [incorrect_stock_value_report.json L22–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.json#L22-L29) `<module>`; [landed_cost_report.json L24–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.json#L24-L37) `<module>`; [material_requests_for_which_supplier_quotations_are_not_created.json L20–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/material_requests_for_which_supplier_quotations_are_not_created/material_requests_for_which_supplier_quotations_are_not_created.json#L20-L33) `<module>`; [product_bundle_balance.json L19–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.json#L19-L23) `<module>`; [purchase_receipt_trends.json L23–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/purchase_receipt_trends/purchase_receipt_trends.json#L23-L36) `<module>`; [reserved_stock.json L22–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.json#L22-L44) `<module>`; [delayed_order_report.js L4–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_order_report/delayed_order_report.js#L4-L5) `<module>`

---

<a id="e-stk-rpt-1-040"></a>

### E-STK-RPT-1-040 · Voucher type choices for the summary

`report` · trigger `api:erpnext.stock.report.serial_and_batch_summary.serial_and_batch_summary.get_voucher_type` · applies to Serial and Batch Summary · confidence high

The Voucher Type picker of Serial and Batch Summary is built in two steps. First the server collects the distinct document types that have a field named `serial_and_batch_bundle` in the standard field definitions (`DocField`). It then returns, without duplicates, every document type that has any field whose `options` names one of those types, which in practice is the parent of a child table that carries bundles but would also include a document type that merely links to one of them. When text has been typed, the returned document type name must contain it.

**Edge cases**

- The paging arguments and the search field passed by the picker are not used, so all matches are requested in one answer.
- Only `DocField` records are read, so fields added as site customisations are not considered.
- The method performs no permission check of its own.
- A document type that carries the `serial_and_batch_bundle` field itself but is not named in the `options` of any field is not offered.

**Evidence** [serial_and_batch_summary.py L193–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L193-L208) `get_voucher_type`; [serial_and_batch_summary.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L195-L207) `get_voucher_type`; [serial_and_batch_summary.js L38–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.js#L38-L48) `<module>`

---

<a id="e-stk-rpt-1-041"></a>

### E-STK-RPT-1-041 · Reports that add a total row

`report` · trigger `report:Available Batch Report` · applies to Available Batch Report, Batch-Wise Balance History, Item Wise Consumption · confidence high

The report definitions of Available Batch Report, Batch-Wise Balance History and Item Wise Consumption switch on the total row (`add_total_row` 1), so the framework appends a totals row to the rows that the report returns. Which columns the framework sums is not defined in this package.

**Porting notes**

- The total row is produced by the reporting framework, not by the report code.

**Open questions**

- Which column types the framework includes in the total row.

**Evidence** [available_batch_report.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_batch_report/available_batch_report.json#L2-L2) `<module>`; [batch_wise_balance_history.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.json#L2-L2) `<module>`; [item_wise_consumption.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.json#L2-L2) `<module>`; [available_batch_report.js L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_batch_report/available_batch_report.js#L4-L4) `<module>`; [batch_wise_balance_history.js L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.js#L4-L4) `<module>`; [item_wise_consumption.js L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.js#L4-L4) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-042"></a>

### E-STK-RPT-1-042 · Negative Batch Report runs as a prepared report

`report` · trigger `report:Negative Batch Report` · applies to Negative Batch Report · confidence medium

The Negative Batch Report definition is marked as a prepared report (`prepared_report` 1), so the framework generates its result as a stored background run instead of computing it inside the page request.

**Porting notes**

- Queueing, storage and expiry of prepared results belong to the framework.

**Open questions**

- Whether a site can switch this flag off on the report record.

**Evidence** [negative_batch_report.json L21–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.json#L21-L21) `<module>`; [negative_batch_report.js L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.js#L4-L4) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-043"></a>

### E-STK-RPT-1-043 · Voucher rows counted as booked to an account in COGS By Item Group

`calculation` · trigger `report:COGS By Item Group` · applies to COGS By Item Group · confidence high

For COGS By Item Group, the voucher types whose item rows carry their own expense account are Delivery Note, Sales Invoice, POS Invoice, Stock Entry, Purchase Invoice, Purchase Receipt and Subcontracting Receipt; a Subcontracting Receipt covers both its item rows and its supplied item rows. A stock value entry of one of these types counts as booked to the account only when its `voucher_detail_no` row has that `expense_account`. A Stock Reconciliation is judged per voucher instead, and every other voucher type is always counted. A Stock Entry row is looked up in Stock Entry Detail.

**Evidence** [cogs_by_item_group.py L23–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.py#L23-L31) `<module>`; [cogs_by_item_group.py L104–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.py#L104-L130) `is_booked_to_account`; [cogs_by_item_group.py L114–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.py#L114-L130) `get_rows_booked_to_account`

---

<a id="e-stk-rpt-1-044"></a>

### E-STK-RPT-1-044 · Available Batch Report assembly and columns

`report` · trigger `report:Available Batch Report` · applies to Available Batch Report · confidence high

The Available Batch Report collects per-batch balances from two sources of the stock ledger, merges them, drops zero balances and returns one row per item, warehouse and batch. The columns are item code, warehouse, batch number, expiry date and balance quantity (`balance_qty`); an item name column is inserted after the item code only when the `show_item_name` filter is set. The report applies no filter validation and no explicit sort order.

**Evidence** [available_batch_report.py L12–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_batch_report/available_batch_report.py#L12-L16) `execute`; [available_batch_report.py L19–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_batch_report/available_batch_report.py#L19-L67) `get_columns`; [available_batch_report.py L70–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_batch_report/available_batch_report.py#L70-L77) `get_data`

---

<a id="e-stk-rpt-1-045"></a>

### E-STK-RPT-1-045 · Batch balance from ledger entries that carry the batch directly

`calculation` · trigger `report:Available Batch Report` · applies to Available Batch Report, Stock Ledger Entry, Batch · confidence high

For Stock Ledger Entry rows that name a batch in `batch_no`, the report joins each row to its Batch record, ignores cancelled rows (`is_cancelled` set) and sums `actual_qty` grouped by batch, item and warehouse. The batch expiry date is returned with each group. Each group is stored under the key item, warehouse and batch.

**Evidence** [available_batch_report.py L92–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_batch_report/available_batch_report.py#L92-L119) `get_batchwise_data_from_stock_ledger`

---

<a id="e-stk-rpt-1-046"></a>

### E-STK-RPT-1-046 · Batch balance from serial and batch bundles is added to the direct balance

`calculation` · trigger `report:Available Batch Report` · applies to Available Batch Report, Serial and Batch Bundle, Stock Ledger Entry · confidence high

A second query takes non-cancelled Stock Ledger Entry rows with `docstatus` 1, joins them through `serial_and_batch_bundle` to their Serial and Batch Entry rows and then to Batch, and sums the entry quantity (`qty`). When the same item, warehouse and batch already has a balance from directly recorded batches, the bundle quantity (missing treated as zero) is added to it; otherwise the bundle result becomes a new row.

**Porting notes**

- The query groups by the warehouse on the bundle entry but selects and keys by the warehouse on the ledger row; a port should group and key on one consistent warehouse.

**Open questions**

- Whether a ledger row can carry both a batch number and a bundle for the same quantity, which would count it twice.

**Evidence** [available_batch_report.py L122–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_batch_report/available_batch_report.py#L122-L153) `get_batchwise_data_from_serial_batch_bundle`

---

<a id="e-stk-rpt-1-047"></a>

### E-STK-RPT-1-047 · Zero batch balances are omitted

`report` · trigger `report:Available Batch Report` · applies to Available Batch Report · confidence high

After merging, a row is left out only when its balance quantity is exactly equal to 0. No rounding is applied first, so negative balances and very small floating point remainders are listed.

**Evidence** [available_batch_report.py L80–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_batch_report/available_batch_report.py#L80-L89) `parse_batchwise_data`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-048"></a>

### E-STK-RPT-1-048 · Available Batch Report filters on company, item, batch, date and expiry

`report` · trigger `called-by:get_batchwise_data_from_stock_ledger` · applies to Available Batch Report · confidence high

Both balance queries are restricted by company, item code and batch number when those filters have values. Only ledger rows with `posting_datetime` up to and including 23:59:59.999999 of the report date (`to_date`) count. Unless `include_expired_batches` is set, only batches whose expiry date is on or after the report date, or which have no expiry date, are included; a batch expiring on the report date is still included. When `show_item_name` is set the item name is read from the Batch record.

**Edge cases**

- Expiry is judged against the report date, not against the current date, so a past report date can list batches that have expired since.

**Evidence** [available_batch_report.py L156–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_batch_report/available_batch_report.py#L156-L171) `get_query_based_on_filters`; [available_batch_report.py L187–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_batch_report/available_batch_report.py#L187-L190) `get_query_based_on_filters`

**Tests cited** `TestAvailableBatchReport.test_expired_batches_are_left_out_for_a_past_date`, `TestAvailableBatchReport.test_batch_issued_after_today_is_listed_for_today`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-049"></a>

### E-STK-RPT-1-049 · Available Batch Report warehouse and warehouse type restriction

`report` · trigger `called-by:get_batchwise_data_from_stock_ledger` · applies to Available Batch Report, Warehouse · confidence high

When a warehouse is selected, the report counts only ledger rows in non-group warehouses (`is_group` 0) lying inside its tree range (`lft` to `rgt`, the warehouse itself included when it is not a group). Only when no warehouse is selected does the `warehouse_type` filter apply, restricting rows to non-group warehouses of that type.

**Edge cases**

- A selected warehouse takes precedence and the warehouse type is then ignored.
- When the selected warehouse tree or warehouse type contains no non-group warehouse, the restriction is applied with an empty warehouse list.

**Porting notes**

- The query is built directly and the cited code adds no company restriction or record permission beyond the chosen filters.

**Evidence** [available_batch_report.py L172–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_batch_report/available_batch_report.py#L172-L185) `get_query_based_on_filters`

---

<a id="e-stk-rpt-1-050"></a>

### E-STK-RPT-1-050 · Available Serial No run preconditions and early exit

`report` · trigger `report:Available Serial No` · applies to Available Serial No, Stock Ledger Entry · confidence high

The report first refuses a date range whose From Date is later than its To Date, then warns if an item valuation reposting is running. It selects the serial-tracked items and reads their ledger entries for the range; when there is no such item or no entry, it returns the columns with no rows and no opening row.

**Refused when**

- The report is refused when both dates are given and From Date is after To Date; the user is told From Date must come first.

**Evidence** [available_serial_no.py L21–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L21-L30) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestStockLedgerReeport.test_item_without_serial_nos_lists_nothing`

---

<a id="e-stk-rpt-1-051"></a>

### E-STK-RPT-1-051 · Warning while item valuation reposting is in progress

`automation` · trigger `called-by:execute` · applies to Available Serial No, Repost Item Valuation · confidence high

If any submitted (`docstatus` 1) Repost Item Valuation record has status Queued or In Progress, the user is shown a non-blocking alert that item valuation in the report may be wrong. The report still runs.

**Evidence** [utils.py L776–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L776-L783) `is_reposting_item_valuation_in_progress`; [available_serial_no.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L24-L24) `execute`

---

<a id="e-stk-rpt-1-052"></a>

### E-STK-RPT-1-052 · Only serial-tracked items are reported

`report` · trigger `called-by:execute` · applies to Available Serial No, Item · confidence high

The item set for the report is every Item with `has_serial_no` equal to 1, narrowed to the selected `item_code` when one is given. A selected item that is not serial-tracked therefore yields no rows.

**Evidence** [available_serial_no.py L283–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L283-L290) `get_items`

**Tests cited** `TestStockLedgerReeport.test_item_without_serial_nos_lists_nothing`

---

<a id="e-stk-rpt-1-053"></a>

### E-STK-RPT-1-053 · Ledger entries listed by Available Serial No

`report` · trigger `called-by:execute` · applies to Available Serial No, Stock Ledger Entry · confidence high

The report lists non-cancelled Stock Ledger Entry rows with `docstatus` below 2 whose `posting_datetime` falls between 00:00:00 of From Date and 23:59:59.999999 of To Date, for the selected items, ordered by posting date-time and then creation time. Voucher number, project and company filters apply when given (unless the name is also an inventory dimension field), configured inventory dimension filters restrict their columns, a batch filter matches the batch number or a bundle containing it, and a warehouse filter covers the warehouse tree. The listing is not final: when the item, warehouse and From Date filters are set, the opening balance step removes rows of Opening Stock reconciliations dated on From Date and counts them in the opening (see [E-STK-RPT-1-054](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-054)).

**Evidence** [stock_ledger.py L479–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L479-L510) `get_stock_ledger_entries`; [stock_ledger.py L512–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L512-L538) `get_stock_ledger_entries`; [available_serial_no.py L27–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L27-L27) `execute`; [stock_ledger.py L749–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L749-L766) `get_opening_balance`; [available_serial_no.py L34–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L34-L34) `execute`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-stk-rpt-1-054"></a>

### E-STK-RPT-1-054 · Available Serial No opening balance row

`calculation` · trigger `called-by:execute` · applies to Available Serial No, Stock Reconciliation, Stock Ledger Entry · confidence high

An opening row is produced only when the item, warehouse and From Date filters are all set and the warehouse filter is then resolved to the selected warehouses with all warehouses inside their tree ranges. Stock Reconciliation vouchers with purpose Opening Stock dated exactly on From Date are treated as part of the opening: their rows are removed from the listed entries. For each item and warehouse the latest earlier entry (by posting date-time, creation and name) is taken, and the opening quantity and stock value are the sums of those entries' `qty_after_transaction` and `stock_value`. The opening valuation rate is value divided by quantity, or 0 when the quantity is zero.

**Edge cases**

- The entries removed from the listing are kept aside, flagged `is_opening_entry`, so that their serial numbers still count in the opening serial balance.
- The search for earlier entries applies the voucher number, project, company and inventory dimension filters when given, but no batch filter.
- The opening rows are returned even when the summed quantity and value are zero.
- No opening row is produced when the date range itself has no ledger entry, because the report ends before this step.

**Formula**

opening rate = summed stock value / summed quantity when the quantity is not zero, else 0

**Evidence** [stock_ledger.py L734–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L734-L771) `get_opening_balance`; [stock_ledger.py L775–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L775-L794) `get_opening_balance`; [stock_ledger.py L802–822](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L802-L822) `get_opening_balance`; [available_serial_no.py L33–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L33-L38) `execute`; [stock_ledger.py L842–866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L842-L866) `get_matching_warehouses`; [available_serial_no.py L29–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L29-L30) `execute`

**Tests cited** `TestStockLedgerReeport.test_opening_stock_on_from_date_is_in_the_balance`

---

<a id="e-stk-rpt-1-055"></a>

### E-STK-RPT-1-055 · Serial numbers in stock before the report period

`calculation` · trigger `called-by:process_stock_ledger_entries` · applies to Available Serial No, Serial and Batch Bundle, Stock Ledger Entry · confidence high

When a From Date is given, the starting serial balance for each item and warehouse is rebuilt from history. It uses non-cancelled entries of the items and warehouses seen in the report that are before 00:00:00 of From Date or belong to an opening voucher. Bundled entries contribute the sum of their bundle quantities per serial number; entries without a bundle but with `serial_no` text contribute +1 per serial number when `actual_qty` is above zero and -1 otherwise. A serial number is in stock only when its net sum is above zero.

**Edge cases**

- The history query applies no company, voucher, project, batch or inventory dimension filter.
- Balance serial numbers start in sorted order.

**Evidence** [available_serial_no.py L69–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L69-L94) `get_serial_nos_in_stock`; [available_serial_no.py L97–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L97-L106) `get_bundle_serial_qty`; [available_serial_no.py L109–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L109-L118) `get_legacy_serial_entries`; [available_serial_no.py L58–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L58-L60) `process_stock_ledger_entries`

**Tests cited** `TestStockLedgerReeport.test_balance_serial_nos_include_stock_before_from_date`, `TestStockLedgerReeport.test_serial_nos_of_entries_without_bundle_are_in_the_balance`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-056"></a>

### E-STK-RPT-1-056 · Available Serial No per-row quantities and value rate

`calculation` · trigger `called-by:process_stock_ledger_entries` · applies to Available Serial No, Stock Ledger Entry · confidence high

Each listed entry is enriched with its item's details. Its incoming quantity is the larger of `actual_qty` and 0, and its outgoing quantity is the smaller of the two, so outgoing figures are negative. When `actual_qty` is not zero, the in/out rate is `stock_value_difference` divided by `actual_qty`, rounded to the System Settings `float_precision` value converted to an integer. When the quantity is zero and the voucher is a Stock Reconciliation, the rate is the entry's `valuation_rate`; other zero-quantity entries get no rate.

**Settings**

- System Settings `float_precision` sets the rounding of the in/out rate; an unset value is converted to 0 before use.

**Formula**

in_out_rate = round(stock_value_difference / actual_qty, float_precision)

**Evidence** [available_serial_no.py L121–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L121-L130) `update_stock_ledger_entry`; [available_serial_no.py L39–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L39-L39) `execute`

**Tests cited** `TestStockLedgerReeport.test_available_serial_no`

---

<a id="e-stk-rpt-1-057"></a>

### E-STK-RPT-1-057 · Available Serial No running serial balance

`state` · trigger `called-by:process_stock_ledger_entries` · applies to Available Serial No, Serial and Batch Bundle · confidence high

Rows are processed in ledger order after the opening row, if any. A row's serial numbers come from its `serial_no` text (split on commas and new lines, trimmed, blanks removed) or, when that is empty, from its bundle. When `actual_qty` is above zero each serial number is added to the balance of that item and warehouse; otherwise, including a zero quantity, it is removed. The row shows its own serial numbers and the resulting balance serial numbers, one per line.

**Edge cases**

- Without a From Date the balance starts empty.

**Evidence** [available_serial_no.py L133–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L133-L148) `update_available_serial_nos`; [available_serial_no.py L49–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L49-L66) `process_stock_ledger_entries`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [serial_no.py L170–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L170-L178) `get_serial_nos_from_sle_list`

---

<a id="e-stk-rpt-1-058"></a>

### E-STK-RPT-1-058 · Available Serial No columns and valuation field type

`report` · trigger `report:Available Serial No` · applies to Available Serial No · confidence high

The columns show date, item, item name, stock UOM, incoming, outgoing and balance quantity, warehouse, the row and balance serial numbers, incoming rate, balance valuation rate, in/out rate, balance value, value change, bundle, voucher type and number, and company. The two valuation rate columns take their field type from the `valuation_field_type` filter; they are formatted in the company's default currency only when that type is Currency.

**Evidence** [available_serial_no.py L151–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L151-L212) `get_columns`; [available_serial_no.py L213–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L213-L280) `get_columns`

---

<a id="e-stk-rpt-1-059"></a>

### E-STK-RPT-1-059 · Batch Item Expiry Status filter validation

`validation` · trigger `report:Batch Item Expiry Status` · applies to Batch Item Expiry Status · confidence high

Before running, the report refuses a From Date later than the To Date, a missing filter set, a missing From Date and a missing To Date, in that order.

**Refused when**

- From Date after To Date: the user is told From Date must be before To Date.
- No filters at all: the user is asked to select the required filters.
- No From Date: the user is told From Date is required.
- No To Date: the user is told To Date is required.

**Evidence** [batch_item_expiry_status.py L18–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_item_expiry_status/batch_item_expiry_status.py#L18-L26) `execute`; [batch_item_expiry_status.py L29–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_item_expiry_status/batch_item_expiry_status.py#L29-L37) `validate_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-stk-rpt-1-060"></a>

### E-STK-RPT-1-060 · Batches selected by the expiry status report

`report` · trigger `report:Batch Item Expiry Status` · applies to Batch Item Expiry Status, Batch · confidence high

The report lists enabled batches (`disabled` 0) whose stored `batch_qty` is above 0 and whose `expiry_date` lies between From Date and To Date inclusive, optionally for one item, ordered by expiry date and then creation time. When the user is limited to certain companies and the Item master uses company restrictions, only batches of items allowed for those companies are listed. After permitted quantities are applied, batches whose quantity is not above 0 are dropped.

**Edge cases**

- A batch with no expiry date is never listed.
- A batch whose stored quantity is zero or negative is excluded even if a permitted warehouse holds a positive quantity.

**Evidence** [batch_item_expiry_status.py L71–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_item_expiry_status/batch_item_expiry_status.py#L71-L103) `get_batch_details`; [company_restriction.py L83–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L83-L97) `get_allowed_masters_condition`

**Tests cited** `TestBatchItemExpiryStatus.test_batches_are_filtered_by_expiry_date`, `TestBatchItemExpiryStatus.test_batch_listed_with_balance`

---

<a id="e-stk-rpt-1-061"></a>

### E-STK-RPT-1-061 · Batch quantity limited to permitted warehouses

`permission` · trigger `called-by:get_batch_details` · applies to Batch Item Expiry Status, Batch, Warehouse · confidence high

If the user's Warehouse user permissions applicable to Stock Ledger Entry name any warehouses and there are batches to show, each batch's quantity is replaced by its net quantity in those warehouses, or 0 if it has none there. Without such permissions the quantity stored on the Batch record is shown.

**Evidence** [batch_item_expiry_status.py L106–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_item_expiry_status/batch_item_expiry_status.py#L106-L115) `set_permitted_batch_qty`

**Tests cited** `TestBatchItemExpiryStatus.test_quantity_counts_only_permitted_warehouses`, `TestBatchItemExpiryStatus.test_permission_for_another_doctype_does_not_limit_the_quantity`

---

<a id="e-stk-rpt-1-062"></a>

### E-STK-RPT-1-062 · Net batch quantity across bundled and direct ledger entries

`calculation` · trigger `called-by:set_permitted_batch_qty` · applies to Batch, Stock Ledger Entry, Serial and Batch Bundle · confidence high

The net quantity of a batch in a set of warehouses is the sum, over non-cancelled ledger rows there, of Serial and Batch Entry quantities for that batch in the rows' bundles, plus `actual_qty` of rows that name the batch directly and have no bundle. No date limit is applied.

**Formula**

batch_qty = sum(bundle entry qty) + sum(actual_qty of rows without a bundle)

**Evidence** [batch_item_expiry_status.py L118–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_item_expiry_status/batch_item_expiry_status.py#L118-L143) `get_batch_qty_in_warehouses`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-063"></a>

### E-STK-RPT-1-063 · Batch expiry report row values

`report` · trigger `report:Batch Item Expiry Status` · applies to Batch Item Expiry Status · confidence high

Each row shows the item, item name, batch, stock UOM, quantity, expiry date and days to expiry, computed as expiry date minus today in days. The figure is negative for expired batches and left empty when a batch has no expiry date.

**Formula**

days to expiry = expiry date - today

**Evidence** [batch_item_expiry_status.py L52–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_item_expiry_status/batch_item_expiry_status.py#L52-L68) `get_data`

---

<a id="e-stk-rpt-1-064"></a>

### E-STK-RPT-1-064 · Batch-Wise Balance History rows, rounding and valuation rate

`calculation` · trigger `report:Batch-Wise Balance History` · applies to Batch-Wise Balance History · confidence high

Rows are ordered by item, then warehouse, then batch. A row is emitted when any of opening, in, out or balance quantity is non-zero before final rounding. Quantities, balance value and valuation rate are rounded to the default `float_precision`, or 3 when it is unset or zero. The valuation rate is balance value divided by balance quantity, or 0 when the quantity is zero. An `item` filter, if passed, limits rows to that item.

**Edge cases**

- A batch whose opening, in, out and balance quantities are all zero is left out even if it still carries a balance value.

**Formula**

valuation rate = balance value / balance quantity when the quantity is not zero, else 0

**Evidence** [batch_wise_balance_history.py L39–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L39-L72) `execute`

---

<a id="e-stk-rpt-1-065"></a>

### E-STK-RPT-1-065 · Batch-Wise Balance History columns and item details

`report` · trigger `report:Batch-Wise Balance History` · applies to Batch-Wise Balance History, Item · confidence high

The report shows item, item name, description, warehouse, batch, opening, in, out and balance quantity, valuation rate, balance value and UOM. Item name, description and stock UOM come from a lookup of every Item record.

**Porting notes**

- The item lookup loads the whole Item table regardless of the filters.

**Evidence** [batch_wise_balance_history.py L75–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L75-L93) `get_columns`; [batch_wise_balance_history.py L328–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L328-L333) `get_item_details`

---

<a id="e-stk-rpt-1-066"></a>

### E-STK-RPT-1-066 · Batch history starts from the last completed stock closing

`calculation` · trigger `called-by:get_item_warehouse_batch_map` · applies to Batch-Wise Balance History, Stock Closing Entry, Stock Closing Balance · confidence high

The report looks for the company's latest submitted Stock Closing Entry with status Completed whose `to_date` is before From Date (newest `to_date`, then creation). When one exists, its closing balances are loaded and only ledger movements after its `to_date` are added. The movements are then read from both directly recorded batches and bundles. A closing balance row carries the closing date as its posting date, which is before From Date, so it counts towards the opening quantity.

**Evidence** [batch_wise_balance_history.py L96–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L96-L107) `get_stock_ledger_entries`; [stock_closing_entry.py L651–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L651-L665) `StockClosing.get_last_stock_closing_entry`; [stock_closing_entry.py L394–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L394-L394) `StockClosingEntry.create_stock_closing_balance_entries`; [batch_wise_balance_history.py L253–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L253-L256) `get_item_warehouse_batch_map`

**Tests cited** `TestBatchWiseBalanceHistory.test_group_warehouse_reads_closing_balance_of_its_children`

---

<a id="e-stk-rpt-1-067"></a>

### E-STK-RPT-1-067 · Closing balance rows taken into batch history

`report` · trigger `called-by:get_stock_ledger_entries` · applies to Batch-Wise Balance History, Stock Closing Balance · confidence high

Closing balances are filtered by item, company and batch when given. A selected warehouse is expanded to all its descendants plus itself; only when no warehouse is selected does a warehouse type select its non-group warehouses. Only rows of the chosen closing entry that have a batch and no inventory dimension key are used.

**Edge cases**

- A warehouse type with no non-group warehouse passes an empty warehouse list to the closing balance query, whereas the movement queries add no warehouse restriction in that case.

**Evidence** [batch_wise_balance_history.py L110–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L110-L128) `get_stock_closing_balance`; [stock_closing_entry.py L725–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L725-L753) `StockClosing.get_stock_closing_balance`; [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`; [batch_wise_balance_history.py L161–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L161-L169) `get_stock_ledger_entries_for_batch_no`

**Tests cited** `TestBatchWiseBalanceHistory.test_group_warehouse_reads_closing_balance_of_its_children`, `TestBatchWiseBalanceHistory.test_warehouse_type_does_not_widen_the_selected_warehouse`

---

<a id="e-stk-rpt-1-068"></a>

### E-STK-RPT-1-068 · Batch movements recorded directly on ledger entries

`calculation` · trigger `called-by:get_stock_ledger_entries` · applies to Batch-Wise Balance History, Stock Ledger Entry · confidence high

Direct batch movements are non-cancelled rows with `docstatus` below 2, a non-empty `batch_no` and `posting_datetime` earlier than the start of the day after To Date. Quantity and `stock_value_difference` are summed per voucher, batch, item and warehouse. Warehouse, warehouse type (only without a warehouse, and only if the type has non-group warehouses), item, batch and company filters apply. After a stock closing only rows with `posting_datetime` later than the closing date (taken as a date-time) are read, and an optional `to_datetime` cuts off later rows.

**Refused when**

- The query is refused when From Date is missing.
- The query is refused when To Date is missing.

**Edge cases**

- The closing date converted to a date-time is midnight at the start of that day, so direct-batch rows posted later on the closing date appear to be counted again on top of the closing balance, while bundled rows of that day are not.
- A warehouse type with no non-group warehouse adds no warehouse restriction.

**Porting notes**

- The function is marked as deprecated but is still called.

**Open questions**

- Whether the apparent double count of the closing date for direct-batch rows is intended.

**Evidence** [batch_wise_balance_history.py L131–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L131-L158) `get_stock_ledger_entries_for_batch_no`; [batch_wise_balance_history.py L160–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L160-L181) `get_stock_ledger_entries_for_batch_no`

---

<a id="e-stk-rpt-1-069"></a>

### E-STK-RPT-1-069 · Batch movements recorded in serial and batch bundles

`calculation` · trigger `called-by:get_stock_ledger_entries` · applies to Batch-Wise Balance History, Serial and Batch Bundle, Stock Ledger Entry · confidence high

Bundled batch movements join non-cancelled ledger rows (`docstatus` below 2, `has_batch_no` 1, `posting_datetime` up to 23:59:59.999999 of To Date) to their Serial and Batch Entry rows and sum entry quantity and value difference per voucher, batch and entry warehouse. The batch filter applies to the bundle entry; item, company and warehouse apply to the ledger row. Warehouse type restricts the ledger row only when no warehouse is selected and the type has at least one non-group warehouse (`is_group` 0). After a stock closing only rows with `posting_date` after the closing date are read, and `to_datetime` cuts off later rows.

**Edge cases**

- A warehouse type with no non-group warehouse adds no warehouse restriction, so movements of all warehouses are read.

**Evidence** [batch_wise_balance_history.py L184–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L184-L209) `get_stock_ledger_entries_for_batch_bundle`; [batch_wise_balance_history.py L211–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L211-L235) `get_stock_ledger_entries_for_batch_bundle`

**Tests cited** `TestBatchWiseBalanceHistory.test_warehouse_type_does_not_widen_the_selected_warehouse`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-stk-rpt-1-070"></a>

### E-STK-RPT-1-070 · Warehouse tree filter used by batch movement queries

`report` · trigger `called-by:get_stock_ledger_entries_for_batch_no` · applies to Warehouse, Stock Ledger Entry · confidence high

A warehouse filter (one name or several) keeps ledger rows whose warehouse lies within the tree range of any selected warehouse, the selected warehouse itself included. With no warehouse filter the query is unchanged.

**Evidence** [warehouse.py L382–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L382-L414) `apply_warehouse_filter`; [batch_wise_balance_history.py L160–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L160-L160) `get_stock_ledger_entries_for_batch_no`; [batch_wise_balance_history.py L211–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L211-L211) `get_stock_ledger_entries_for_batch_bundle`

---

<a id="e-stk-rpt-1-071"></a>

### E-STK-RPT-1-071 · Opening, in, out and balance per item, warehouse and batch

`calculation` · trigger `called-by:execute` · applies to Batch-Wise Balance History · confidence high

Each movement or closing row is accumulated per item, warehouse and batch. A row dated before From Date adds its quantity to opening. A row dated from From Date to To Date inclusive adds a positive quantity to in, and the absolute value of any other quantity to out. Every row adds its quantity to the balance quantity and its value difference to the balance value. Quantities are rounded to the report precision at each addition; the value is accumulated unrounded.

**Formula**

bal_qty = sum(actual_qty); bal_value = sum(stock_value_difference)

**Evidence** [batch_wise_balance_history.py L238–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L238-L269) `get_item_warehouse_batch_map`

---

<a id="e-stk-rpt-1-072"></a>

### E-STK-RPT-1-072 · Pooled batches are valued at the warehouse valuation rate

`calculation` · trigger `called-by:get_item_warehouse_batch_map` · applies to Batch-Wise Balance History, Item, Stock Ledger Entry · confidence high

For items whose batches share one valuation pool, the summed batch value is replaced by balance quantity times the warehouse valuation rate. The rate is the `valuation_rate` of the latest non-cancelled ledger row of that item and warehouse (by posting date-time, then creation) at or before the cut-off, which is `to_datetime` if given, else 23:59:59.999999 of To Date. A missing rate counts as zero.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` takes part in deciding which items are pooled.

**Formula**

balance value = balance quantity * latest valuation rate of the item in the warehouse

**Evidence** [batch_wise_balance_history.py L272–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L272-L286) `set_pooled_batch_values`; [batch_wise_balance_history.py L289–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L289-L315) `get_last_valuation_rates`

**Tests cited** `TestBatchWiseBalanceHistory.test_pooled_batches_use_warehouse_rate`

---

<a id="e-stk-rpt-1-073"></a>

### E-STK-RPT-1-073 · Which items have pooled batch valuation

`calculation` · trigger `called-by:set_pooled_batch_values` · applies to Batch-Wise Balance History, Item · confidence high

A serial-tracked item (`has_serial_no`) is pooled exactly when `use_serial_no_wise_valuation` is off. Any other item is pooled only when the Stock Settings flag `do_not_use_batchwise_valuation` is on and the item's valuation method is Moving Average. The method is the item's own `valuation_method`. When the item has none and a company is given, the company's `valuation_method` is used without any further fallback, so an empty company value does not count as Moving Average. Only when no company is given is the Stock Settings method used, with FIFO as the last fallback.

**Evidence** [batch_wise_balance_history.py L318–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L318-L325) `is_pooled`; [batch_wise_balance_history.py L273–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L273-L274) `set_pooled_batch_values`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`

**Tests cited** `TestBatchWiseBalanceHistory.test_serial_no_valuation_decides_batch_value`

---

<a id="e-stk-rpt-1-074"></a>

### E-STK-RPT-1-074 · Stock Reconciliation reuses batch history to list batches

`integration` · trigger `called-by:get_itemwise_batch` · applies to Stock Reconciliation, Batch-Wise Balance History · confidence high

Stock Reconciliation obtains a warehouse's batch balances by running this report with From Date and To Date both equal to the posting date, the company, the item code when known, and `to_datetime` set from date and time when a posting time is given. It groups the result rows by item and warehouse and takes the batch, balance quantity, valuation rate, item name and UOM from them.

**Porting notes**

- The caller reads report rows by column position, so the column order is an interface.

**Evidence** [stock_reconciliation.py L1819–1849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1819-L1849) `get_itemwise_batch`; [batch_wise_balance_history.py L21–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L21-L23) `execute`

---

<a id="e-stk-rpt-1-075"></a>

### E-STK-RPT-1-075 · BOM Search finds parents containing all chosen items

`report` · trigger `report:BOM Search` · applies to BOM Search, BOM, Product Bundle · confidence high

BOM Search collects the component items of every Product Bundle and BOM, using Product Bundle Item and BOM Item rows, plus BOM Explosion Item rows when `search_sub_assemblies` is set. A parent is listed only when every non-empty item filter value is among its collected components. With no item filter every collected parent is listed. Each result shows the parent name and whether it is a BOM or a Product Bundle.

**Edge cases**

- Every filter value other than `search_sub_assemblies` that is not empty is treated as a required component.
- The result rows are not sorted by the report.

**Evidence** [bom_search.py L11–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/bom_search/bom_search.py#L11-L47) `execute`

**Tests cited** `TestBomSearch.test_bom_found_by_contained_item`, `TestBomSearch.test_search_sub_assemblies_finds_top_level_bom`

---

<a id="e-stk-rpt-1-076"></a>

### E-STK-RPT-1-076 · Which BOMs and bundles BOM Search may show

`permission` · trigger `called-by:execute` · applies to BOM Search, BOM, Product Bundle · confidence high

Only submitted BOMs (`docstatus` 1) are searched; whether a BOM is active or default does not matter. Product Bundles are not filtered by status. When company restrictions on the Item master apply to the user, bundles are limited to those whose `new_item_code` is an allowed item; BOMs get no such restriction here.

**Evidence** [bom_search.py L50–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/bom_search/bom_search.py#L50-L62) `get_parent_filters`

**Tests cited** `TestBomSearch.test_only_submitted_boms_are_returned`, `TestBomSearch.test_non_submittable_product_bundle_is_returned`

---

<a id="e-stk-rpt-1-077"></a>

### E-STK-RPT-1-077 · COGS account and date range

`validation` · trigger `report:COGS By Item Group` · applies to COGS By Item Group, Company · confidence high

The report takes the cost of goods sold account from the selected Company's `default_expense_account`, then requires both From Date and To Date with From Date not later than To Date. It returns an item group column and a COGS debit currency column.

**Refused when**

- Either date missing: the user is told both dates are mandatory.
- From Date after To Date: the user is told From Date must be before To Date.

**Evidence** [cogs_by_item_group.py L34–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.py#L34-L55) `execute`; [utils.py L23–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L23-L32) `validate_mandatory_date_range`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-stk-rpt-1-078"></a>

### E-STK-RPT-1-078 · Vouchers considered for COGS come from the general ledger

`report` · trigger `called-by:get_data` · applies to COGS By Item Group, GL Entry · confidence high

The voucher list comes from GL Entry rows of the company for the COGS account (with its child accounts) up to To Date, excluding cancelled rows, limited by the user's record permissions and, with no finance book chosen, to rows without a finance book. Opening-entry handling follows the Accounts Settings option `ignore_is_opening_check_for_reporting`. Rows posted before From Date are then discarded.

**Settings**

- Accounts Settings `ignore_is_opening_check_for_reporting`: when off, entries marked as opening are fetched regardless of To Date.

**Edge cases**

- If the company has no default expense account, the account condition is not added and vouchers of all accounts are collected.
- With the opening-entry check in force, a row marked as opening is fetched even when it is dated after To Date, and it is kept because only rows before From Date are discarded.

**Open questions**

- How row matching against an empty account behaves when the company has no default expense account.

**Evidence** [cogs_by_item_group.py L78–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.py#L78-L87) `get_filtered_entries`; [general_ledger.py L245–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L245-L251) `get_conditions`; [general_ledger.py L312–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L312-L325) `get_conditions`; [general_ledger.py L343–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L343-L354) `get_conditions`; [general_ledger.py L213–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L213-L216) `get_gl_entries`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-079"></a>

### E-STK-RPT-1-079 · Stock value differences of the COGS vouchers

`calculation` · trigger `called-by:get_data` · applies to COGS By Item Group, Stock Ledger Entry · confidence high

For those vouchers the report reads non-cancelled Stock Ledger Entry rows, through a permission-aware query, with item, value difference, voucher and voucher row. It keeps only rows booked to the COGS account, then tags each with its item's `item_group`.

**Edge cases**

- The stock ledger rows are selected by voucher number and cancellation flag only; the date range, company and voucher type are not applied again, so rows of another document with the same number would be read too.

**Evidence** [cogs_by_item_group.py L90–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.py#L90-L101) `get_stock_value_difference_list`; [cogs_by_item_group.py L211–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.py#L211-L223) `assign_item_groups_to_svd_list`

---

<a id="e-stk-rpt-1-080"></a>

### E-STK-RPT-1-080 · A ledger row counts as COGS only if its voucher booked it to the account

`calculation` · trigger `called-by:get_stock_value_difference_list` · applies to COGS By Item Group, Stock Reconciliation · confidence high

A Stock Reconciliation row counts only when the reconciliation's header `expense_account` is the COGS account. A row of a voucher type with item-level expense accounts counts only when its own item row (`voucher_detail_no`) has that `expense_account`. Rows of all other voucher types always count.

**Evidence** [cogs_by_item_group.py L104–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.py#L104-L111) `is_booked_to_account`; [cogs_by_item_group.py L133–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.py#L133-L144) `get_reconciliations_booked_to_account`; [cogs_by_item_group.py L114–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.py#L114-L130) `get_rows_booked_to_account`

**Tests cited** `TestCogsByItemGroup.test_rows_booked_to_another_account_are_not_cogs`, `TestCogsByItemGroup.test_reconciliation_booked_to_cogs_is_counted`

---

<a id="e-stk-rpt-1-082"></a>

### E-STK-RPT-1-082 · Item group tree levels for COGS

`calculation` · trigger `called-by:get_data` · applies to COGS By Item Group, Item Group · confidence high

All Item Groups are ordered by their tree left value and given a depth: walking in that order, a group whose right value exceeds its left value by more than 1 has descendants and increases the depth for what follows, and the depth drops again once a left value passes that group's right value. Every group starts with own value and aggregated value 0.

**Evidence** [cogs_by_item_group.py L147–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.py#L147-L169) `get_leveled_dict`; [cogs_by_item_group.py L226–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.py#L226-L228) `get_item_groups_dict`; [cogs_by_item_group.py L231–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.py#L231-L233) `update_leveled_dict`

---

<a id="e-stk-rpt-1-083"></a>

### E-STK-RPT-1-083 · Own COGS value per item group

`calculation` · trigger `called-by:get_data` · applies to COGS By Item Group · confidence high

Each counted ledger row adds the negated `stock_value_difference` to the own value of its item's group, so stock issues increase COGS and returns reduce it.

**Edge cases**

- The code assumes every item's group exists in the tree; a row without one would fail.

**Formula**

self_value(group) = -sum(stock_value_difference)

**Evidence** [cogs_by_item_group.py L172–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.py#L172-L176) `assign_self_values`

---

<a id="e-stk-rpt-1-084"></a>

### E-STK-RPT-1-084 · COGS roll-up to parent item groups

`calculation` · trigger `called-by:get_data` · applies to COGS By Item Group, Item Group · confidence medium

Aggregated values are built by walking the groups from last to first, excluding the root, with a stack of running sums. At the same depth as the previous group, the group's own value is added to the top sum and its aggregate is its own value. When the depth increases, a new sum holding its own value is pushed. When the depth decreases, its own value is added to the top sum and that sum is its aggregate. Sums are never popped. The root aggregate is the total of all sums plus the root's own value.

**Edge cases**

- Because sums are never popped and only the top sum is read, a parent other than the root can miss the values of earlier-processed sibling subtrees that are held lower in the stack. For example, when a parent has two child groups that each have their own children, the parent's total omits one child subtree.

**Open questions**

- The root total is correct, but intermediate totals on uneven trees look wrong; a re-implementation should confirm whether to reproduce this or to sum true subtrees.

**Evidence** [cogs_by_item_group.py L179–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.py#L179-L201) `assign_agg_values`

---

<a id="e-stk-rpt-1-085"></a>

### E-STK-RPT-1-085 · COGS report rows

`report` · trigger `report:COGS By Item Group` · applies to COGS By Item Group · confidence high

In tree order, groups whose aggregated value is exactly 0 are omitted. Each remaining group is a row with its aggregate, indented by depth, its name in bold when it is a group. When a group's own value is above 0 and below its aggregate, an extra non-bold row with the own value follows, indented one level deeper.

**Evidence** [cogs_by_item_group.py L58–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.py#L58-L75) `get_data`; [cogs_by_item_group.py L204–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/cogs_by_item_group/cogs_by_item_group.py#L204-L208) `get_row`

---

<a id="e-stk-rpt-1-086"></a>

### E-STK-RPT-1-086 · Delayed Item Report date check and output

`report` · trigger `report:Delayed Item Report` · applies to Delayed Item Report · confidence high

The report refuses a From Date after the To Date and then lists late deliveries per item line. It shows the source document (of the Based On type), customer, shipping address, expected delivery date, actual delivery date (the posting date), item code and name, quantity, rate, amount, delayed days, sales order and customer PO number. When nothing is late it returns no rows.

**Refused when**

- From Date after To Date: the user is told From Date must be before To Date.

**Evidence** [delayed_item_report.py L13–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_item_report/delayed_item_report.py#L13-L18) `execute`; [delayed_item_report.py L22–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_item_report/delayed_item_report.py#L22-L26) `DelayedItemReport.__init__`; [delayed_item_report.py L121–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_item_report/delayed_item_report.py#L121-L178) `DelayedItemReport.get_columns`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-087"></a>

### E-STK-RPT-1-087 · Delivery lines examined for delay

`report` · trigger `called-by:DelayedItemReport.run` · applies to Delayed Item Report, Delayed Order Report, Delivery Note, Sales Invoice · confidence high

Lines are taken from submitted (`docstatus` 1), non-return documents of the Based On type whose posting date is between From Date and To Date inclusive and whose line names a sales order (`sales_order` on Sales Invoice lines, `against_sales_order` on Delivery Note lines). For Sales Invoice, only invoices that update stock (`update_stock` 1) and are not POS invoices (`is_pos` 0) count.

**Evidence** [delayed_item_report.py L28–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_item_report/delayed_item_report.py#L28-L65) `DelayedItemReport.get_data`

**Tests cited** `TestDelayedItemReport.test_returns_are_not_listed_as_deliveries`

---

<a id="e-stk-rpt-1-088"></a>

### E-STK-RPT-1-088 · Delayed delivery optional filters

`report` · trigger `called-by:DelayedItemReport.get_data` · applies to Delayed Item Report, Delayed Order Report · confidence high

An item group or customer group filter includes the chosen group and all its descendants. Sales order, customer and company filters match exactly. No permission or company restriction beyond these filters is added by the query.

**Evidence** [delayed_item_report.py L67–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_item_report/delayed_item_report.py#L67-L82) `DelayedItemReport.get_data`; [delayed_item_report.py L181–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_item_report/delayed_item_report.py#L181-L182) `get_group_and_descendants`

**Tests cited** `TestDelayedItemReport.test_group_filters_include_child_groups`

---

<a id="e-stk-rpt-1-089"></a>

### E-STK-RPT-1-089 · Delayed days per delivery line

`calculation` · trigger `called-by:DelayedItemReport.get_data` · applies to Delayed Item Report, Sales Order · confidence high

For line-level delay, each delivery line's expected date is the `delivery_date` of the Sales Order Item it references (`so_detail` under its sales order). Delayed days are the delivery document's `posting_date` minus that date, and only lines with more than 0 delayed days are kept. When no date is found, because no order item matches or its `delivery_date` is blank, the date helper uses the current date as the expected date.

**Edge cases**

- A line without an expected date therefore has delayed days of posting date minus today, so it is dropped unless the delivery is dated after today; its expected date stays empty in the row.

**Formula**

delayed_days = posting_date - (delivery_date, or today when empty)

**Evidence** [delayed_item_report.py L95–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_item_report/delayed_item_report.py#L95-L119) `DelayedItemReport.filter_transactions_data`; [delayed_item_report.py L82–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_item_report/delayed_item_report.py#L82-L88) `DelayedItemReport.get_data`; [data.py L340–342](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L340-L342) `date_diff`; [data.py L345–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L345-L347) `days_diff`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Tests cited** `TestDelayedItemReport.test_deliveries_on_time_are_not_listed`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-stk-rpt-1-090"></a>

### E-STK-RPT-1-090 · Delayed Order Report measures delay against the order delivery date

`calculation` · trigger `report:Delayed Order Report` · applies to Delayed Order Report, Sales Order · confidence high

The order report refuses a From Date after the To Date, then reuses the delayed delivery line selection in consolidated mode. The expected date of every line is the `delivery_date` of the Sales Order header, not of the order line, and lines with delayed days of 0 or less are dropped. A line whose order header gives no `delivery_date` is measured against the current date, because the date helper reads an empty date as today.

**Refused when**

- From Date after To Date: the user is told From Date must be before To Date.

**Evidence** [delayed_order_report.py L13–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_order_report/delayed_order_report.py#L13-L25) `execute`; [delayed_item_report.py L90–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_item_report/delayed_item_report.py#L90-L117) `DelayedItemReport.filter_transactions_data`; [delayed_item_report.py L82–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_item_report/delayed_item_report.py#L82-L88) `DelayedItemReport.get_data`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [data.py L345–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L345-L347) `days_diff`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

---

<a id="e-stk-rpt-1-091"></a>

### E-STK-RPT-1-091 · One row per sales order showing its last late delivery

`report` · trigger `called-by:DelayedOrderReport.run` · applies to Delayed Order Report · confidence high

From the late lines, those with quantity 0 or less are ignored. For each sales order the line with the latest posting date is kept, the first one found winning a tie. The row's amount is replaced with the Sales Order's `grand_total`.

**Evidence** [delayed_order_report.py L27–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_order_report/delayed_order_report.py#L27-L50) `DelayedOrderReport.get_data`

**Tests cited** `TestDelayedOrderReport.test_partly_delivered_order_shows_its_last_delivery`

---

<a id="e-stk-rpt-1-092"></a>

### E-STK-RPT-1-092 · Delayed Order Report columns

`report` · trigger `report:Delayed Order Report` · applies to Delayed Order Report · confidence high

Each row shows the delivering document, customer, shipping address, expected delivery date, actual delivery date (posting date), the order amount (`grand_total`), delayed days, sales order and customer PO number.

**Evidence** [delayed_order_report.py L52–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delayed_order_report/delayed_order_report.py#L52-L99) `DelayedOrderReport.get_columns`

---

<a id="e-stk-rpt-1-093"></a>

### E-STK-RPT-1-093 · Delivery Note Trends filter defaults and validation

`validation` · trigger `report:Delivery Note Trends` · applies to Delivery Note Trends · confidence high

The report defaults a missing fiscal year to the one containing today and a missing company to the user's default company. It then requires Fiscal Year, Based On, Period and Company, requires the fiscal year to exist, forbids Group By equal to Based On, and rejects a `period_based_on` value other than `bill_date` or `posting_date`.

**Refused when**

- A mandatory filter among Fiscal Year, Based On, Period or Company is missing.
- The chosen fiscal year does not exist.
- Based On and Group By are the same.
- The period basis is neither posting date nor billing date.

**Edge cases**

- The Top Customers dashboard chart runs this report with Period Yearly and Based On Customer.

**Evidence** [delivery_note_trends.py L10–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delivery_note_trends/delivery_note_trends.py#L10-L19) `execute`; [trends.py L62–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L62-L83) `validate_filters`

---

<a id="e-stk-rpt-1-094"></a>

### E-STK-RPT-1-094 · Delivery Note Trends record selection

`report` · trigger `report:Delivery Note Trends` · applies to Delivery Note Trends, Delivery Note · confidence high

The trend totals use submitted Delivery Notes (`docstatus` 1) of the company with `posting_date` inside the fiscal year's start and end dates, further limited to documents the user's record permissions allow and to the chosen item codes. Returns are not excluded. When Based On is Project, only documents with a non-empty `project` are counted.

**Evidence** [trends.py L105–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L105-L126) `get_conditions`; [trends.py L129–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L129-L141) `get_base_query`; [trends.py L94–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L94-L102) `get_trans_date`; [trends.py L248–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L248-L252) `get_permission_condition`; [trends.py L149–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L149-L152) `get_data`; [delivery_note_trends.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delivery_note_trends/delivery_note_trends.py#L14-L15) `execute`

**Tests cited** `TestDeliveryNoteTrends.test_item_filter_restricts_rows`, `TestDeliveryNoteTrends.test_delivery_qty_in_trend`

---

<a id="e-stk-rpt-1-095"></a>

### E-STK-RPT-1-095 · Delivery Note Trends period buckets and measures

`calculation` · trigger `report:Delivery Note Trends` · applies to Delivery Note Trends · confidence high

The fiscal year is split into consecutive periods of 1, 3, 6 or 12 months for Monthly, Quarterly, Half-Yearly or Yearly, the last period being cut at the year end. Each period has a quantity column summing `stock_qty` and an amount column summing `base_net_amount`, the company currency net amount; empty periods stay blank. A total quantity and total amount over the whole selection follow. Yearly has one bucket labelled with the fiscal year. A monthly column is labelled with the month abbreviation, a quarterly or half-yearly column with the first and last month abbreviations.

**Evidence** [trends.py L340–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L340-L360) `get_period_date_ranges`; [trends.py L294–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L294-L308) `period_wise_columns_query`; [trends.py L329–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L329-L336) `get_period_wise_terms`; [delivery_note_trends.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delivery_note_trends/delivery_note_trends.py#L14-L15) `execute`; [trends.py L311–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L311-L326) `get_period_wise_columns`; [trends.py L283–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L283-L284) `get_mon`

**Tests cited** `TestDeliveryNoteTrends.test_monthly_period_buckets`, `TestDeliveryNoteTrends.test_quarterly_period_buckets`

---

<a id="e-stk-rpt-1-096"></a>

### E-STK-RPT-1-096 · Delivery Note Trends grouping keys

`report` · trigger `report:Delivery Note Trends` · applies to Delivery Note Trends · confidence high

Based On Item groups by item code and shows the Item master's name. Item Group, Customer Group and Territory group by the value on the line or document. Customer groups by the document's customer and shows the name and territory from the Customer master. Project uses the document's `project` field. Every variant also carries and groups by the company's `default_currency`.

**Evidence** [trends.py L437–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L437-L449) `based_wise_columns_query`; [trends.py L494–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L494-L532) `based_wise_columns_query`; [trends.py L619–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L619-L621) `based_wise_columns_query`; [trends.py L639–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L639-L651) `based_wise_columns_query`; [trends.py L461–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L461-L462) `based_wise_columns_query`; [trends.py L553–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L553-L554) `based_wise_columns_query`; [trends.py L616–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L616-L617) `based_wise_columns_query`; [delivery_note_trends.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delivery_note_trends/delivery_note_trends.py#L14-L15) `execute`

**Tests cited** `TestDeliveryNoteTrends.test_based_on_customer`, `TestDeliveryNoteTrends.test_based_on_territory`

---

<a id="e-stk-rpt-1-097"></a>

### E-STK-RPT-1-097 · Delivery Note Trends group-by breakdown and total row

`calculation` · trigger `report:Delivery Note Trends` · applies to Delivery Note Trends · confidence high

Without Group By, one row per Based On value is followed by a total row summing every quantity and amount column (blank counted as 0), with the company currency in the currency column. With Group By (Item or Customer here), each Based On row is followed by one detail row per distinct Group By value with its own period figures, and a Group By column separates them. The total row is computed from the Based On rows only. In a detail row the Based On cells are left blank and the currency is repeated.

**Edge cases**

- The total row is appended even when no delivery matches, so the result then consists of a total row of zeros and is never empty.

**Porting notes**

- The breakdown issues separate queries for every Based On row and every Group By value.

**Evidence** [trends.py L162–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L162-L201) `get_data`; [trends.py L204–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L204-L245) `get_data`; [trends.py L255–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L255-L280) `calculate_total_row`; [trends.py L31–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L31-L44) `get_columns`; [delivery_note_trends.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delivery_note_trends/delivery_note_trends.py#L14-L15) `execute`

**Tests cited** `TestDeliveryNoteTrends.test_group_by_item_under_customer`, `TestDeliveryNoteTrends.test_item_filter_narrows_total`

---

<a id="e-stk-rpt-1-098"></a>

### E-STK-RPT-1-098 · Batch-Wise Balance History preconditions and size guard

`validation` · trigger `report:Batch-Wise Balance History` · applies to Batch-Wise Balance History, Stock Ledger Entry · confidence high

Before building the Batch-Wise Balance History report, the server takes the database estimate of the number of Stock Ledger Entry rows. When that estimate is strictly greater than 100000 (`SLE_COUNT_LIMIT`), at least one of the filters `item_code`, `warehouse` or `warehouse_type` must have a value. In every case both `from_date` and `to_date` must be present, and `from_date` may not be later than `to_date`; equal dates are accepted. Stock Reconciliation also runs this entry point, and the same checks apply to that call.

**Conditions**

- The size guard applies only when the estimated row count exceeds `SLE_COUNT_LIMIT`.

**Refused when**

- The estimated ledger size exceeds the limit and no item, warehouse or warehouse type is given: the user is told to select one of them.
- `from_date` or `to_date` is missing: the user is told both dates are mandatory.
- `from_date` is later than `to_date`: the user is told From Date must be before To Date.

**Edge cases**

- A ledger estimated at exactly 100000 rows or fewer may be reported without any item or warehouse filter.
- The guard uses an estimate, so near the limit its outcome may differ from an exact count.
- A missing filter set is treated as an empty one.

**Evidence** [batch_wise_balance_history.py L18–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/batch_wise_balance_history/batch_wise_balance_history.py#L18-L37) `execute`; [utils.py L23–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L23-L32) `validate_mandatory_date_range`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [stock_reconciliation.py L1819–1835](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1819-L1835) `get_itemwise_batch`

---

<a id="e-stk-rpt-1-099"></a>

### E-STK-RPT-1-099 · Stock ledger fields read by the FIFO comparison

`report` · trigger `report:FIFO Queue vs Qty After Transaction Comparison` · applies to FIFO Queue vs Qty After Transaction Comparison, Stock Ledger Entry · confidence high

The FIFO comparison reads, for each Stock Ledger Entry, its identity, item, warehouse, posting date and time, creation time, voucher, quantity change (`actual_qty`), running balance (`qty_after_transaction`), stored FIFO queue (`stock_queue`), batch and serial references, company, `stock_value` and `valuation_rate`. Entries are ordered by `posting_datetime` and then `creation`.

**Evidence** [fifo_queue_vs_qty_after_transaction_comparison.py L17–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/fifo_queue_vs_qty_after_transaction_comparison/fifo_queue_vs_qty_after_transaction_comparison.py#L17-L35) `<module>`; [fifo_queue_vs_qty_after_transaction_comparison.py L77–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/fifo_queue_vs_qty_after_transaction_comparison/fifo_queue_vs_qty_after_transaction_comparison.py#L77-L82) `get_stock_ledger_entries`

---

<a id="e-stk-rpt-1-100"></a>

### E-STK-RPT-1-100 · Delivery Note Trends chart

`report` · trigger `report:Delivery Note Trends` · applies to Delivery Note Trends · confidence high

With no rows there is no chart. With Group By, only rows having a value in the first column are used, which drops the detail rows. Rows are sorted by total amount, highest first, and cut to the first 10; the total row is skipped only after that cut. The bar chart plots the first column against total delivered amount in the company currency.

**Edge cases**

- Because the total row is included in the sort and cut, it usually takes one of the 10 places, leaving at most nine bars.
- With Group By, any Based On row whose first column is empty is left out together with the detail rows.
- When no delivery matches, the report still holds its zero total row, so a chart is returned with no bars rather than no chart.

**Evidence** [delivery_note_trends.py L22–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/delivery_note_trends/delivery_note_trends.py#L22-L57) `get_chart_data`

---

<a id="e-stk-rpt-1-101"></a>

### E-STK-RPT-1-101 · FIFO comparison required filters

`validation` · trigger `report:FIFO Queue vs Qty After Transaction Comparison` · applies to FIFO Queue vs Qty After Transaction Comparison · confidence high

The report refuses a From Date after the To Date and then requires at least one of the warehouse, item code or item group filters.

**Refused when**

- From Date after To Date: the user is told From Date must be before To Date.
- None of warehouse, item code or item group given: the user is told one of them is required.

**Evidence** [fifo_queue_vs_qty_after_transaction_comparison.py L38–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/fifo_queue_vs_qty_after_transaction_comparison/fifo_queue_vs_qty_after_transaction_comparison.py#L38-L49) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [fifo_queue_vs_qty_after_transaction_comparison.py L45–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/fifo_queue_vs_qty_after_transaction_comparison/fifo_queue_vs_qty_after_transaction_comparison.py#L45-L49) `get_data`

---

<a id="e-stk-rpt-1-102"></a>

### E-STK-RPT-1-102 · FIFO comparison ledger selection

`report` · trigger `called-by:get_data` · applies to FIFO Queue vs Qty After Transaction Comparison, Stock Ledger Entry · confidence high

Non-cancelled ledger entries are read for the chosen warehouse and its descendants, and for the chosen item or, only when no item is given, all items of the item group and its descendants. Posting date filters may bound both ends or either one. Entries are ordered by `posting_datetime`, then creation.

**Edge cases**

- No company filter is applied.
- An item group that contains no item gives an empty item list, so no entry matches.

**Evidence** [fifo_queue_vs_qty_after_transaction_comparison.py L52–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/fifo_queue_vs_qty_after_transaction_comparison/fifo_queue_vs_qty_after_transaction_comparison.py#L52-L82) `get_stock_ledger_entries`

**Tests cited** `TestFifoQueueVsQtyAfterTransactionComparison.test_from_date_applies_with_to_date`

---

<a id="e-stk-rpt-1-103"></a>

### E-STK-RPT-1-103 · Which ledger entries should carry a FIFO queue

`calculation` · trigger `called-by:find_first_bad_queue` · applies to FIFO Queue vs Qty After Transaction Comparison, Item, Batch · confidence high

An entry is checked when the valuation method is not Moving Average and the item is serial-tracked with serial-number-wise valuation off. Otherwise it is checked only if the method is not Moving Average and the entry has no bundle, no serial number text and is not of a batch with `use_batchwise_valuation`.

**Evidence** [fifo_queue_vs_qty_after_transaction_comparison.py L118–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/fifo_queue_vs_qty_after_transaction_comparison/fifo_queue_vs_qty_after_transaction_comparison.py#L118-L122) `keeps_fifo_queue`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`; [stock_ledger_invariant_check.py L114–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L114-L120) `maintains_fifo_queue`

**Tests cited** `TestFifoQueueVsQtyAfterTransactionComparison.test_serial_item_valued_by_fifo_is_checked`, `TestFifoQueueVsQtyAfterTransactionComparison.test_items_without_a_queue_are_not_flagged`

---

<a id="e-stk-rpt-1-104"></a>

### E-STK-RPT-1-104 · FIFO queue totals and differences

`calculation` · trigger `called-by:find_first_bad_queue` · applies to FIFO Queue vs Qty After Transaction Comparison · confidence high

The stored `stock_queue` is read as a list of quantity and rate pairs (an empty value means an empty list). Queue quantity is the sum of quantities and queue value the sum of quantity times rate. The quantity difference is `qty_after_transaction` minus queue quantity, and the value difference is `stock_value` minus queue value.

**Formula**

fifo_qty_diff = qty_after_transaction - sum(qty); fifo_value_diff = stock_value - sum(qty * rate)

**Evidence** [fifo_queue_vs_qty_after_transaction_comparison.py L125–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/fifo_queue_vs_qty_after_transaction_comparison/fifo_queue_vs_qty_after_transaction_comparison.py#L125-L133) `set_queue_totals`

---

<a id="e-stk-rpt-1-105"></a>

### E-STK-RPT-1-105 · First inconsistent FIFO queue per item and warehouse

`report` · trigger `called-by:get_data` · applies to FIFO Queue vs Qty After Transaction Comparison · confidence high

Entries are examined per item and warehouse in order. The valuation method is looked up per item and company, and each batch entry is tagged with the batch's `use_batchwise_valuation`. The first checked entry whose quantity difference exceeds 0.001 or value difference exceeds 0.1 in absolute value is reported, preceded by the immediately previous entry when there is one, and followed by a blank row. Later entries of that pair are not examined, and consistent pairs produce nothing.

**Edge cases**

- The previous entry shown may be one that was itself not checked.

**Evidence** [fifo_queue_vs_qty_after_transaction_comparison.py L85–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/fifo_queue_vs_qty_after_transaction_comparison/fifo_queue_vs_qty_after_transaction_comparison.py#L85-L115) `find_first_bad_queue`

---

<a id="e-stk-rpt-1-106"></a>

### E-STK-RPT-1-106 · Incorrect balance report grouping and ledger selection

`report` · trigger `report:Incorrect Balance Qty After Transaction` · applies to Incorrect Balance Qty After Transaction, Stock Ledger Entry · confidence high

Non-cancelled ledger entries are read, filtered by warehouse, item and company when given and ordered by posting date, posting time and creation, then grouped by item and warehouse. No date filter exists, so the whole history is checked. Columns show the entry, date, voucher, item, warehouse, expected and actual balance quantity and the difference.

**Evidence** [incorrect_balance_qty_after_transaction.py L9–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_balance_qty_after_transaction/incorrect_balance_qty_after_transaction.py#L9-L25) `execute`; [incorrect_balance_qty_after_transaction.py L78–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_balance_qty_after_transaction/incorrect_balance_qty_after_transaction.py#L78-L105) `get_stock_ledger_entries`; [incorrect_balance_qty_after_transaction.py L108–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_balance_qty_after_transaction/incorrect_balance_qty_after_transaction.py#L108-L159) `get_columns`; [incorrect_balance_qty_after_transaction.py L16–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_balance_qty_after_transaction/incorrect_balance_qty_after_transaction.py#L16-L25) `get_data`

---

<a id="e-stk-rpt-1-107"></a>

### E-STK-RPT-1-107 · Precision and output of the balance check

`calculation` · trigger `called-by:get_data` · applies to Incorrect Balance Qty After Transaction · confidence high

Comparisons use the default `float_precision`, or 2 when it is unset or zero. At most one row is reported per item and warehouse, each followed by a blank separator row.

**Settings**

- Default `float_precision` sets the comparison precision; the fallback is 2.

**Evidence** [incorrect_balance_qty_after_transaction.py L28–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_balance_qty_after_transaction/incorrect_balance_qty_after_transaction.py#L28-L38) `validate_data`

**Tests cited** `TestIncorrectBalanceQtyAfterTransaction.test_difference_below_half_a_unit_is_flagged`, `TestIncorrectBalanceQtyAfterTransaction.test_balance_rounded_like_the_ledger_is_not_flagged_without_precision`

---

<a id="e-stk-rpt-1-108"></a>

### E-STK-RPT-1-108 · Reconciled quantities used by the balance check

`report` · trigger `called-by:validate_data` · applies to Incorrect Balance Qty After Transaction, Stock Reconciliation · confidence high

For ledger entries from a Stock Reconciliation that reference a row, the report loads the `qty` of each referenced Stock Reconciliation Item.

**Evidence** [incorrect_balance_qty_after_transaction.py L41–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_balance_qty_after_transaction/incorrect_balance_qty_after_transaction.py#L41-L58) `get_reconciled_qty`

---

<a id="e-stk-rpt-1-109"></a>

### E-STK-RPT-1-109 · First balance quantity break per item and warehouse

`calculation` · trigger `called-by:validate_data` · applies to Incorrect Balance Qty After Transaction · confidence high

A running expected quantity adds each entry's `actual_qty`. A Stock Reconciliation entry without a batch and not flagged `is_adjustment_entry` instead resets it to the entry's `qty_after_transaction`; if such an entry has zero `actual_qty` and its reconciliation row is known, it resets to the row's quantity. The first entry where the rounded difference between expected and recorded balance is non-zero is returned, with the expected quantity written to `expected_balance_qty` and the absolute difference to `differnce`.

**Formula**

difference = abs(round(expected - qty_after_transaction, precision))

**Evidence** [incorrect_balance_qty_after_transaction.py L61–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_balance_qty_after_transaction/incorrect_balance_qty_after_transaction.py#L61-L75) `get_incorrect_data`; [incorrect_balance_qty_after_transaction.py L71–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_balance_qty_after_transaction/incorrect_balance_qty_after_transaction.py#L71-L75) `get_incorrect_data`

**Tests cited** `TestIncorrectBalanceQtyAfterTransaction.test_reconciliation_entry_is_checked_against_its_reconciled_qty`

---

<a id="e-stk-rpt-1-110"></a>

### E-STK-RPT-1-110 · Incorrect bundle report result

`report` · trigger `report:Incorrect Serial and Batch Bundle` · applies to Incorrect Serial and Batch Bundle, Serial and Batch Bundle · confidence high

The report lists submitted bundles that no ledger entry references, followed by cancelled bundles still referenced by a live ledger entry. Columns are bundle, voucher type, voucher number, voucher row and the cancelled flag. Item code and warehouse filters are matched exactly against the bundle.

**Evidence** [incorrect_serial_and_batch_bundle.py L10–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_and_batch_bundle/incorrect_serial_and_batch_bundle.py#L10-L23) `execute`; [incorrect_serial_and_batch_bundle.py L26–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_and_batch_bundle/incorrect_serial_and_batch_bundle.py#L26-L65) `get_columns`; [incorrect_serial_and_batch_bundle.py L103–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_and_batch_bundle/incorrect_serial_and_batch_bundle.py#L103-L104) `get_unlinked_serial_batch_bundles`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-111"></a>

### E-STK-RPT-1-111 · Submitted bundles without any ledger entry

`validation` · trigger `report:Incorrect Serial and Batch Bundle` · applies to Serial and Batch Bundle, Stock Ledger Entry, POS Invoice · confidence high

A bundle is reported as unlinked when it is submitted (`docstatus` 1), not cancelled, and no Stock Ledger Entry, cancelled or not, references it. Bundles of Installation Note, Job Card, Maintenance Schedule and Pick List are ignored, as are bundles of a submitted POS Invoice, whose stock is not yet posted. Every report filter that is passed in is also applied as an exact match on the field of that name on the bundle; with no filters, no such restriction applies.

**Evidence** [incorrect_serial_and_batch_bundle.py L68–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_and_batch_bundle/incorrect_serial_and_batch_bundle.py#L68-L108) `get_unlinked_serial_batch_bundles`

---

<a id="e-stk-rpt-1-112"></a>

### E-STK-RPT-1-112 · Cancelled bundles still used by live ledger entries

`validation` · trigger `report:Incorrect Serial and Batch Bundle` · applies to Serial and Batch Bundle, Stock Ledger Entry · confidence high

A bundle is reported when it is cancelled (`docstatus` 2 and `is_cancelled` 1) and a non-cancelled Stock Ledger Entry references it. Every report filter that is passed in is also applied as an exact match on the field of that name on the bundle; with no filters, no such restriction applies. A bundle referenced by several such entries appears once per entry.

**Evidence** [incorrect_serial_and_batch_bundle.py L111–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_and_batch_bundle/incorrect_serial_and_batch_bundle.py#L111-L140) `get_linked_cancelled_sabb`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-stk-rpt-1-113"></a>

### E-STK-RPT-1-113 · Repair of selected bundle entries

`state` · trigger `api:erpnext.stock.report.incorrect_serial_and_batch_bundle.incorrect_serial_and_batch_bundle.fix_sabb_entries` · applies to Serial and Batch Bundle · confidence high

The repair method accepts POST calls only, requires write permission on Serial and Batch Bundle and on each selected bundle, and accepts the rows as a list or JSON text. A submitted, uncancelled bundle with no live ledger entry is set to cancelled, unless it belongs to a submitted POS Invoice. A cancelled bundle with a live ledger entry is set back to submitted. Any other bundle, including a draft, is left unchanged. A message then says the selected entries were fixed.

**Refused when**

- The call is refused when the user lacks write permission on the document type or on a selected bundle.

**Edge cases**

- The voucher types that the report ignores are not re-checked here.
- The closing message reports success even if no bundle needed a change.

**Evidence** [incorrect_serial_and_batch_bundle.py L143–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_and_batch_bundle/incorrect_serial_and_batch_bundle.py#L143-L163) `fix_sabb_entries`; [incorrect_serial_and_batch_bundle.py L166–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_and_batch_bundle/incorrect_serial_and_batch_bundle.py#L166-L170) `is_pending_pos_invoice_bundle`

**Tests cited** `TestIncorrectSerialAndBatchBundle.test_fix_leaves_draft_bundles_alone`

---

<a id="e-stk-rpt-1-114"></a>

### E-STK-RPT-1-114 · Bundle status is written directly

`state` · trigger `called-by:fix_sabb_entries` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

The repair writes `docstatus` and `is_cancelled` (1 only for status 2) straight to the bundle and the same `docstatus` to each of its entry rows. No save, submit or cancel processing of the bundle is run, and no ledger entry is created or changed.

**Porting notes**

- The write bypasses the framework's submit and cancel process; a port needs an explicit administrative repair operation.

**Evidence** [incorrect_serial_and_batch_bundle.py L173–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_and_batch_bundle/incorrect_serial_and_batch_bundle.py#L173-L176) `set_bundle_docstatus`

---

<a id="e-stk-rpt-1-115"></a>

### E-STK-RPT-1-115 · Incorrect Serial No Valuation run

`report` · trigger `report:Incorrect Serial No Valuation` · applies to Incorrect Serial No Valuation · confidence high

The report refuses a From Date after the To Date, loads serial-bearing ledger entries and their bundle details, rebuilds a movement history per serial number and lists the serial numbers whose history is inconsistent. Columns are company, entry, posting date and time, voucher, item, warehouse, serial number, quantity and valuation rate.

**Refused when**

- From Date after To Date: the user is told From Date must be before To Date.

**Evidence** [incorrect_serial_no_valuation.py L14–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_no_valuation/incorrect_serial_no_valuation.py#L14-L28) `execute`; [incorrect_serial_no_valuation.py L158–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_no_valuation/incorrect_serial_no_valuation.py#L158-L218) `get_columns`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [incorrect_serial_no_valuation.py L22–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_no_valuation/incorrect_serial_no_valuation.py#L22-L28) `get_data`

---

<a id="e-stk-rpt-1-116"></a>

### E-STK-RPT-1-116 · Serial ledger entries examined

`report` · trigger `called-by:get_data` · applies to Incorrect Serial No Valuation, Stock Ledger Entry · confidence high

The report reads non-cancelled entries that have serial number text or a bundle, dated on or before To Date and ordered by posting date, time and creation. Each entry's rate is `stock_value_difference` divided by `actual_qty`. No company or lower date limit is applied, so history before From Date is included.

**Edge cases**

- The rate is computed by a division inside the database query, so an entry whose `actual_qty` is zero has no usable rate.

**Evidence** [incorrect_serial_no_valuation.py L111–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_no_valuation/incorrect_serial_no_valuation.py#L111-L144) `get_stock_ledger_entries`

**Tests cited** `TestIncorrectSerialNoValuation.test_pre_period_receipt_is_included_when_validating_issue`

---

<a id="e-stk-rpt-1-117"></a>

### E-STK-RPT-1-117 · Items limited to those moved in the period

`report` · trigger `called-by:get_stock_ledger_entries` · applies to Incorrect Serial No Valuation · confidence high

A selected item code is used as is. Without one, and when both dates are given, only items with a serial-bearing, non-cancelled entry dated between From Date and To Date are examined.

**Evidence** [incorrect_serial_no_valuation.py L130–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_no_valuation/incorrect_serial_no_valuation.py#L130-L133) `get_stock_ledger_entries`; [incorrect_serial_no_valuation.py L147–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_no_valuation/incorrect_serial_no_valuation.py#L147-L155) `get_items_moved_in_period`

---

<a id="e-stk-rpt-1-118"></a>

### E-STK-RPT-1-118 · Bundle entries supplying serial numbers

`report` · trigger `called-by:get_data` · applies to Incorrect Serial No Valuation, Serial and Batch Bundle · confidence high

For the entries' bundles, the report loads each Serial and Batch Entry that has a serial number, with its quantity and `incoming_rate`, grouped by bundle.

**Evidence** [incorrect_serial_no_valuation.py L31–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_no_valuation/incorrect_serial_no_valuation.py#L31-L43) `get_bundles`

---

<a id="e-stk-rpt-1-119"></a>

### E-STK-RPT-1-119 · Signed per-serial movement history

`calculation` · trigger `called-by:get_data` · applies to Incorrect Serial No Valuation · confidence high

Each entry is expanded to one movement per serial number. For a bundled entry, the quantity is the bundle entry's quantity and the value is its `incoming_rate`, negated when the quantity is not above 0. For an entry with serial number text, each number moves +1 when `actual_qty` is above 0 and -1 otherwise, with the entry's rate, negated for outward movements. Entries with neither are skipped.

**Edge cases**

- An entry with serial number text and a zero `actual_qty` is treated as outward; its rate, which comes from a division by that zero quantity, is then negated, which would fail if the database returns an empty value.

**Formula**

movement value = rate * sign(quantity)

**Evidence** [incorrect_serial_no_valuation.py L46–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_no_valuation/incorrect_serial_no_valuation.py#L46-L68) `prepare_serial_nos`; [incorrect_serial_no_valuation.py L124–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_no_valuation/incorrect_serial_no_valuation.py#L124-L124) `get_stock_ledger_entries`

---

<a id="e-stk-rpt-1-120"></a>

### E-STK-RPT-1-120 · Serial number flagged as incorrectly valued

`validation` · trigger `called-by:get_incorrect_serial_nos` · applies to Incorrect Serial No Valuation, Serial No · confidence high

Running quantity and running value are accumulated over all movements of a serial number. It is flagged if, after any movement dated on or after From Date (any movement when there is no From Date), the running quantity is 0 while the value is not 0, or the running quantity is below 0. The comparisons are exact, without rounding.

**Evidence** [incorrect_serial_no_valuation.py L96–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_no_valuation/incorrect_serial_no_valuation.py#L96-L108) `check_incorrect_serial_data`

**Tests cited** `TestIncorrectSerialNoValuation.test_period_discrepancy_uses_opening_balance_without_showing_history`

---

<a id="e-stk-rpt-1-121"></a>

### E-STK-RPT-1-121 · Listing and totals of flagged serial numbers

`report` · trigger `called-by:get_data` · applies to Incorrect Serial No Valuation · confidence high

For each flagged serial number, its movements dated on or after From Date are listed, or all its movements when no From Date is given. Its full-history quantity and value are added to an overall balance row. A serial total row and blank separator follow unless both its total quantity and value are exactly 0. The overall balance row is always appended last, even when nothing is flagged.

**Evidence** [incorrect_serial_no_valuation.py L71–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_no_valuation/incorrect_serial_no_valuation.py#L71-L93) `get_incorrect_serial_nos`

**Audit** round 3 (after the re-read): incomplete, then corrected

---
