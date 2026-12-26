---
title: "E-STK-RPT-2: rules 001 to 120"
description: "Rule catalogue for Stock reports (part 2), part 1 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 3 for [Stock reports (part 2)](/kb/inventory/e-stk-rpt-2/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rpt-2-001"></a>

### E-STK-RPT-2-001 · Stock Ageing filters and defaults

`defaulting` · trigger `client` · applies to Stock Ageing · confidence high

Company is mandatory and defaults to the user's default company. The As On Date (`to_date`) is mandatory and defaults to today. The Ageing Range (`range`) is free text with the default 30, 60, 90. Show Warehouse-wise Stock and Ignore Closing Balance are off by default. Warehouse Type, item and brand are optional.

**Evidence** [stock_ageing.js L6–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.js#L6-L20) `<module>`; [stock_ageing.js L56–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.js#L56-L73) `<module>`; [stock_ageing.js L44–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.js#L44-L55) `<module>`

---

<a id="e-stk-rpt-2-002"></a>

### E-STK-RPT-2-002 · Stock Ageing warehouse picker

`defaulting` · trigger `client` · applies to Stock Ageing, Warehouse · confidence high

The warehouse picker offers warehouses narrowed by the chosen warehouse type and company, each only when it has a value.

**Evidence** [stock_ageing.js L21–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.js#L21-L43) `<module>`

---

<a id="e-stk-rpt-2-003"></a>

### E-STK-RPT-2-003 · Stock Analytics filters and defaults

`defaulting` · trigger `client` · applies to Stock Analytics · confidence high

Company, Value Or Qty (`value_quantity`), From Date, To Date and Range are mandatory. Value Or Qty defaults to Value, Range to Monthly (choices Weekly, Monthly, Quarterly, Yearly), company to the user's default, and the dates to the global `year_start_date` and `year_end_date`. The item picker offers only stock items (`is_stock_item` 1) and the warehouse picker only warehouses of the chosen company.

**Evidence** [stock_analytics.js L6–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.js#L6-L59) `<module>`; [stock_analytics.js L60–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.js#L60-L86) `<module>`

---

<a id="e-stk-rpt-2-004"></a>

### E-STK-RPT-2-004 · Stock Analytics chart row selection

`report` · trigger `client` · applies to Stock Analytics · confidence high

The table has row check boxes, and after it is drawn the check box of the first row is clicked. Ticking or unticking a row removes the chart series with that row name if present, otherwise adds a series built from the row's values from the eighth table column onward. The chart is then updated and redrawn after short delays.

**Porting notes**

- The positions of the name and value columns are assumed by fixed column index.

**Evidence** [stock_analytics.js L88–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.js#L88-L139) `<module>`

---

<a id="e-stk-rpt-2-005"></a>

### E-STK-RPT-2-005 · Stock and Account Value Comparison filters

`defaulting` · trigger `client` · applies to Stock and Account Value Comparison · confidence high

Company is mandatory and defaults to the user's default. As On Date (`as_on_date`) is mandatory and defaults to today, and From Date is optional. The account picker offers only accounts with `account_type` Stock of the chosen company. Rows can be ticked.

**Evidence** [stock_and_account_value_comparison.js L5–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.js#L5-L47) `<module>`

---

<a id="e-stk-rpt-2-006"></a>

### E-STK-RPT-2-006 · Creating stock and GL reposting entries from the value comparison

`integration` · trigger `client` · applies to Stock and Account Value Comparison, Repost Item Valuation · confidence high

The Repost Stock &amp; GL Entries button takes the ticked rows, asks for confirmation that reposting changes stock account, stock expense and Stock Balance values, and then calls `create_reposting_entries` with the rows and the company filter.

**Evidence** [stock_and_account_value_comparison.js L49–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.js#L49-L76) `<module>`

---

<a id="e-stk-rpt-2-007"></a>

### E-STK-RPT-2-007 · GL-only reposting is offered to Accounts Managers

`permission` · trigger `client` · applies to Stock and Account Value Comparison · confidence high

The Repost GL Entries button is shown only to users with the Accounts Manager role. It calls `create_gl_reposting_entries` with the ticked rows and company, without a confirmation step.

**Evidence** [stock_and_account_value_comparison.js L78–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.js#L78-L95) `<module>`

---

<a id="e-stk-rpt-2-008"></a>

### E-STK-RPT-2-008 · Value comparison actions need ticked rows

`validation` · trigger `client` · applies to Stock and Account Value Comparison · confidence high

Both reposting buttons of the value comparison refuse to continue when no row is ticked.

**Refused when**

- No row is ticked: the user is asked to select rows.

**Evidence** [stock_and_account_value_comparison.js L99–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.js#L99-L108) `<module>`

---

<a id="e-stk-rpt-2-009"></a>

### E-STK-RPT-2-009 · Stock Balance date and company defaults

`defaulting` · trigger `client` · applies to Stock Balance · confidence high

Company defaults to the default company and is not mandatory in the form. From Date and To Date are mandatory; From Date defaults to one month before today and To Date to today.

**Evidence** [stock_balance.js L6–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.js#L6-L29) `<module>`

---

<a id="e-stk-rpt-2-010"></a>

### E-STK-RPT-2-010 · Stock Balance item and warehouse pickers

`defaulting` · trigger `client` · applies to Stock Balance, Item, Warehouse · confidence high

Items and warehouses are multi-select. The item picker searches up to 10 stock items (`is_stock_item` 1) within the chosen item group. The warehouse picker is narrowed by warehouse type and company when set.

**Evidence** [stock_balance.js L37–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.js#L37-L91) `<module>`

---

<a id="e-stk-rpt-2-011"></a>

### E-STK-RPT-2-011 · Stock Balance option switches

`defaulting` · trigger `client` · applies to Stock Balance · confidence high

Valuation Field Type offers Currency and Float and defaults to Currency. Include Zero Stock Items (`include_zero_stock_items`) is on by default. Show Alternate UOM Balance, Ignore Closing Balance and Show Dimension Wise Stock are off by default, and Show Variant Attributes and Show Stock Ageing Data start unticked. Warehouse Type and Include UOM are optional.

**Evidence** [stock_balance.js L92–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.js#L92-L146) `<module>`

---

<a id="e-stk-rpt-2-012"></a>

### E-STK-RPT-2-012 · Stock Balance highlighting and jump to ledger

`report` · trigger `client` · applies to Stock Balance, Stock Ledger · confidence high

A positive outgoing quantity (`out_qty`) is shown in red and a positive incoming quantity (`in_qty`) in green. A button opens the Stock Ledger report with the same filter values.

**Evidence** [stock_balance.js L149–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.js#L149-L167) `<module>`

---

<a id="e-stk-rpt-2-013"></a>

### E-STK-RPT-2-013 · Inventory dimension filters on Stock Balance and Stock Ledger

`automation` · trigger `client` · applies to Stock Balance, Stock Ledger, Inventory Dimension · confidence high

Both reports ask the server for the inventory dimensions and add a multi-select filter for each one that has no filter yet (inserted at position 8 in Stock Balance and 10 in Stock Ledger); an existing filter with the same field name is turned into a multi-select. In Stock Balance an added filter shows only when `show_dimension_wise_stock` is ticked.

**Evidence** [stock_balance.js L169–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.js#L169-L169) `<module>`; [stock_ledger.js L172–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.js#L172-L172) `<module>`; [utils.js L358–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L358-L392) `<module>`

---

<a id="e-stk-rpt-2-014"></a>

### E-STK-RPT-2-014 · Stock Ledger filters and defaults

`defaulting` · trigger `client` · applies to Stock Ledger · confidence high

Company, From Date and To Date are mandatory; company defaults to the user's default, From Date to one month before today and To Date to today. Valuation Field Type offers Currency and Float, default Currency. Enable Serial / Batch Bundle (`segregate_serial_batch_bundle`) is off by default.

**Evidence** [stock_ledger.js L6–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.js#L6-L27) `<module>`; [stock_ledger.js L116–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.js#L116-L129) `<module>`

---

<a id="e-stk-rpt-2-015"></a>

### E-STK-RPT-2-015 · Stock Ledger multi-select pickers

`defaulting` · trigger `client` · applies to Stock Ledger, Warehouse, Item, Brand · confidence high

Warehouses, items and brands are multi-select. The warehouse choices are limited to the chosen company and follow the system link result limit (10 when unset). The item picker searches up to 10 items with no extra filter.

**Evidence** [stock_ledger.js L28–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.js#L28-L69) `<module>`; [stock_ledger.js L90–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.js#L90-L98) `<module>`; [utils.js L541–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L541-L544) `<module>`

---

<a id="e-stk-rpt-2-016"></a>

### E-STK-RPT-2-016 · Choosing a batch switches on bundle segregation

`defaulting` · trigger `client` · applies to Stock Ledger, Batch · confidence high

When the batch filter is set, `segregate_serial_batch_bundle` is turned on; when the batch filter is cleared it is turned off, overriding any earlier manual choice.

**Evidence** [stock_ledger.js L76–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.js#L76-L89) `<module>`

---

<a id="e-stk-rpt-2-017"></a>

### E-STK-RPT-2-017 · Stock Ledger highlighting and valuation explanation link

`report` · trigger `client` · applies to Stock Ledger · confidence high

Negative outgoing quantities are red and positive incoming quantities green. On rows that carry a ledger entry, the rate cell (`in_out_rate` for outgoing rows, `incoming_rate` otherwise) gets an icon link to the valuation rate breakdown page with the item, warehouse and entry.

**Evidence** [stock_ledger.js L131–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.js#L131-L143) `<module>`; [stock_ledger.js L153–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.js#L153-L170) `<module>`

---

<a id="e-stk-rpt-2-018"></a>

### E-STK-RPT-2-018 · Stock Ledger jump to Stock Balance

`report` · trigger `client` · applies to Stock Ledger, Stock Balance · confidence high

A button opens the Stock Balance report with the current filter values.

**Evidence** [stock_ledger.js L145–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.js#L145-L150) `<module>`

---

<a id="e-stk-rpt-2-019"></a>

### E-STK-RPT-2-019 · Filters of the cancelled voucher ledger report

`defaulting` · trigger `client` · applies to Stock Ledger Entries of Cancelled Vouchers · confidence high

Company is mandatory and defaults to the user's default. From Date, To Date, voucher type (submittable document types only, `is_submittable` 1), item and warehouse are optional. Rows can be ticked.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.js L6–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.js#L6-L51) `<module>`

---

<a id="e-stk-rpt-2-020"></a>

### E-STK-RPT-2-020 · Cancelling ledger entries left by cancelled vouchers

`integration` · trigger `client` · applies to Stock Ledger Entries of Cancelled Vouchers, Stock Ledger Entry, Serial and Batch Bundle · confidence high

The button Cancel Stock Ledger Entries works on ticked rows. It first asks the user to confirm, warning that the selected vouchers lose their ledger rows and serial and batch bundles by cancellation and that a repost will follow. On confirmation the browser calls `fix_uncancelled_entries`, passing the rows, and then reloads the report.

**Refused when**

- No row is ticked: the user is asked to select at least one.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.js L53–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.js#L53-L79) `<module>`

---

<a id="e-stk-rpt-2-021"></a>

### E-STK-RPT-2-021 · Invariant check filters

`defaulting` · trigger `client` · applies to Stock Ledger Invariant Check · confidence high

The report takes one item (stock items only) and one warehouse, both declared with a `mandatory` property, plus Show Incorrect Entries (`show_incorrect_entries`), off by default. Rows can be ticked.

**Open questions**

- The form property used is `mandatory`, not the usual required flag, so whether the form enforces it is decided by the framework.

**Evidence** [stock_ledger_invariant_check.js L14–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.js#L14-L55) `<module>`

---

<a id="e-stk-rpt-2-022"></a>

### E-STK-RPT-2-022 · Highlighting of differences in the invariant check and variance reports

`report` · trigger `client` · applies to Stock Ledger Invariant Check, Stock Ledger Variance · confidence high

A cell in one of the difference columns (`difference_in_qty`, `fifo_qty_diff`, `fifo_value_diff`, `fifo_valuation_diff`, `valuation_diff`, `fifo_difference_diff`, `diff_value_diff`) is red when its absolute value is greater than 0.001.

**Evidence** [stock_ledger_invariant_check.js L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.js#L4-L12) `<module>`; [stock_ledger_invariant_check.js L43–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.js#L43-L49) `<module>`; [stock_ledger_variance.js L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.js#L4-L12) `<module>`; [stock_ledger_variance.js L75–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.js#L75-L83) `<module>`

---

<a id="e-stk-rpt-2-023"></a>

### E-STK-RPT-2-023 · Single-row repost from the invariant check

`integration` · trigger `client` · applies to Stock Ledger Invariant Check, Repost Item Valuation · confidence high

The Create Reposting Entry button accepts exactly one ticked row. After confirmation it calls `create_reposting_entries` with that row and the item and warehouse filter values.

**Refused when**

- No row is ticked: the user is asked to select a row.
- More than one row is ticked: the user is told to select only one.

**Evidence** [stock_ledger_invariant_check.js L57–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.js#L57-L89) `<module>`

---

<a id="e-stk-rpt-2-024"></a>

### E-STK-RPT-2-024 · Stock Ledger Variance filters

`defaulting` · trigger `client` · applies to Stock Ledger Variance · confidence high

Company is mandatory with the user's default. The item picker offers stock items without serial numbers (`has_serial_no` 0); the warehouse picker offers enabled non-group warehouses. Difference In (`difference_in`) offers Quantity (value Qty), Value and Valuation, and Include Disabled is a check box.

**Evidence** [stock_ledger_variance.js L15–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.js#L15-L73) `<module>`

---

<a id="e-stk-rpt-2-025"></a>

### E-STK-RPT-2-025 · Multi-row repost from the variance report

`integration` · trigger `client` · applies to Stock Ledger Variance, Repost Item Valuation · confidence high

The Create Reposting Entries button needs ticked rows. After confirmation it calls the invariant check's `create_reposting_entries` with the rows only, without item or warehouse arguments.

**Refused when**

- No row is ticked: the user is asked to select rows.

**Evidence** [stock_ledger_variance.js L85–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.js#L85-L119) `<module>`

---

<a id="e-stk-rpt-2-026"></a>

### E-STK-RPT-2-026 · Stock Projected Qty filters

`defaulting` · trigger `client` · applies to Stock Projected Qty · confidence high

No filter is mandatory. Company defaults to the user's default and limits the warehouse picker. The item picker uses the standard item search; item group, brand and Include UOM are free link filters.

**Evidence** [stock_projected_qty.js L5–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.js#L5-L55) `<module>`

---

<a id="e-stk-rpt-2-027"></a>

### E-STK-RPT-2-027 · Stock versus batch quantity filters and highlighting

`report` · trigger `client` · applies to Stock Qty vs Batch Qty · confidence high

The item picker offers batch-tracked items (`has_batch_no`), and the batch picker offers enabled batches (`disabled` 0) of the chosen item. A difference other than zero, positive or negative, is shown in red, and rows can be ticked.

**Evidence** [stock_qty_vs_batch_qty.js L5–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_batch_qty/stock_qty_vs_batch_qty.js#L5-L28) `<module>`; [stock_qty_vs_batch_qty.js L57–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_batch_qty/stock_qty_vs_batch_qty.js#L57-L72) `<module>`

---

<a id="e-stk-rpt-2-028"></a>

### E-STK-RPT-2-028 · Updating batch quantities from the comparison

`integration` · trigger `client` · applies to Stock Qty vs Batch Qty, Batch · confidence high

Users with write permission on Batch get an Update Batch Qty button. It takes the ticked rows whose difference is not zero and calls `update_batch_qty` with them, refreshing the report on success. If there are none it only shows a message.

**Refused when**

- No ticked row has a difference: the user is asked to select one.

**Evidence** [stock_qty_vs_batch_qty.js L30–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_batch_qty/stock_qty_vs_batch_qty.js#L30-L55) `<module>`

---

<a id="e-stk-rpt-2-029"></a>

### E-STK-RPT-2-029 · Serial count comparison filters and highlighting

`report` · trigger `client` · applies to Stock Qty vs Serial No Count · confidence high

Company and warehouse are mandatory; company defaults to the user's default and the warehouse picker is limited to it. Show Disabled Items (`show_disabled_items`) is a check box. A non-zero difference is red.

**Evidence** [stock_qty_vs_serial_no_count.js L29–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.js#L29-L68) `<module>`

---

<a id="e-stk-rpt-2-030"></a>

### E-STK-RPT-2-030 · Synchronising serial numbers to the stock ledger

`integration` · trigger `client` · applies to Stock Qty vs Serial No Count, Serial No · confidence high

The Sync Serial No Status button requires a warehouse to be chosen. After the user confirms that warehouse and status of the counted serial numbers will be set to match the stock ledger, it calls `sync_serial_no_status` for that warehouse.

**Refused when**

- No warehouse is chosen: the user is asked to select one and nothing happens.

**Evidence** [stock_qty_vs_serial_no_count.js L4–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.js#L4-L27) `<module>`

---

<a id="e-stk-rpt-2-031"></a>

### E-STK-RPT-2-031 · Stock Valuation Comparison filters

`defaulting` · trigger `client` · applies to Stock Valuation Comparison · confidence high

Company is mandatory with the user's default; From and To Date are optional. Items are limited to stock items and warehouses to the company. Show defaults to First Difference per Item-Warehouse (other choices All Differences, All Entries). Ignore Differences Below (`tolerance`) defaults to 0.01, and `show_adjusted_differences` is off. Rows can be ticked.

**Evidence** [stock_valuation_comparison.js L14–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.js#L14-L91) `<module>`

---

<a id="e-stk-rpt-2-032"></a>

### E-STK-RPT-2-032 · Valuation comparison highlighting and fix buttons

`report` · trigger `client` · applies to Stock Valuation Comparison · confidence high

A non-zero value in `qty_difference`, `stock_value_difference_difference`, `valuation_rate_difference` or `stock_value_difference_in_balance` is shown in red. Two buttons, Repost and Adjustment Entry, are grouped under Fix Differences.

**Evidence** [stock_valuation_comparison.js L6–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.js#L6-L11) `<module>`; [stock_valuation_comparison.js L93–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.js#L93-L107) `<module>`

---

<a id="e-stk-rpt-2-033"></a>

### E-STK-RPT-2-033 · Which rows a fix applies to

`validation` · trigger `client` · applies to Stock Valuation Comparison · confidence high

A fix applies to the ticked rows, or to every shown row when none is ticked, and only to those flagged `has_difference`; their ledger entry names are sent. When there are none, a message is shown and nothing is called.

**Refused when**

- None of the rows has a difference: the user is told there is nothing to fix.

**Evidence** [stock_valuation_comparison.js L110–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.js#L110-L121) `<module>`

---

<a id="e-stk-rpt-2-034"></a>

### E-STK-RPT-2-034 · Repost preview and confirmation from the valuation comparison

`integration` · trigger `client` · applies to Stock Valuation Comparison, Repost Item Valuation · confidence high

Repost first calls `get_repost_preview`. Item-warehouses with a `pending_repost` or a `blocked_reason` are listed and left out. If none remains only that list is shown. Otherwise the list to repost with its start date is shown, with a warning naming any past fiscal years whose closing balances may change, and on confirmation `make_repost_entries` is called with the same entries.

**Evidence** [stock_valuation_comparison.js L134–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.js#L134-L190) `<module>`

---

<a id="e-stk-rpt-2-035"></a>

### E-STK-RPT-2-035 · Result of queuing reposts

`report` · trigger `client` · applies to Stock Valuation Comparison · confidence high

After reposting is requested, created repost records are listed with links and failures with reasons; the indicator is orange when any failed and green otherwise. The report is then refreshed.

**Evidence** [stock_valuation_comparison.js L192–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.js#L192-L212) `<module>`

---

<a id="e-stk-rpt-2-036"></a>

### E-STK-RPT-2-036 · Adjustment Entry dialog

`defaulting` · trigger `client` · applies to Stock Valuation Comparison, Stock Reconciliation · confidence high

The dialog asks for an adjustment date (mandatory, default today), time (mandatory, default 00:00:00) and an optional difference account limited to non-group accounts of the company, described as defaulting to the company's Stock Adjustment Account. It warns that stock is corrected on that date without reposting, earlier reports keep old values, and no stock transaction can later be posted before it for these items. It then calls `make_adjustment_entry`.

**Evidence** [stock_valuation_comparison.js L214–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.js#L214-L264) `<module>`

---

<a id="e-stk-rpt-2-037"></a>

### E-STK-RPT-2-037 · After making an Adjustment Entry

`automation` · trigger `client` · applies to Stock Valuation Comparison, Stock Reconciliation · confidence high

Item-warehouses that could not be settled are listed with reasons as needing a repost. When an entry was created, the user is taken to that Stock Reconciliation; otherwise only the message is shown.

**Evidence** [stock_valuation_comparison.js L266–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.js#L266-L283) `<module>`

---

<a id="e-stk-rpt-2-038"></a>

### E-STK-RPT-2-038 · Total Stock Summary filters

`defaulting` · trigger `client` · applies to Total Stock Summary · confidence high

Group By is mandatory with choices Warehouse (default) and Company. Company is mandatory with the user's default, and is hidden when grouping by Company.

**Open questions**

- The company filter is both required and hidden when grouping by Company; how the form treats that is decided by the framework.

**Evidence** [total_stock_summary.js L5–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/total_stock_summary/total_stock_summary.js#L5-L25) `<module>`

---

<a id="e-stk-rpt-2-039"></a>

### E-STK-RPT-2-039 · Warehouse wise Item Balance Age and Value filters

`defaulting` · trigger `client` · applies to Warehouse wise Item Balance Age and Value · confidence high

Company, From Date and To Date are mandatory, defaulting to the user's company, one month before today and today. Items are multi-select, searched up to 10 at a time among stock items of the chosen item group. Warehouses are multi-select within the company. Filter Total Zero Qty (`filter_total_zero_qty`) is on by default.

**Evidence** [warehouse_wise_item_balance_age_and_value.js L6–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.js#L6-L37) `<module>`; [warehouse_wise_item_balance_age_and_value.js L38–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.js#L38-L93) `<module>`

---

<a id="e-stk-rpt-2-040"></a>

### E-STK-RPT-2-040 · Warehouse Wise Stock Balance tree view

`report` · trigger `client` · applies to Warehouse Wise Stock Balance, Warehouse · confidence high

Company is mandatory with the user's default, and Show Disabled Warehouses is off by default. Rows form a tree keyed by `warehouse` under `parent_warehouse`, opened to depth 3.

**Evidence** [warehouse_wise_stock_balance.js L6–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.js#L6-L25) `<module>`

---

<a id="e-stk-rpt-2-041"></a>

### E-STK-RPT-2-041 · Ageing queue slot layouts

`data-model` · trigger `called-by:FIFOSlots` · applies to Stock Ageing · confidence high

A plain queue slot holds quantity at position 0, receipt date at 1 and value at 2, and the posting date used for ordering is read from the second position from the end. A batch slot has 5 entries: batch, batch-wise valuation flag, quantity, date and value.

**Evidence** [stock_ageing.py L25–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L25-L35) `<module>`

---

<a id="e-stk-rpt-2-042"></a>

### E-STK-RPT-2-042 · Ageing chart and purchase voucher constants

`report` · trigger `called-by:execute` · applies to Stock Ageing · confidence high

Average age is read from report column index 6, the ageing chart is limited to 10 items, and Purchase Receipt and Purchase Invoice are the voucher types treated as purchases.

**Evidence** [stock_ageing.py L37–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L37-L39) `<module>`

---

<a id="e-stk-rpt-2-043"></a>

### E-STK-RPT-2-043 · Invariant check ledger fields

`data-model` · trigger `called-by:get_stock_ledger_entries` · applies to Stock Ledger Invariant Check, Stock Ledger Entry · confidence high

The invariant check works from these ledger values: `posting_date`, `posting_time`, `creation`, voucher type and number, `actual_qty`, `qty_after_transaction`, incoming and outgoing rates, `stock_queue`, batch, serial and bundle, `stock_value`, `stock_value_difference`, `valuation_rate`, `voucher_detail_no` and `is_adjustment_entry`.

**Evidence** [stock_ledger_invariant_check.py L12–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L12-L32) `<module>`

---

<a id="e-stk-rpt-2-044"></a>

### E-STK-RPT-2-044 · Valuation comparison fields and display modes

`data-model` · trigger `called-by:make_comparison_row` · applies to Stock Valuation Comparison · confidence high

Four values are compared with their expected values: `qty_after_transaction` (giving `qty_difference`), `stock_value_difference`, `valuation_rate` and `stock_value` (the last giving `stock_value_difference_in_balance`). The display modes are First Difference per Item-Warehouse, All Differences and All Entries.

**Evidence** [stock_valuation_comparison.py L29–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L29-L44) `<module>`

---

<a id="e-stk-rpt-2-045"></a>

### E-STK-RPT-2-045 · Numeric noise floor and pending repost statuses

`calculation` · trigger `called-by:make_comparison_row` · applies to Stock Valuation Comparison, Repost Item Valuation · confidence high

Differences smaller than the larger of the tolerance and 1e-9 count as zero. Reposts in status Queued or In Progress count as pending.

**Evidence** [stock_valuation_comparison.py L33–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L33-L35) `<module>`; [stock_valuation_comparison.py L165–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L165-L167) `<module>`

---

<a id="e-stk-rpt-2-046"></a>

### E-STK-RPT-2-046 · Serial synchronisation chunk size and analytics opening key

`data-model` · trigger `called-by:get_last_bundle_moves` · applies to Stock Qty vs Serial No Count, Stock Analytics · confidence high

Last bundle movements of serial numbers are read in chunks of 1000. Stock Analytics keeps the balance from before the range under an internal key (`OPENING_KEY`) beside the period buckets.

**Evidence** [stock_qty_vs_serial_no_count.py L114–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L114-L114) `<module>`; [stock_qty_vs_serial_no_count.py L252–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L252-L253) `<module>`; [stock_analytics.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L20-L20) `<module>`

---

<a id="e-stk-rpt-2-047"></a>

### E-STK-RPT-2-047 · Snapshot balance item and movement fields

`data-model` · trigger `called-by:StockBalanceSnapshotReport.load_ledger` · applies to Stock Balance, Stock Ledger Entry · confidence high

The snapshot variant keeps for each item its group, stock UOM, name and serial flag, and accumulates eight movement figures: opening, incoming, outgoing and balance quantity, and the same four values. Item codes are looked up in batches of 1000, and `company` and `valuation_rate` are the details carried from a segment's last row.

**Evidence** [stock_balance_snapshot.py L22–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L22-L40) `<module>`

---

<a id="e-stk-rpt-2-048"></a>

### E-STK-RPT-2-048 · Snapshot classification of opening and replayed ledger rows

`calculation` · trigger `called-by:StockBalanceSnapshotReport.load_ledger` · applies to Stock Balance, Stock Ledger Entry · confidence high

Ledger rows are numbered by posting date-time then creation. A row is opening when its `posting_date` is before the From Date, or it belongs to a listed opening Stock Entry or opening Stock Reconciliation. A row must be replayed individually when it is a Stock Reconciliation, or has a negative `actual_qty` or `stock_value_difference` whose absolute value is below the smallest unit.

**Evidence** [stock_balance_snapshot.py L42–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L42-L65) `<module>`

---

<a id="e-stk-rpt-2-049"></a>

### E-STK-RPT-2-049 · Snapshot replay data and single-line serial reconciliations

`calculation` · trigger `called-by:StockBalanceSnapshotReport.load_ledger` · applies to Stock Balance, Stock Reconciliation · confidence high

Replayed rows are re-read with their voucher, batch, serial, bundle, balance and item details. Among them, reconciliation line references of serial-tracked items that occur exactly once are singled out.

**Evidence** [stock_balance_snapshot.py L67–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L67-L87) `<module>`

---

<a id="e-stk-rpt-2-050"></a>

### E-STK-RPT-2-050 · Snapshot segment sums between replayed rows

`calculation` · trigger `called-by:StockBalanceSnapshotReport.get_segments_sql` · applies to Stock Balance · confidence high

Non-replayed rows are summed per item, warehouse, dimension key and segment, where a segment is the run between replayed rows of that item and warehouse. Opening rows go to opening figures. Other rows count as incoming when the quantity or value is zero or more and as outgoing (shown positive) when negative, tested separately for quantity and value. Balance figures sum all rows.

**Formula**

balance qty = sum(actual_qty); balance value = sum(stock_value_difference)

**Evidence** [stock_balance_snapshot.py L99–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L99-L119) `<module>`

---

<a id="e-stk-rpt-2-051"></a>

### E-STK-RPT-2-051 · Snapshot latest valuation rate

`calculation` · trigger `called-by:StockBalanceSnapshotReport.get_latest_valuation_rates` · applies to Stock Balance · confidence high

The valuation rate of an item and warehouse is taken from the non-cancelled ledger row with `posting_date` on or before the To Date that is latest by posting date-time, then creation, then name.

**Evidence** [stock_balance_snapshot.py L89–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L89-L97) `<module>`

---

<a id="e-stk-rpt-2-052"></a>

### E-STK-RPT-2-052 · Roles of the ageing, analytics, balance and ledger reports

`permission` · trigger `report:Stock Ageing` · applies to Stock Ageing, Stock Analytics, Stock Balance, Stock Ledger, Stock Projected Qty, Total Stock Summary, Warehouse wise Item Balance Age and Value, Warehouse Wise Stock Balance · confidence high

Each of these reports lists in its definition the roles that may open it. Stock Ageing: Item Manager, Stock Manager, Stock User, Sales User, Purchase User, Maintenance User, Accounts User, Manufacturing User. Stock Analytics: Manufacturing Manager, Stock Manager, Stock User, Manufacturing User. Stock Balance: Stock User, Accounts Manager. Stock Ledger: Stock User, Accounts Manager. Stock Projected Qty: Item Manager, Stock Manager, Stock User, Sales User, Purchase User, Maintenance User, Accounts User, Manufacturing User. Total Stock Summary: Stock User, Manufacturing User, Manufacturing Manager, Stock Manager. Warehouse wise Item Balance Age and Value: Accounts Manager, Stock User, Stock Manager, Sales User. Warehouse Wise Stock Balance: Stock User, Accounts Manager.

**Evidence** [stock_ageing.json L19–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.json#L19-L44) `<module>`; [stock_analytics.json L20–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.json#L20-L33) `<module>`; [stock_balance.json L27–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.json#L27-L34) `<module>`; [stock_ledger.json L20–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.json#L20-L27) `<module>`; [stock_projected_qty.json L19–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.json#L19-L44) `<module>`; [total_stock_summary.json L19–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/total_stock_summary/total_stock_summary.json#L19-L32) `<module>`; [warehouse_wise_item_balance_age_and_value.json L19–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.json#L19-L32) `<module>`; [warehouse_wise_stock_balance.json L23–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.json#L23-L30) `<module>`; [stock_ageing.js L4–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.js#L4-L5) `<module>`

---

<a id="e-stk-rpt-2-053"></a>

### E-STK-RPT-2-053 · Roles of the comparison and repair reports

`permission` · trigger `report:Stock and Account Value Comparison` · applies to Stock and Account Value Comparison, Stock Ledger Entries of Cancelled Vouchers, Stock Ledger Invariant Check, Stock Ledger Variance, Stock Qty vs Batch Qty, Stock Qty vs Serial No Count, Stock Valuation Comparison · confidence high

Each of these reports lists in its definition the roles that may open it. Stock and Account Value Comparison: Stock User, Accounts Manager. Stock Ledger Entries of Cancelled Vouchers: Stock Manager, System Manager. Stock Ledger Invariant Check: System Manager. Stock Ledger Variance: no roles listed. Stock Qty vs Batch Qty: Item Manager. Stock Qty vs Serial No Count: Stock Manager, Stock User. Stock Valuation Comparison: Stock Manager, Accounts Manager.

**Evidence** [stock_and_account_value_comparison.json L21–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.json#L21-L28) `<module>`; [stock_ledger_entries_of_cancelled_vouchers.json L23–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.json#L23-L30) `<module>`; [stock_ledger_invariant_check.json L22–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.json#L22-L26) `<module>`; [stock_ledger_variance.json L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.json#L22-L22) `<module>`; [stock_qty_vs_batch_qty.json L23–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_batch_qty/stock_qty_vs_batch_qty.json#L23-L27) `<module>`; [stock_qty_vs_serial_no_count.json L20–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.json#L20-L27) `<module>`; [stock_valuation_comparison.json L22–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.json#L22-L29) `<module>`; [stock_and_account_value_comparison.js L4–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.js#L4-L5) `<module>`

---

<a id="e-stk-rpt-2-054"></a>

### E-STK-RPT-2-054 · Reports with a total row and background preparation

`report` · trigger `report:Stock Balance` · applies to Stock Analytics, Stock and Account Value Comparison, Stock Balance, Stock Projected Qty, Warehouse wise Item Balance Age and Value · confidence high

The definitions of Stock Analytics, Stock and Account Value Comparison, Stock Balance, Stock Projected Qty and Warehouse wise Item Balance Age and Value switch on an added total row (`add_total_row`). Stock Balance is also marked as a prepared report (`prepared_report`), run in the background, with its `snapshot_report` option off.

**Evidence** [stock_analytics.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.json#L2-L2) `<module>`; [stock_and_account_value_comparison.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.json#L2-L2) `<module>`; [stock_balance.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.json#L2-L2) `<module>`; [stock_projected_qty.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.json#L2-L2) `<module>`; [warehouse_wise_item_balance_age_and_value.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.json#L2-L2) `<module>`; [stock_balance.json L14–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.json#L14-L22) `<module>`; [stock_balance.js L4–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.js#L4-L5) `<module>`

---

<a id="e-stk-rpt-2-055"></a>

### E-STK-RPT-2-055 · Stock Ageing report run

`report` · trigger `report:Stock Ageing` · applies to Stock Ageing · confidence high

The report reads the To Date and the age ranges, builds the columns, computes the age slots of every item from the ledger, formats one row per item and adds a chart.

**Evidence** [stock_ageing.py L42–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L42-L52) `execute`

---

<a id="e-stk-rpt-2-056"></a>

### E-STK-RPT-2-056 · Age range parsing and default

`defaulting` · trigger `called-by:execute` · applies to Stock Ageing · confidence high

The range text is split on commas; only parts made of digits are kept and they are sorted numerically. An empty or missing range means 30, 60, 90. Non-numeric and negative parts are silently dropped.

**Evidence** [stock_ageing.py L55–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L55-L57) `get_age_ranges`

---

<a id="e-stk-rpt-2-057"></a>

### E-STK-RPT-2-057 · Which items appear in Stock Ageing

`report` · trigger `called-by:execute` · applies to Stock Ageing · confidence high

An item is left out when its total quantity rounded to the system float precision (`float_precision`) is zero, or when none of its slots has a posting date. Negative totals are kept. Remaining slots are ordered by posting date, oldest first; for batch items each batch slot is reduced to quantity, date and value.

**Settings**

- System Settings `float_precision` controls the rounding.

**Evidence** [stock_ageing.py L60–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L60-L81) `get_float_precision`; [stock_ageing.py L84–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L84-L103) `normalize_fifo_queue`; [stock_ageing.py L64–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L64-L81) `format_report_data`; [stock_ageing.py L89–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L89-L96) `get_report_fifo_queue`; [stock_ageing.py L99–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L99-L103) `get_batch_report_slot`

---

<a id="e-stk-rpt-2-058"></a>

### E-STK-RPT-2-058 · Stock Ageing row figures

`calculation` · trigger `called-by:format_report_data` · applies to Stock Ageing · confidence high

A row holds item code, name, description, group and brand, the warehouse when `show_warehouse_wise_stock` is set, the rounded total quantity, average age, the quantity and value per age bucket, the age in days of the first (oldest) and last (newest) slot counted to the To Date, and the stock UOM.

**Evidence** [stock_ageing.py L106–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L106-L125) `get_report_row`

---

<a id="e-stk-rpt-2-059"></a>

### E-STK-RPT-2-059 · Average age of stock

`calculation` · trigger `called-by:get_report_row` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

Average age is the quantity-weighted mean of days between each slot's date and the To Date, rounded to 2 decimals. A serial number slot (first element not a number) weighs 1. When the weights sum to zero the average is 0.

**Formula**

average age = sum(age days * qty) / sum(qty)

**Evidence** [stock_ageing.py L128–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L128-L142) `get_average_age`; [stock_ageing.py L285–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L285-L286) `is_qty_slot`; [stock_ageing.py L138–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L138-L142) `get_slot_qty`

---

<a id="e-stk-rpt-2-060"></a>

### E-STK-RPT-2-060 · Ageing buckets for quantity and value

`calculation` · trigger `called-by:get_report_row` · applies to Stock Ageing · confidence high

A slot goes into the first age range whose limit is greater than or equal to its age in days, otherwise into the last open bucket. Its quantity (1 for serialised items) and value are added to the bucket, rounding each running sum to the float precision. When a bucket's quantity is zero and its value is near zero at 2 decimals, the value is set to 0.

**Evidence** [stock_ageing.py L145–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L145-L157) `get_range_age`; [stock_ageing.py L160–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L160-L177) `get_age_bucket_index`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`; [stock_ageing.py L170–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L170-L177) `add_to_range_bucket`

---

<a id="e-stk-rpt-2-061"></a>

### E-STK-RPT-2-061 · Stock Ageing columns and range labels

`report` · trigger `called-by:execute` · applies to Stock Ageing · confidence high

Columns are item, name, description, group, brand, warehouse (only with `show_warehouse_wise_stock`), available quantity, average age, an Age and a Value column per bucket, earliest age, latest age and UOM. Buckets are labelled from 0 to the first limit, then from the previous limit plus 1 to each limit, and finally from the last limit plus 1 upwards.

**Evidence** [stock_ageing.py L180–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L180-L235) `get_columns`; [stock_ageing.py L262–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L262-L278) `setup_ageing_columns`

---

<a id="e-stk-rpt-2-062"></a>

### E-STK-RPT-2-062 · Stock Ageing chart and its effect on row order

`report` · trigger `called-by:execute` · applies to Stock Ageing · confidence high

With no rows there is no chart, and in warehouse-wise mode the chart is empty. Otherwise the report rows themselves are sorted by average age, highest first, before the chart takes the first 10 items as bars. So in item-level mode the table is returned in that order.

**Evidence** [stock_ageing.py L238–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L238-L259) `get_chart_data`; [stock_ageing.py L48–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L48-L52) `execute`; [stock_ageing.py L39–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L39-L39) `<module>`

---

<a id="e-stk-rpt-2-063"></a>

### E-STK-RPT-2-063 · Ageing engine inputs and state

`data-model` · trigger `called-by:execute` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

The ageing engine takes filters, optionally a ready list of ledger entries, and an `ignore_permissions` flag (off by default). It keeps per item and warehouse details and slots, stock moved out within the current date, first receipt dates of serial numbers, batches with negative slots, and cached batch and item valuation settings.

**Evidence** [stock_ageing.py L292–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L292-L307) `FIFOSlots.__init__`

---

<a id="e-stk-rpt-2-064"></a>

### E-STK-RPT-2-064 · Ageing computation order and item-level aggregation

`calculation` · trigger `called-by:FIFOSlots.generate` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

The engine processes the ledger, then re-prices moving average items, then re-spreads batch values. Unless `show_warehouse_wise_stock` is set, the warehouses of each item are then merged into one.

**Evidence** [stock_ageing.py L309–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L309-L327) `FIFOSlots.generate`

---

<a id="e-stk-rpt-2-065"></a>

### E-STK-RPT-2-065 · Merging warehouses into one item row

`calculation` · trigger `called-by:FIFOSlots.generate` · applies to Stock Ageing · confidence high

For each item the slot lists of all its warehouses are concatenated and the balance and movement totals are added. Item details and the serial and batch flags are overwritten by each warehouse in turn, so the last one wins.

**Evidence** [stock_ageing.py L1198–1221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L1198-L1221) `FIFOSlots._aggregate_details_by_item`

---

<a id="e-stk-rpt-2-066"></a>

### E-STK-RPT-2-066 · Ageing state saved for stock closing

`integration` · trigger `called-by:StockClosingEntry.create_stock_closing_balance_entries` · applies to Stock Closing Entry, Stock Closing Balance · confidence high

Stock closing runs the engine without user permission filtering for the company up to the closing date and stores, per item and warehouse, the slots, total and balance quantity, valuation rate and batch first dates as JSON. Serial-numbered items are not stored.

**Evidence** [stock_ageing.py L329–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L329-L345) `FIFOSlots.get_closing_balance_queues`; [stock_closing_entry.py L373–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L373-L375) `StockClosingEntry.create_stock_closing_balance_entries`

---

<a id="e-stk-rpt-2-067"></a>

### E-STK-RPT-2-067 · Ageing ledger replay and Adjustment Entries

`calculation` · trigger `called-by:FIFOSlots.generate` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

Entries are replayed one at a time. Adjustment Entry resets are first turned into their net change per batch and serial number, so stock keeps its age. When no entries are passed in, the closing state is loaded and batch and valuation settings are read before a streaming cursor is opened over the ledger.

**Porting notes**

- Streaming cursors forbid other queries while rows are read.

**Evidence** [stock_ageing.py L347–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L347-L372) `FIFOSlots._process_stock_ledger_entries`; [valuation_adjustment.py L801–815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L801-L815) `AdjustmentNetting.net_by_lot`

---

<a id="e-stk-rpt-2-068"></a>

### E-STK-RPT-2-068 · Starting from a stock closing balance

`calculation` · trigger `called-by:FIFOSlots._process_stock_ledger_entries` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

Unless `ignore_closing_balance` is set, the latest submitted Completed Stock Closing Entry of the company dated on or before the To Date supplies opening slots. Serial items are skipped. If any stored state is not in the current format, the closing is abandoned and the whole ledger is replayed.

**Evidence** [stock_ageing.py L374–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L374-L397) `FIFOSlots._load_closing_balance`; [stock_closing_entry.py L87–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L87-L103) `get_completed_closing_entry`

---

<a id="e-stk-rpt-2-069"></a>

### E-STK-RPT-2-069 · Restoring a stored ageing state

`calculation` · trigger `called-by:FIFOSlots._load_closing_balance` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

A stored state restores the valuation method and rate and converts slot and batch dates to dates. Batch slots with negative quantity mark their batch and warehouse as owing stock.

**Evidence** [stock_ageing.py L399–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L399-L417) `FIFOSlots._get_item_dict_from_closing`

---

<a id="e-stk-rpt-2-070"></a>

### E-STK-RPT-2-070 · Closing balance rows read for ageing

`report` · trigger `called-by:FIFOSlots._load_closing_balance` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

Only the item and warehouse level rows of the closing are used (no batch and no inventory dimension key), joined to the filtered items and restricted by the warehouse conditions.

**Evidence** [stock_ageing.py L419–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L419-L447) `FIFOSlots._get_closing_balance_query`

---

<a id="e-stk-rpt-2-071"></a>

### E-STK-RPT-2-071 · Ledger period covered by ageing

`calculation` · trigger `called-by:FIFOSlots._get_stock_ledger_entries` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

Entries up to the end of the To Date are read. With a closing in use only entries after the end of the closing date are read, except that when serial items are in scope all entries of serial items are read.

**Evidence** [stock_ageing.py L449–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L449-L459) `FIFOSlots._get_period_condition`

---

<a id="e-stk-rpt-2-072"></a>

### E-STK-RPT-2-072 · Moving average items take the latest rate on all slots

`calculation` · trigger `called-by:FIFOSlots.generate` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

For items that are neither serial nor batch tracked and use Moving Average valuation, every slot's value becomes its quantity times the latest valuation rate.

**Formula**

slot value = slot qty * latest valuation_rate

**Evidence** [stock_ageing.py L461–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L461-L473) `FIFOSlots._recompute_moving_average_slots`

---

<a id="e-stk-rpt-2-073"></a>

### E-STK-RPT-2-073 · Batch value spread over its slots

`calculation` · trigger `called-by:FIFOSlots.generate` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

For batch items, the value of each batch-wise valued batch, and of all other batches pooled together, is redistributed over its slots in proportion to quantity. Pools with total quantity of zero or less are left as they are.

**Formula**

slot value = slot qty * pool value / pool qty

**Evidence** [stock_ageing.py L475–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L475-L496) `FIFOSlots._rebalance_batch_slots`; [stock_ageing.py L480–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L480-L496) `FIFOSlots._rebalance_batch_slot_values`

---

<a id="e-stk-rpt-2-074"></a>

### E-STK-RPT-2-074 · Processing one ledger entry for ageing

`calculation` · trigger `called-by:FIFOSlots._process_stock_ledger_entries` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

Each entry belongs to an item and warehouse queue. A positive quantity is treated as a receipt and anything else as an issue, which takes from the newest slots for LIFO items and from the oldest otherwise. Then reconciliation revaluation, balance update and serial trimming follow.

**Evidence** [stock_ageing.py L498–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L498-L515) `FIFOSlots._process_stock_ledger_entry`

---

<a id="e-stk-rpt-2-075"></a>

### E-STK-RPT-2-075 · Movement quantity of a Stock Reconciliation

`calculation` · trigger `called-by:FIFOSlots._process_stock_ledger_entry` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

For a Stock Reconciliation that is not an adjustment entry, the movement is the recorded balance minus the previous balance. Exception: a serial item reconciliation line with a single ledger entry (old style) empties the queue and receives the whole balance at the entry's valuation rate.

**Formula**

movement = qty_after_transaction - previous balance

**Evidence** [stock_ageing.py L517–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L517-L536) `FIFOSlots._set_stock_reconciliation_actual_qty`

---

<a id="e-stk-rpt-2-076"></a>

### E-STK-RPT-2-076 · Old serial reconciliation lines

`data-model` · trigger `called-by:FIFOSlots._process_stock_ledger_entries` · applies to Stock Ageing, Stock Reconciliation · confidence high

A serial item reconciliation line counts as old style when exactly one non-cancelled ledger entry carries its detail reference and the line has non-zero `qty` and `current_qty`. The search is not limited by the report's company or item filters.

**Evidence** [stock_ageing.py L1393–1425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L1393-L1425) `FIFOSlots.prepare_stock_reco_voucher_wise_count`

---

<a id="e-stk-rpt-2-077"></a>

### E-STK-RPT-2-077 · Revaluation by Stock Reconciliation

`calculation` · trigger `called-by:FIFOSlots._process_stock_ledger_entry` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

After a reconciliation of a non-serial item without batches, every slot is re-priced at the entry's valuation rate. For batch items (not adjustment entries) with a positive movement, a batch is re-priced at the reconciliation's value per unit only when its slots add up to the reconciled quantity within float precision.

**Evidence** [stock_ageing.py L538–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L538-L553) `FIFOSlots._revalue_stock_reconciliation_slots`; [stock_ageing.py L555–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L555-L570) `FIFOSlots._revalue_reconciled_batch_slots`

---

<a id="e-stk-rpt-2-078"></a>

### E-STK-RPT-2-078 · Serial and batch numbers of an entry

`calculation` · trigger `called-by:FIFOSlots._process_stock_ledger_entry` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

Numbers come from the entry's serial text and batch field; a batch carries its batch-wise flag and the absolute quantity and value. If the entry has a Serial and Batch Bundle, serial items use the bundle's serial numbers and batch-only items its batches. Serial and batch numbers are upper-cased.

**Evidence** [stock_ageing.py L572–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L572-L606) `FIFOSlots._get_serial_and_batch_nos`; [stock_ageing.py L618–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L618-L620) `FIFOSlots.uppercase_serial_nos`; [stock_ageing.py L595–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L595-L606) `FIFOSlots._get_row_batch_nos`

---

<a id="e-stk-rpt-2-079"></a>

### E-STK-RPT-2-079 · Serial queue capped at the balance

`calculation` · trigger `called-by:FIFOSlots._process_stock_ledger_entry` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

For serial items, a balance of zero or less empties the queue; a queue longer than the balance keeps only its first entries up to the balance.

**Evidence** [stock_ageing.py L608–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L608-L616) `FIFOSlots._trim_serial_fifo_queue`

---

<a id="e-stk-rpt-2-080"></a>

### E-STK-RPT-2-080 · Batch and valuation method lookups

`defaulting` · trigger `called-by:FIFOSlots._process_stock_ledger_entries` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

Whether a batch is valued batch-wise comes from its `use_batchwise_valuation`, read in advance for all batches in scope. The valuation method is the item's own, else the company's, else the Stock Settings method or FIFO; the shared default is looked up once.

**Evidence** [stock_ageing.py L622–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L622-L656) `FIFOSlots._get_batchwise_valuation`; [stock_ageing.py L658–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L658-L700) `FIFOSlots._get_item_valuation_method`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [stock_ageing.py L632–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L632-L656) `FIFOSlots._prefetch_batchwise_valuations`; [stock_ageing.py L670–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L670-L689) `FIFOSlots._prefetch_valuation_methods`; [stock_ageing.py L691–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L691-L700) `FIFOSlots._set_valuation_method`

---

<a id="e-stk-rpt-2-081"></a>

### E-STK-RPT-2-081 · Queue keys and transfer pairing window

`calculation` · trigger `called-by:FIFOSlots._process_stock_ledger_entry` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

Queues are kept per item and warehouse. Stock issued is remembered per voucher, item and warehouse so that a receipt in the same voucher can take back its original age; this memory is cleared when the posting date changes.

**Evidence** [stock_ageing.py L702–717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L702-L717) `FIFOSlots._init_key_stores`

---

<a id="e-stk-rpt-2-082"></a>

### E-STK-RPT-2-082 · Adding a receipt to the age queue

`calculation` · trigger `called-by:FIFOSlots._process_stock_ledger_entry` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

A receipt first reuses stock issued by the same voucher from the same item and warehouse. Otherwise serial items get one slot per serial number and batch items batch slots; else if the oldest slot is zero or negative the receipt is added to it and takes the new date; else a new slot of quantity, posting date and value is appended.

**Evidence** [stock_ageing.py L719–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L719-L742) `FIFOSlots._compute_incoming_stock`; [stock_ageing.py L829–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L829-L832) `FIFOSlots._add_to_negative_fifo_head`

---

<a id="e-stk-rpt-2-083"></a>

### E-STK-RPT-2-083 · Serial and batch receipt slots

`calculation` · trigger `called-by:FIFOSlots._compute_incoming_stock` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

Each serial slot is priced at the entry's value divided by quantity and keeps the date the serial was first seen in that warehouse. A batch slot keeps the date the batch was first seen for the item and warehouse; quantity used up against negative stock creates no slot.

**Evidence** [stock_ageing.py L744–761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L744-L761) `FIFOSlots._add_serial_fifo_slots`; [stock_ageing.py L750–761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L750-L761) `FIFOSlots._add_batch_fifo_slots`

---

<a id="e-stk-rpt-2-084"></a>

### E-STK-RPT-2-084 · Receipts repay negative batch stock

`calculation` · trigger `called-by:FIFOSlots._add_batch_fifo_slots` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

When a batch in a warehouse owes stock, a receipt first fills its negative slots of the same batch and valuation type, with value split in proportion to the quantity used, and the slot takes the receipt date. Slots reaching zero quantity and value are removed, and the debt marker is cleared once nothing negative remains.

**Evidence** [stock_ageing.py L763–813](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L763-L813) `FIFOSlots._neutralize_negative_batch_stock`; [stock_ageing.py L815–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L815-L827) `FIFOSlots._is_matching_negative_batch_slot`

---

<a id="e-stk-rpt-2-085"></a>

### E-STK-RPT-2-085 · Which slots an issue consumes

`calculation` · trigger `called-by:FIFOSlots._process_stock_ledger_entry` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

An issue with serial numbers removes exactly those serial slots. An issue with batches consumes batch slots. Any other issue consumes quantity slots.

**Evidence** [stock_ageing.py L834–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L834-L852) `FIFOSlots._compute_outgoing_stock`

---

<a id="e-stk-rpt-2-086"></a>

### E-STK-RPT-2-086 · Consuming batch slots

`calculation` · trigger `called-by:FIFOSlots._compute_outgoing_stock` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

For a batch-wise valued batch only its own positive slots are consumed; otherwise any positive slot of non-batch-wise batches. Whole slots are taken first; a partly used slot loses the quantity and the remaining ledger value of the issue. Unmet quantity becomes a negative slot dated at the issue, and the batch is marked as owing stock. Consumed parts are remembered for same-voucher receipts.

**Evidence** [stock_ageing.py L854–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L854-L897) `FIFOSlots._consume_batch_fifo_slots`; [stock_ageing.py L899–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L899-L928) `FIFOSlots._can_consume_batch_slot`; [stock_ageing.py L911–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L911-L928) `FIFOSlots._append_negative_batch_slot`

---

<a id="e-stk-rpt-2-087"></a>

### E-STK-RPT-2-087 · Consuming quantity slots

`calculation` · trigger `called-by:FIFOSlots._compute_outgoing_stock` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

The issue quantity and value (absolute) are taken from the head of the queue, or the tail for LIFO: whole positive slots first, then part of the next. With an empty queue a negative slot dated at the issue is created. Returns first use the return rule.

**Evidence** [stock_ageing.py L930–965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L930-L965) `FIFOSlots._consume_fifo_slots`

---

<a id="e-stk-rpt-2-088"></a>

### E-STK-RPT-2-088 · Returns consume the stock bought at the same rate

`calculation` · trigger `called-by:FIFOSlots._consume_fifo_slots` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

A Purchase Receipt or Purchase Invoice issue, or an issue of a submitted return Subcontracting Receipt, first takes from positive slots whose unit value is within 0.01 of the issue's unit value, scanning from the queue head (tail for LIFO) and taking value in proportion. The rest is consumed normally.

**Evidence** [stock_ageing.py L967–980](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L967-L980) `FIFOSlots._get_subcontracting_returns`; [stock_ageing.py L982–1004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L982-L1004) `FIFOSlots._consume_slots_at_return_rate`; [stock_ageing.py L38–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L38-L38) `<module>`; [stock_ageing.py L976–980](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L976-L980) `FIFOSlots._is_return_entry`

---

<a id="e-stk-rpt-2-089"></a>

### E-STK-RPT-2-089 · Receipts that take back transferred stock

`calculation` · trigger `called-by:FIFOSlots._compute_incoming_stock` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

The receipt takes remembered issued parts in order, keeping their dates: a whole part with its value while it fits, otherwise a share of the first part using the remaining receipt value. When the parts run out, the rest is dated at the receipt.

**Evidence** [stock_ageing.py L1006–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L1006-L1065) `FIFOSlots._adjust_incoming_transfer_qty`; [stock_ageing.py L1067–1080](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L1067-L1080) `FIFOSlots._add_incoming_transfer_slots`

---

<a id="e-stk-rpt-2-090"></a>

### E-STK-RPT-2-090 · Shaping transferred stock into slots

`calculation` · trigger `called-by:FIFOSlots._add_incoming_transfer_slots` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

For serial receipts one slot per serial is created with the value split evenly and any remainder on the last. For batch receipts the quantity is assigned to the receiving batches in order with value in proportion, and any unassigned rest becomes a plain slot.

**Evidence** [stock_ageing.py L1082–1123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L1082-L1123) `FIFOSlots._get_incoming_transfer_slots`; [stock_ageing.py L1125–1140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L1125-L1140) `FIFOSlots._get_serial_incoming_transfer_slots`

---

<a id="e-stk-rpt-2-091"></a>

### E-STK-RPT-2-091 · Placing transferred slots in the queue

`calculation` · trigger `called-by:FIFOSlots._add_incoming_transfer_slots` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

A quantity slot is merged into a zero or negative head slot and takes the incoming date. A batch slot is merged into a zero or negative slot of the same batch and valuation type, which is removed if it becomes empty (zero quantity and value near zero at 2 decimals). Otherwise the slot is appended.

**Evidence** [stock_ageing.py L1142–1185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L1142-L1185) `FIFOSlots._add_transfer_slot_to_fifo_queue`; [stock_ageing.py L1169–1185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L1169-L1185) `FIFOSlots._get_matching_negative_batch_slot`

---

<a id="e-stk-rpt-2-092"></a>

### E-STK-RPT-2-092 · Running totals kept per queue

`calculation` · trigger `called-by:FIFOSlots._process_stock_ledger_entry` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

After each entry the queue records the ledger balance, adds the movement to its total quantity, and remembers the serial and batch flags and latest valuation rate.

**Evidence** [stock_ageing.py L1187–1196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L1187-L1196) `FIFOSlots._update_balances`

---

<a id="e-stk-rpt-2-093"></a>

### E-STK-RPT-2-093 · Ledger entries read for ageing

`report` · trigger `called-by:FIFOSlots._process_stock_ledger_entries` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

Non-cancelled entries of the company within the covered period are joined to the filtered items and to their bundle entries, restricted by warehouse conditions, and ordered by posting date-time, creation, name and bundle row.

**Evidence** [stock_ageing.py L1223–1277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L1223-L1277) `FIFOSlots._get_stock_ledger_entries`

---

<a id="e-stk-rpt-2-094"></a>

### E-STK-RPT-2-094 · Bundle rows collapsed into one entry

`calculation` · trigger `called-by:FIFOSlots._process_stock_ledger_entries` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

Rows of the same ledger entry are combined into one, collecting its bundle serial numbers and, per batch, upper-cased batch number, batch-wise flag, quantity and value. A bundle looked up directly is read in row order with absolute figures.

**Evidence** [stock_ageing.py L1312–1332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L1312-L1332) `FIFOSlots._group_bundle_entries`; [stock_ageing.py L1334–1356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L1334-L1356) `FIFOSlots._get_bundle_batch_nos`

---

<a id="e-stk-rpt-2-095"></a>

### E-STK-RPT-2-095 · Warehouse, company and permission restrictions in ageing

`permission` · trigger `called-by:FIFOSlots._get_stock_ledger_entries` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

Unless permissions are ignored, User Permissions on Warehouse (applicable to Item) and on Company (applicable to Stock Ledger Entry) restrict entries. A warehouse filter then includes its descendants; otherwise a warehouse type filter selects non-group warehouses of that type, and adds no restriction if there are none.

**Evidence** [stock_ageing.py L1279–1309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L1279-L1309) `FIFOSlots._apply_warehouse_conditions`; [stock_ageing.py L1390–1391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L1390-L1391) `FIFOSlots._get_warehouse_conditions`; [warehouse.py L382–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L382-L414) `apply_warehouse_filter`; [stock_ageing.py L1297–1309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L1297-L1309) `FIFOSlots._apply_permission_conditions`

---

<a id="e-stk-rpt-2-096"></a>

### E-STK-RPT-2-096 · Item filters in ageing

`report` · trigger `called-by:FIFOSlots._get_stock_ledger_entries` · applies to Stock Ageing, Stock Balance, Stock Closing Entry, Warehouse wise Item Balance Age and Value · confidence high

Items are narrowed by the item code filter (a single value or a list) and by brand; no filter means all items.

**Evidence** [stock_ageing.py L1358–1388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L1358-L1388) `FIFOSlots._get_item_query`; [stock_ageing.py L1380–1388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L1380-L1388) `FIFOSlots._apply_filter`

---

<a id="e-stk-rpt-2-097"></a>

### E-STK-RPT-2-097 · Stock Analytics run

`report` · trigger `report:Stock Analytics` · applies to Stock Analytics · confidence high

The report refuses a From Date after the To Date, warns if an item valuation repost is queued or running, and returns period columns, one row per item and a line chart.

**Refused when**

- From Date after To Date.

**Evidence** [stock_analytics.py L23–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L23-L33) `execute`; [utils.py L776–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L776-L783) `is_reposting_item_valuation_in_progress`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-stk-rpt-2-098"></a>

### E-STK-RPT-2-098 · Stock Analytics columns and chart frame

`report` · trigger `called-by:execute` · applies to Stock Analytics · confidence high

Fixed columns are item, item name, item group, brand and UOM, followed by one numeric column per period named after the period. The chart is a line chart with the period labels and no series; the browser adds series.

**Evidence** [stock_analytics.py L36–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L36-L73) `get_period_columns`; [stock_analytics.py L285–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L285-L290) `get_chart_data`; [stock_analytics.py L50–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L50-L73) `get_columns`

---

<a id="e-stk-rpt-2-099"></a>

### E-STK-RPT-2-099 · Period boundaries

`calculation` · trigger `called-by:get_period_date_ranges` · applies to Stock Analytics, Production Analytics · confidence high

The From Date is rounded down to the start of its month, quarter, week or fiscal year according to the range. Periods then run for 7 days (Weekly) or 1, 3, 6 or 12 months (default 1), and the last is cut at the To Date.

**Edge cases**

- If the date is in no fiscal year, the framework lookup decides whether an error is raised.

**Evidence** [stock_analytics.py L76–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L76-L99) `get_period_date_ranges`; [stock_analytics.py L102–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L102-L123) `round_down_to_nearest_frequency`

---

<a id="e-stk-rpt-2-100"></a>

### E-STK-RPT-2-100 · Period names

`naming` · trigger `called-by:get_periodic_data` · applies to Stock Analytics · confidence medium

Weekly periods are named by ISO week number and year of the week's last day, monthly by month and year, quarterly by calendar quarter and year. Any other range is named by the third element of the fiscal year lookup (`year[2]`), which is the fiscal year end date.

**Edge cases**

- Two half-year periods of one fiscal year get the same name; the Stock Analytics form does not offer Half-Yearly.

**Evidence** [stock_analytics.py L126–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L126-L140) `get_period`; [utils.py L127–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L127-L130) `get_fiscal_years`

---

<a id="e-stk-rpt-2-101"></a>

### E-STK-RPT-2-101 · Period of a posting date

`calculation` · trigger `called-by:get_periodic_data` · applies to Stock Analytics · confidence high

A date is assigned to the range that contains it; a date outside all ranges is named directly from the date.

**Evidence** [stock_analytics.py L143–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L143-L149) `get_period_of_date`

---

<a id="e-stk-rpt-2-102"></a>

### E-STK-RPT-2-102 · Period balances per item and warehouse

`calculation` · trigger `called-by:get_data` · applies to Stock Analytics · confidence high

Ledger entries are accumulated per item and warehouse in order. For Quantity, the movement is `actual_qty`, except for a Stock Reconciliation without batch, where it is the recorded balance minus the running balance. For Value it is the stock value difference. The running balance is written to the entry's period, and entries before the first range are remembered as the opening.

**Formula**

period balance = running sum of movements per item and warehouse

**Evidence** [stock_analytics.py L152–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L152-L220) `get_periodic_data`

---

<a id="e-stk-rpt-2-103"></a>

### E-STK-RPT-2-103 · Carrying balances through empty periods

`calculation` · trigger `called-by:get_periodic_data` · applies to Stock Analytics · confidence high

Before an entry is added, each earlier report period of the item that has no data receives a copy of the previous period's warehouse balances.

**Evidence** [stock_analytics.py L223–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L223-L250) `fill_intermediate_periods`

---

<a id="e-stk-rpt-2-104"></a>

### E-STK-RPT-2-104 · Stock Analytics row values

`calculation` · trigger `called-by:execute` · applies to Stock Analytics · confidence high

One row per item returned by the item lookup. Each period shows the sum of its warehouse balances; a period without data repeats the previous value (starting from the opening sum) if it has begun by today, and is blank if it lies in the future.

**Evidence** [stock_analytics.py L253–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L253-L282) `get_data`

---

<a id="e-stk-rpt-2-105"></a>

### E-STK-RPT-2-105 · Items selected for Stock Analytics

`report` · trigger `called-by:get_data` · applies to Stock Analytics · confidence high

An item filter is used as given. Otherwise stock items are selected, narrowed by item group including its descendants and by brand, without permission checks. When nothing matches, the empty list removes the item restriction from the ledger query.

**Edge cases**

- A group or brand with no stock items therefore shows all items with ledger entries.

**Evidence** [stock_analytics.py L293–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L293-L305) `get_items`; [stock_analytics.py L333–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L333-L334) `get_stock_ledger_entries`

---

<a id="e-stk-rpt-2-106"></a>

### E-STK-RPT-2-106 · Stock Analytics ledger selection

`report` · trigger `called-by:get_data` · applies to Stock Analytics · confidence high

Non-cancelled entries with `docstatus` below 2 are read in posting order, limited to the items. The From Date is required but does not limit the query; entries up to the end of the To Date are read.

**Refused when**

- From Date is missing.
- To Date is missing.

**Evidence** [stock_analytics.py L308–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L308-L351) `get_stock_ledger_entries`

---

<a id="e-stk-rpt-2-107"></a>

### E-STK-RPT-2-107 · Company and warehouse restrictions in Stock Analytics

`permission` · trigger `called-by:get_stock_ledger_entries` · applies to Stock Analytics · confidence high

The company filter applies when given. User Permissions on Warehouse (applicable to Stock Entry) and on Company (applicable to Stock Ledger Entry) restrict entries. A warehouse filter includes descendants; otherwise the warehouse type filter applies.

**Evidence** [stock_analytics.py L353–373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L353-L373) `apply_conditions`

---

<a id="e-stk-rpt-2-108"></a>

### E-STK-RPT-2-108 · Item details and company restrictions in Stock Analytics

`permission` · trigger `called-by:get_data` · applies to Stock Analytics · confidence high

Details are read for the selected items, or for all items present in the ledger rows when none were selected, limited by the Item master company restriction. Items excluded by it get no row.

**Evidence** [stock_analytics.py L376–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L376-L407) `get_item_details`

---

<a id="e-stk-rpt-2-109"></a>

### E-STK-RPT-2-109 · Value comparison needs perpetual inventory

`validation` · trigger `report:Stock and Account Value Comparison` · applies to Stock and Account Value Comparison · confidence high

The report is refused for a company without perpetual inventory. The As On Date defaults to today.

**Refused when**

- The company does not use perpetual inventory.

**Evidence** [stock_and_account_value_comparison.py L18–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.py#L18-L28) `execute`

---

<a id="e-stk-rpt-2-110"></a>

### E-STK-RPT-2-110 · Stock versus account value per voucher

`calculation` · trigger `called-by:execute` · applies to Stock and Account Value Comparison · confidence high

Non-cancelled entries of the company up to the As On Date (between From Date and As On Date when a From Date is given) are compared per voucher. The difference is the summed stock value difference minus the voucher's stock account value; rows are kept when its absolute value exceeds 0.1. Vouchers found only in the general ledger are appended.

**Refused when**

- From Date is after As On Date.

**Formula**

difference = stock value - account value

**Evidence** [stock_and_account_value_comparison.py L31–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.py#L31-L69) `get_data`

---

<a id="e-stk-rpt-2-111"></a>

### E-STK-RPT-2-111 · Vouchers with accounting entries but no stock entries

`report` · trigger `called-by:get_data` · applies to Stock and Account Value Comparison · confidence high

Each remaining general ledger voucher is listed with stock value 0 and a difference equal to minus its account value, with no minimum threshold.

**Evidence** [stock_and_account_value_comparison.py L72–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.py#L72-L90) `get_gl_ledgers_with_no_stock_ledger_entries`

---

<a id="e-stk-rpt-2-112"></a>

### E-STK-RPT-2-112 · Stock value read per voucher

`report` · trigger `called-by:get_data` · applies to Stock and Account Value Comparison · confidence high

Stock ledger value differences are summed per voucher type and number, ordered by posting date and time. With an account filter only warehouses mapped to that account are read; the report is refused if none is.

**Refused when**

- No non-group warehouse is mapped to the selected account.

**Evidence** [stock_and_account_value_comparison.py L93–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.py#L93-L112) `get_stock_ledger_data`; [warehouse.py L367–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L367-L378) `get_warehouses_based_on_account`

---

<a id="e-stk-rpt-2-113"></a>

### E-STK-RPT-2-113 · Account value read per voucher

`report` · trigger `called-by:get_data` · applies to Stock and Account Value Comparison · confidence high

General ledger entries on the chosen account, or on all non-group Stock accounts of the company, are summed per voucher as debit minus credit in account currency, using the same company and date filters.

**Evidence** [stock_and_account_value_comparison.py L115–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.py#L115-L147) `get_gl_data`; [utils.py L2009–2012](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2009-L2012) `get_stock_accounts`

---

<a id="e-stk-rpt-2-114"></a>

### E-STK-RPT-2-114 · Item and warehouse reposting from selected rows

`posting` · trigger `api:erpnext.stock.report.stock_and_account_value_comparison.stock_and_account_value_comparison.create_reposting_entries` · applies to Repost Item Valuation, Stock and Account Value Comparison · confidence high

Purchase Receipt and Purchase Invoice rows are reposted by transaction. For other vouchers, all their ledger entries are read and, per item and warehouse, the earliest posting is taken; a queued Repost Item Valuation allowing negative stock is submitted for each. Duplicates are ignored and created entries are listed.

**Refused when**

- No refusal: a message lists the created reposting entries, if any.

**Edge cases**

- The function performs no role check of its own; permission is that of submitting the document.

**Evidence** [stock_and_account_value_comparison.py L198–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.py#L198-L243) `create_reposting_entries`; [stock_reposting_settings.py L101–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.py#L101-L106) `get_stock_ledgers`

---

<a id="e-stk-rpt-2-115"></a>

### E-STK-RPT-2-115 · Transaction reposting for purchase vouchers

`posting` · trigger `called-by:create_reposting_entries` · applies to Repost Item Valuation, Stock and Account Value Comparison · confidence high

For each distinct Purchase Receipt or Purchase Invoice row (invoices with `update_stock` off are skipped) a queued transaction repost is submitted with the row's posting date and time, negative stock allowed and valuation rate recalculation. A duplicate rolls back to a savepoint and the loop continues.

**Evidence** [stock_and_account_value_comparison.py L246–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.py#L246-L286) `repost_based_on_transaction`

---

<a id="e-stk-rpt-2-116"></a>

### E-STK-RPT-2-116 · GL-only reposting: role and input checks

`permission` · trigger `api:erpnext.stock.report.stock_and_account_value_comparison.stock_and_account_value_comparison.create_gl_reposting_entries` · applies to Repost Item Valuation, Stock and Account Value Comparison · confidence high

Only users with the Accounts Manager role may repost accounting entries alone, and at least one row must be given. Rows that are not objects with text voucher type and number are ignored.

**Refused when**

- The user lacks the Accounts Manager role.
- No rows were selected.

**Evidence** [stock_and_account_value_comparison.py L289–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.py#L289-L327) `<module>`

---

<a id="e-stk-rpt-2-117"></a>

### E-STK-RPT-2-117 · GL-only reposting of selected vouchers

`posting` · trigger `api:erpnext.stock.report.stock_and_account_value_comparison.stock_and_account_value_comparison.create_gl_reposting_entries` · applies to Repost Item Valuation, Stock and Account Value Comparison · confidence high

Vouchers without active stock entries in the company are skipped, as are those posted before an optional From Date, duplicates, and vouchers already queued. Closed periods are checked first. Each remaining voucher gets a submitted transaction repost flagged `repost_only_accounting_ledgers`. The message lists up to 20 entries or says none were created.

**Refused when**

- No refusal at this stage: the message reports the created entries.
- No refusal: the message says no entry was created.

**Evidence** [stock_and_account_value_comparison.py L329–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.py#L329-L381) `create_gl_reposting_entries`

---

<a id="e-stk-rpt-2-118"></a>

### E-STK-RPT-2-118 · Closed periods block GL reposting

`validation` · trigger `called-by:create_gl_reposting_entries` · applies to Repost Item Valuation, Stock and Account Value Comparison · confidence high

The request is refused if any voucher is posted on or before the latest submitted Period Closing Voucher end date, or inside a closed Accounting Period for its document type. All offending rows are listed together.

**Refused when**

- Some selected vouchers fall in a closed book period or closed Accounting Period.

**Evidence** [stock_and_account_value_comparison.py L384–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.py#L384-L430) `validate_closed_periods`

---

<a id="e-stk-rpt-2-119"></a>

### E-STK-RPT-2-119 · Closed Accounting Periods considered

`validation` · trigger `called-by:validate_closed_periods` · applies to Accounting Period · confidence high

Periods of the company that are not disabled and have the document type marked closed apply, except those whose `exempted_role` the user holds.

**Evidence** [stock_and_account_value_comparison.py L433–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.py#L433-L448) `get_closed_accounting_periods`

---

<a id="e-stk-rpt-2-120"></a>

### E-STK-RPT-2-120 · Posting date and time of selected vouchers

`report` · trigger `called-by:create_gl_reposting_entries` · applies to Repost Item Valuation, Stock and Account Value Comparison · confidence high

Vouchers are looked up in batches of 1000 among non-cancelled ledger entries of the company; each keeps the minimum posting date and minimum posting time, and only exact type and number pairs count.

**Evidence** [stock_and_account_value_comparison.py L451–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.py#L451-L479) `get_stock_voucher_postings`

---
