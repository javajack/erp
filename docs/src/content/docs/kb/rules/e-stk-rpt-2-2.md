---
title: "E-STK-RPT-2: rules 121 to 240"
description: "Rule catalogue for Stock reports (part 2), part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Stock reports (part 2)](/kb/inventory/e-stk-rpt-2/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rpt-2-121"></a>

### E-STK-RPT-2-121 · Already queued GL reposts

`report` · trigger `called-by:create_gl_reposting_entries` · applies to Repost Item Valuation, Stock and Account Value Comparison · confidence high

A voucher is pending when a submitted transaction repost limited to accounting ledgers is Queued or In Progress for it.

**Evidence** [stock_and_account_value_comparison.py L482–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.py#L482-L502) `get_pending_gl_reposting_vouchers`

---

<a id="e-stk-rpt-2-122"></a>

### E-STK-RPT-2-122 · Stock Balance run

`report` · trigger `report:Stock Balance` · applies to Stock Balance · confidence high

The report refuses a From Date after the To Date. The background snapshot variant makes the same check before running from the snapshot.

**Refused when**

- From Date after To Date.

**Evidence** [stock_balance.py L49–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L49-L60) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [stock_balance.py L55–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L55-L60) `execute_snapshot_report`

---

<a id="e-stk-rpt-2-123"></a>

### E-STK-RPT-2-123 · Report currency and precision

`defaulting` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

Values are labelled with the company's currency, or the Global Defaults currency when no company is filtered. Quantities and values are rounded to the default `float_precision`, or 3 when unset.

**Evidence** [stock_balance.py L64–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L64-L85) `StockBalanceReport.__init__`; [stock_balance.py L77–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L77-L81) `StockBalanceReport.set_company_currency`

---

<a id="e-stk-rpt-2-124"></a>

### E-STK-RPT-2-124 · Stock Balance processing order

`report` · trigger `called-by:execute` · applies to Stock Balance · confidence high

Opening balances are loaded, the ledger is accumulated, pool rates are applied to dimension rows, rows are completed, columns are built if not already set, and unit conversion columns are added.

**Evidence** [stock_balance.py L83–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L83-L100) `StockBalanceReport.run`

---

<a id="e-stk-rpt-2-125"></a>

### E-STK-RPT-2-125 · Opening rows from the closing balance

`calculation` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

Each closing balance row starts an item and warehouse row whose opening and balance quantity and value are the closing figures, with rate equal to value divided by quantity, or 0 for zero quantity.

**Formula**

val_rate = closing value / closing qty

**Evidence** [stock_balance.py L102–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L102-L129) `StockBalanceReport.prepare_opening_stock`

---

<a id="e-stk-rpt-2-126"></a>

### E-STK-RPT-2-126 · Which closing balance is used

`calculation` · trigger `called-by:StockBalanceReport.prepare_opening_stock` · applies to Stock Balance · confidence high

No closing balance is used when `ignore_closing_balance` or `show_dimension_wise_stock` is set. Otherwise the latest submitted Completed Stock Closing Entry of the company ending before the From Date is used, ledger reading starts the day after it, and its batch rows are dropped.

**Evidence** [stock_balance.py L131–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L131-L154) `StockBalanceReport.get_entries_from_stock_closing_balance`; [stock_closing_entry.py L651–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L651-L665) `StockClosing.get_last_stock_closing_entry`

---

<a id="e-stk-rpt-2-127"></a>

### E-STK-RPT-2-127 · Filters applied to the closing balance

`report` · trigger `called-by:StockBalanceReport.get_entries_from_stock_closing_balance` · applies to Stock Balance · confidence high

Closing rows are limited by warehouse and item filters. With dimension filters, only rows keyed by item, warehouse and exactly those dimensions with the chosen values are read; without them only rows with no dimension key.

**Evidence** [stock_balance.py L156–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L156-L184) `StockBalanceReport.get_closing_balance_query`; [stock_balance.py L172–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L172-L184) `StockBalanceReport.apply_closing_dimension_filters`

---

<a id="e-stk-rpt-2-128"></a>

### E-STK-RPT-2-128 · Ledger entries for Stock Balance

`report` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

Non-cancelled entries with `docstatus` below 2 are joined to Item and ordered by posting date-time then creation, restricted by dimension, warehouse, item, date and company filters.

**Evidence** [stock_balance.py L186–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L186-L230) `StockBalanceReport.prepare_sle_query`

---

<a id="e-stk-rpt-2-129"></a>

### E-STK-RPT-2-129 · Accumulating the current ledger

`calculation` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

Opening vouchers and old serial reconciliations are collected, entries are streamed (held in memory when ageing is shown), Adjustment Entry rows are netted, and each entry is added to its row. Rows with no movement are then removed.

**Evidence** [stock_balance.py L232–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L232-L259) `StockBalanceReport.prepare_item_warehouse_map_for_current_period`; [valuation_adjustment.py L765–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L765-L787) `AdjustmentNetting.net`

---

<a id="e-stk-rpt-2-130"></a>

### E-STK-RPT-2-130 · Row key and inventory dimensions

`data-model` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance · confidence high

Rows are keyed by item and warehouse, extended with each non-empty dimension value that is filtered or when dimension-wise stock is shown.

**Evidence** [stock_balance.py L578–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L578-L588) `StockBalanceReport.get_group_by_key`; [stock_balance.py L939–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L939-L940) `StockBalanceReport.get_inventory_dimension_fields`

---

<a id="e-stk-rpt-2-131"></a>

### E-STK-RPT-2-131 · Empty balance row

`data-model` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance · confidence high

A new row takes item, warehouse, group, company, UOM and name from the entry, the report currency, and zero quantities, values and rate.

**Evidence** [stock_balance.py L556–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L556-L576) `StockBalanceReport.initialize_data`

---

<a id="e-stk-rpt-2-132"></a>

### E-STK-RPT-2-132 · Dimension filters on the ledger

`report` · trigger `called-by:StockBalanceReport.prepare_sle_query` · applies to Stock Balance · confidence high

Every inventory dimension field is selected, and each one with a filter value restricts entries to those values.

**Evidence** [stock_balance.py L590–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L590-L598) `StockBalanceReport.apply_inventory_dimensions_filters`

---

<a id="e-stk-rpt-2-133"></a>

### E-STK-RPT-2-133 · Warehouse filters of Stock Balance

`report` · trigger `called-by:StockBalanceReport.prepare_sle_query` · applies to Stock Balance · confidence high

Chosen warehouses include their descendants. A warehouse type keeps only warehouses of that type; if none has it, no entry matches.

**Evidence** [stock_balance.py L600–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L600-L615) `StockBalanceReport.apply_warehouse_filters`

---

<a id="e-stk-rpt-2-134"></a>

### E-STK-RPT-2-134 · Item filters of Stock Balance

`report` · trigger `called-by:StockBalanceReport.prepare_sle_query` · applies to Stock Balance · confidence high

Item group includes its descendants, item codes are a list, and brand matches exactly.

**Evidence** [stock_balance.py L617–628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L617-L628) `StockBalanceReport.apply_items_filters`

---

<a id="e-stk-rpt-2-135"></a>

### E-STK-RPT-2-135 · Date limits of Stock Balance

`calculation` · trigger `called-by:StockBalanceReport.prepare_sle_query` · applies to Stock Balance · confidence high

Entries after the To Date are excluded. When a closing balance is used and not ignored, entries before the day after the closing are excluded.

**Evidence** [stock_balance.py L630–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L630-L637) `StockBalanceReport.apply_date_filters`

---

<a id="e-stk-rpt-2-136"></a>

### E-STK-RPT-2-136 · Opening vouchers

`data-model` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance, Stock Entry, Stock Reconciliation · confidence high

Submitted Stock Entries marked opening (`is_opening`) and submitted Stock Reconciliations with purpose Opening Stock dated up to the To Date count as opening stock whatever their date.

**Evidence** [stock_balance.py L907–936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L907-L936) `StockBalanceReport.get_opening_vouchers`

---

<a id="e-stk-rpt-2-137"></a>

### E-STK-RPT-2-137 · Old serial reconciliation lines in Stock Balance

`calculation` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance · confidence high

For serial items, reconciliation lines with exactly one non-cancelled ledger entry and non-zero `qty` and `current_qty` are recorded with their current quantity. The search follows the item, item group and warehouse filters including descendants.

**Evidence** [stock_balance.py L376–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L376-L436) `StockBalanceReport.prepare_stock_reco_voucher_wise_count`

---

<a id="e-stk-rpt-2-138"></a>

### E-STK-RPT-2-138 · Movement of one ledger entry

`calculation` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance, Stock Reconciliation · confidence high

Normally the movement is the entry's quantity and value difference. For a Stock Reconciliation on a plain item and warehouse row (not batch-only), the movement is the new balance minus the running balance; for an old serial line, the old quantity is removed from opening, the balance reset to zero and the entry's own figures used.

**Evidence** [stock_balance.py L484–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L484-L507) `StockBalanceReport.prepare_item_warehouse_map`

---

<a id="e-stk-rpt-2-139"></a>

### E-STK-RPT-2-139 · Opening, incoming and outgoing classification

`calculation` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance · confidence high

Entries before the From Date, or belonging to an opening voucher, go to opening. Others up to the To Date go to incoming when zero or more after rounding, else outgoing as a positive figure, separately for quantity and value. Balance accumulates every movement and the rate is the latest entry's rate.

**Formula**

balance = opening + in - out

**Evidence** [stock_balance.py L509–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L509-L529) `StockBalanceReport.prepare_item_warehouse_map`

---

<a id="e-stk-rpt-2-140"></a>

### E-STK-RPT-2-140 · Adjustment flagged reconciliation rows

`calculation` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map` · applies to Stock Balance · confidence high

A row flagged as adjustment sets a balance only when it belongs to an Adjustment Entry; other flagged rows, such as write-offs of stranded value, are plain movements.

**Evidence** [stock_balance.py L531–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L531-L537) `StockBalanceReport.is_reconciled_balance`

---

<a id="e-stk-rpt-2-141"></a>

### E-STK-RPT-2-141 · Whole item and warehouse balance in dimension view

`calculation` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map` · applies to Stock Balance · confidence high

With dimension-wise stock, a separate running balance per item and warehouse, seeded from the undimensioned row if present, is used for reconciliation differences.

**Evidence** [stock_balance.py L539–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L539-L554) `StockBalanceReport.get_item_warehouse_balance`; [stock_balance.py L551–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L551-L554) `StockBalanceReport.add_to_item_warehouse_balance`

---

<a id="e-stk-rpt-2-142"></a>

### E-STK-RPT-2-142 · Dimension rows valued at the pool rate

`calculation` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

When dimension-wise stock is shown or a dimension is filtered, rows of items valued as one pool get the item-warehouse's latest valuation rate, and balance value becomes quantity times that rate.

**Formula**

bal_val = bal_qty * latest valuation_rate

**Evidence** [stock_balance.py L261–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L261-L278) `StockBalanceReport.set_pool_rate_on_dimension_rows`; [stock_balance.py L306–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L306-L312) `<module>`

---

<a id="e-stk-rpt-2-143"></a>

### E-STK-RPT-2-143 · Stranded pool value

`calculation` · trigger `called-by:StockBalanceReport.set_pool_rate_on_dimension_rows` · applies to Stock Balance · confidence high

When all dimensions are shown unfiltered, pool value not explained by quantity times rate, if non-zero at float precision, is added to the row without dimensions, which is created if missing.

**Evidence** [stock_balance.py L280–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L280-L304) `StockBalanceReport.get_pool_balances`; [stock_balance.py L294–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L294-L304) `StockBalanceReport.add_stranded_pool_values`

---

<a id="e-stk-rpt-2-144"></a>

### E-STK-RPT-2-144 · Items valued in one pool

`calculation` · trigger `called-by:StockBalanceReport.set_pool_rate_on_dimension_rows` · applies to Stock Balance · confidence high

A serial item is pooled unless it uses serial-wise valuation. A batch item is pooled only if its method (item or company) is Moving Average and batch-wise valuation is turned off in Stock Settings. Other items are always pooled.

**Evidence** [stock_balance.py L314–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L314-L344) `StockBalanceReport.get_pool_valuation_details`; [stock_balance.py L331–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L331-L344) `StockBalanceReport.is_valued_in_pool`

---

<a id="e-stk-rpt-2-145"></a>

### E-STK-RPT-2-145 · Latest valuation rate per item and warehouse

`calculation` · trigger `called-by:StockBalanceReport.set_pool_rate_on_dimension_rows` · applies to Stock Balance · confidence high

The rate is that of the latest non-cancelled entry dated up to the To Date, ordered by posting date-time, creation and name.

**Evidence** [stock_balance.py L346–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L346-L374) `StockBalanceReport.get_latest_valuation_rates`

---

<a id="e-stk-rpt-2-146"></a>

### E-STK-RPT-2-146 · Completing and filtering Stock Balance rows

`report` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

With ageing data, ageing is computed warehouse-wise. Each row gets variant values, age figures and reserved stock (0 when none). Rows with zero balance quantity and value are hidden only when `include_zero_stock_items` is off.

**Evidence** [stock_balance.py L438–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L438-L470) `StockBalanceReport.prepare_new_data`

---

<a id="e-stk-rpt-2-147"></a>

### E-STK-RPT-2-147 · Reserved stock shown

`calculation` · trigger `called-by:StockBalanceReport.prepare_new_data` · applies to Stock Balance, Stock Reservation Entry · confidence high

Reserved stock of an item and warehouse is the sum of reserved minus delivered, transferred and consumed quantity over submitted reservations not Closed or Delivered whose delivered quantity is below the reserved quantity.

**Formula**

reserved = sum(reserved - delivered - transferred - consumed)

**Evidence** [stock_balance.py L472–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L472-L482) `StockBalanceReport.get_sre_reserved_qty_details`; [stock_reservation_entry.py L1039–1063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1039-L1063) `get_sre_reserved_qty_for_items_and_warehouses`

---

<a id="e-stk-rpt-2-148"></a>

### E-STK-RPT-2-148 · Removal of rows without figures and rounding

`calculation` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance, Warehouse wise Item Balance Age and Value · confidence medium

Every field other than identifying ones, the rate and dimension fields is rounded to float precision and written back; a row whose rounded fields are all zero is removed, even when zero stock items are included.

**Edge cases**

- The currency field is not in the excluded list, so it is also passed through numeric rounding.

**Open questions**

- What the numeric conversion returns for the currency text is decided by the framework.

**Evidence** [stock_balance.py L969–1004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L969-L1004) `<module>`

---

<a id="e-stk-rpt-2-149"></a>

### E-STK-RPT-2-149 · Stock Balance columns

`report` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

Columns are item, name, group, warehouse, dimensions (when shown), UOM, balance, opening, in and out quantity and value, valuation rate (type from `valuation_field_type`, Currency by default), reserved stock and company, plus age columns or variant attribute columns when requested.

**Evidence** [stock_balance.py L639–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L639-L770) `StockBalanceReport.get_columns`; [stock_balance.py L1007–1009](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L1007-L1009) `<module>`

---

<a id="e-stk-rpt-2-150"></a>

### E-STK-RPT-2-150 · Include UOM columns

`calculation` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

With `include_uom`, each quantity and rate column gets a converted copy: quantity divided by, and rate multiplied by, the item's conversion factor for that unit; items without a factor show blank.

**Formula**

alt qty = qty / factor; alt rate = rate * factor

**Evidence** [stock_balance.py L772–777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L772-L777) `StockBalanceReport.add_additional_uom_columns`; [stock_balance.py L860–882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L860-L882) `StockBalanceReport.get_itemwise_conversion_factor`; [utils.py L746–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L746-L757) `add_additional_uom_columns`

---

<a id="e-stk-rpt-2-151"></a>

### E-STK-RPT-2-151 · Alternate UOM balance columns

`calculation` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

With `show_alt_uom_balance`, if any listed item has an alternate unit, two columns follow Balance Qty: the unit and the balance divided by its factor (0 if the factor is zero). Items without one show a blank unit and 0.

**Formula**

alt balance = bal_qty / conversion_factor

**Evidence** [stock_balance.py L779–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L779-L827) `StockBalanceReport.add_alt_uom_columns`

---

<a id="e-stk-rpt-2-152"></a>

### E-STK-RPT-2-152 · Choice of the alternate unit

`data-model` · trigger `called-by:StockBalanceReport.add_alt_uom_columns` · applies to Stock Balance, Item · confidence high

The alternate unit is the first UOM Conversion Detail row, by row order, whose unit differs from the stock UOM.

**Evidence** [stock_balance.py L829–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L829-L858) `StockBalanceReport.get_item_alt_uom_map`

---

<a id="e-stk-rpt-2-153"></a>

### E-STK-RPT-2-153 · Variant attribute values in Stock Balance

`report` · trigger `called-by:StockBalanceReport.prepare_new_data` · applies to Stock Balance, Item Variant Attribute · confidence high

Attribute values are mapped per item and merged into each row. The item restriction is taken from the rows built so far, which at this point are none, so all attribute records are read.

**Evidence** [stock_balance.py L884–905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L884-L905) `StockBalanceReport.get_variant_values_for`; [stock_balance.py L447–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L447-L453) `StockBalanceReport.prepare_new_data`

---

<a id="e-stk-rpt-2-154"></a>

### E-STK-RPT-2-154 · Ageing figures on a Stock Balance row

`calculation` · trigger `called-by:StockBalanceReport.prepare_new_data` · applies to Stock Balance · confidence high

A row's age figures come from the ageing queue of its item and warehouse: average age and the age in days of the oldest and newest dated slot at the To Date, all 0 without a queue. The ordered queue is kept on the row.

**Evidence** [stock_balance.py L942–966](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L942-L966) `StockBalanceReport.get_row_stock_ageing_data`; [stock_balance.py L954–966](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L954-L966) `get_stock_ageing_data`

---

<a id="e-stk-rpt-2-155"></a>

### E-STK-RPT-2-155 · Stock balance rows without any figure are dropped

`report` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map_for_current_period, StockBalanceSnapshotReport.prepare_item_warehouse_map_for_current_period, Warehouse Wise Item Balance Age and Value report` · applies to Stock Balance report, Warehouse Wise Item Balance Age and Value report · confidence high

`filter_items_with_no_transactions` looks at every balance row and every value in it except the inventory dimension fields that were passed in and the descriptive keys `item_code`, `warehouse`, `item_name`, `item_group`, `project`, `stock_uom`, `company` and `val_rate`. Each remaining value is rounded to the given float precision and written back into the row. A row in which all of these rounded values are zero is removed from the result after the whole map has been examined.

**Edge cases**

- A row with opening stock but no movement is kept because its opening and balance figures are not zero.
- The keys are removed after the loop, so the map is not changed while it is being walked.

**Evidence** [stock_balance.py L969–1004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L969-L1004) `filter_items_with_no_transactions`

---

<a id="e-stk-rpt-2-156"></a>

### E-STK-RPT-2-156 · Variant attribute names offered by the stock balance

`report` · trigger `called-by:StockBalanceReport.get_columns` · applies to Stock Balance report · confidence high

`get_variants_attributes` returns the names of all `Item Attribute` records, with no filter and no ordering of its own. The stock balance uses it to know which variant attribute columns to add.

**Evidence** [stock_balance.py L1007–1009](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L1007-L1009) `get_variants_attributes`; [stock_balance.py L762–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L762-L770) `StockBalanceReport.get_columns`

---

<a id="e-stk-rpt-2-157"></a>

### E-STK-RPT-2-157 · Snapshot stock balance is reached through the snapshot entry point

`integration` · trigger `report:Stock Balance (snapshot run)` · applies to Stock Balance report · confidence high

`execute_snapshot_report` is the entry point the framework uses when Stock Balance is run as a snapshot report. It first runs the date range check and then hands the filters to `execute` of the snapshot module, imported only at that moment. The shipped report definition has `snapshot_report` set to 0, so this path is used only where snapshot running is enabled for the report.

**Open questions**

- How the framework decides to call the snapshot entry point is outside this repository.

**Evidence** [stock_balance.py L55–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L55-L60) `execute_snapshot_report`; [stock_balance.json L1–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.json#L1-L30) `<module>`

---

<a id="e-stk-rpt-2-158"></a>

### E-STK-RPT-2-158 · Snapshot stock balance refuses ageing data and needs a completed sync

`validation` · trigger `api:snapshot run of Stock Balance` · applies to Stock Balance report · confidence high

The snapshot run is refused when the filter `show_stock_ageing_data` is set, because ageing needs live serial and batch lookups. It is then refused when there is no completed DuckDB sync of `Stock Ledger Entry`. Otherwise it opens a DuckDB connection on the sync file, runs the report with the creation time of that sync, and closes the connection even if the report fails.

**Refused when**

- Refused when stock ageing data is requested: the user is told to uncheck it or to turn off the snapshot option.
- Refused when no complete sync of the stock ledger exists: the user is told a DuckDB sync is needed.

**Evidence** [stock_balance_snapshot.py L122–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L122-L139) `execute`

**Tests cited** `TestStockBalanceSnapshot.test_ageing_columns_are_refused`, `TestStockBalanceSnapshot.test_requires_a_sync`

---

<a id="e-stk-rpt-2-159"></a>

### E-STK-RPT-2-159 · The snapshot report reuses the live report and remembers when the data was synced

`data-model` · trigger `called-by:execute (snapshot)` · applies to Stock Balance report · confidence high

`StockBalanceSnapshotReport` is a subclass of `StockBalanceReport`, so everything it does not override behaves as in the live report. Its constructor runs the live constructor and additionally keeps the DuckDB connection (`conn`) and the creation time of the sync (`synced_at`).

**Porting notes**

- Segment sums are added to the running balance in one step while the live report adds row by row, so the last shown digits can differ on large balances.

**Evidence** [stock_balance_snapshot.py L142–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L142-L155) `StockBalanceSnapshotReport.__init__`

---

<a id="e-stk-rpt-2-160"></a>

### E-STK-RPT-2-160 · A stock closing changed after the sync is not used as the snapshot opening

`calculation` · trigger `called-by:StockBalanceReport.prepare_opening_stock (snapshot)` · applies to Stock Balance report · confidence high

Before using a stored closing balance as opening, the snapshot run looks up the latest completed, submitted `Stock Closing Entry` of the company ending before the from date. When such an entry exists and its `modified` time is later than the sync, it returns no opening rows, so the whole ledger is read from the sync instead. Otherwise the live rule for closing balances applies, including its early exits.

**Edge cases**

- When the closing is rejected, `start_from` stays empty, so no lower date limit is applied to the ledger.

**Evidence** [stock_balance_snapshot.py L157–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L157-L164) `StockBalanceSnapshotReport.get_entries_from_stock_closing_balance`; [stock_closing_entry.py L651–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L651-L665) `StockClosing.get_last_stock_closing_entry`; [stock_balance.py L131–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L131-L154) `StockBalanceReport.get_entries_from_stock_closing_balance`

**Tests cited** `TestStockBalanceSnapshot.test_closing_after_the_sync_is_not_used`, `TestStockBalanceSnapshot.test_stock_closing_balance_is_the_opening`

---

<a id="e-stk-rpt-2-161"></a>

### E-STK-RPT-2-161 · Cancelled opening vouchers still count as opening in the snapshot

`calculation` · trigger `called-by:StockBalanceSnapshotReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance report, Stock Entry, Stock Reconciliation · confidence high

The snapshot run takes the live list of opening vouchers (submitted `Stock Entry` with `is_opening` equal to Yes and submitted `Stock Reconciliation` with `purpose` Opening Stock, posted up to the to date) and adds the cancelled ones (`docstatus` 2) that meet the same conditions. This is needed because a voucher cancelled after the sync still has ledger rows in the synced copy.

**Evidence** [stock_balance_snapshot.py L166–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L166-L179) `StockBalanceSnapshotReport.get_opening_vouchers`; [stock_balance.py L907–936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L907-L936) `StockBalanceReport.get_opening_vouchers`

**Tests cited** `TestStockBalanceSnapshot.test_opening_voucher_cancelled_after_the_sync_stays_opening`

---

<a id="e-stk-rpt-2-162"></a>

### E-STK-RPT-2-162 · Snapshot computation of current period balances

`report` · trigger `called-by:StockBalanceReport.run (snapshot)` · applies to Stock Balance report · confidence high

For the current period the snapshot run collects the opening vouchers, loads the ledger copy and counts serial number reconciliations. It then combines the individually replayed ledger rows with the pre-summed segments, orders them by `row_no`, passes them through `AdjustmentNetting` so that the rows of one Adjustment Entry become one net change, and applies each change in that order. Finally rows with no figures are removed, keeping the inventory dimension fields out of the zero test.

**Evidence** [stock_balance_snapshot.py L181–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L181-L193) `StockBalanceSnapshotReport.prepare_item_warehouse_map_for_current_period`

---

<a id="e-stk-rpt-2-163"></a>

### E-STK-RPT-2-163 · Ledger rows copied for the snapshot and how each is flagged

`calculation` · trigger `called-by:StockBalanceSnapshotReport.load_ledger` · applies to Stock Balance report · confidence high

The snapshot copies into a temporary table the synced ledger rows that match the report conditions and belong to an allowed item, numbered by `posting_datetime` and then `creation`. A row counts as opening when its posting date is before the from date, or it belongs to an opening `Stock Entry`, or to an opening `Stock Reconciliation`. A row is marked for individual replay when it is a `Stock Reconciliation` row, or its quantity is negative and smaller in size than one unit of the float precision, or its value difference is negative and smaller than that unit; only these rows keep their ledger name.

**Formula**

unit = 10 ^ -float_precision

**Evidence** [stock_balance_snapshot.py L42–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L42-L65) `<module>`; [stock_balance_snapshot.py L201–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L201-L222) `StockBalanceSnapshotReport.load_ledger`

**Tests cited** `TestStockBalanceSnapshot.test_small_negative_amounts_keep_the_live_rounding`

---

<a id="e-stk-rpt-2-164"></a>

### E-STK-RPT-2-164 · Grouping key of dimensions and full columns for replayed rows

`calculation` · trigger `called-by:StockBalanceSnapshotReport.load_ledger` · applies to Stock Balance report · confidence high

For grouping, each copied row gets a `dimension_key` made of the non-empty values of the grouped inventory dimensions, or nothing when no dimension is grouped. All dimension columns are copied as well. A second temporary table adds, for the replayed rows only, the remaining fields the live calculation reads, such as voucher, batch, serial and bundle fields, balances after the transaction and the item details.

**Evidence** [stock_balance_snapshot.py L203–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L203-L223) `StockBalanceSnapshotReport.load_ledger`; [stock_balance_snapshot.py L67–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L67-L77) `<module>`

**Tests cited** `TestStockBalanceSnapshot.test_sparse_inventory_dimensions_group_like_the_live_key`

---

<a id="e-stk-rpt-2-165"></a>

### E-STK-RPT-2-165 · Items taken into the snapshot

`report` · trigger `called-by:StockBalanceSnapshotReport.load_ledger` · applies to Stock Balance report · confidence high

The snapshot first finds the distinct item codes of ledger rows that match the report conditions, narrowed to the selected item codes when the item filter is set. It then reads those items from the live database in batches of `BATCH_SIZE` 1000, applying the live item filters, and registers name, item group, stock unit, item name and `has_serial_no` as the item table of the snapshot. Ledger rows of items not registered are left out by the join.

**Evidence** [stock_balance_snapshot.py L225–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L225-L237) `StockBalanceSnapshotReport.register_items`; [stock_balance_snapshot.py L239–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L239-L244) `StockBalanceSnapshotReport.get_ledger_item_codes`; [stock_balance_snapshot.py L22–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L22-L40) `<module>`; [stock_balance_snapshot.py L61–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L61-L63) `<module>`; [stock_balance.py L617–628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L617-L628) `StockBalanceReport.apply_items_filters`

---

<a id="e-stk-rpt-2-166"></a>

### E-STK-RPT-2-166 · Ledger conditions of the snapshot

`report` · trigger `called-by:StockBalanceSnapshotReport.load_ledger` · applies to Stock Balance report · confidence high

The snapshot reads ledger rows with `docstatus` below 2, not cancelled and posted on or before the to date. A lower date limit from the stock closing (`start_from`) is applied only when such a closing was used and `ignore_closing_balance` is not set. Company, the allowed warehouses (when a warehouse or warehouse type filter is set) and the selected values of each inventory dimension are applied when given.

**Edge cases**

- An empty list of allowed warehouses is still applied and yields no rows.

**Evidence** [stock_balance_snapshot.py L246–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L246-L267) `StockBalanceSnapshotReport.get_conditions`

**Tests cited** `TestStockBalanceSnapshot.test_cancelled_entries_are_ignored`, `TestStockBalanceSnapshot.test_item_and_warehouse_filters`

---

<a id="e-stk-rpt-2-167"></a>

### E-STK-RPT-2-167 · Inventory dimensions added after the sync read as empty

`defaulting` · trigger `called-by:StockBalanceSnapshotReport.load_ledger and get_conditions` · applies to Stock Balance report · confidence high

Each inventory dimension is mapped to its column of the synced `Stock Ledger Entry` table. A dimension that was added after the sync has no column there and is read as an empty value, so it never groups a row and a filter on it matches nothing.

**Evidence** [stock_balance_snapshot.py L269–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L269-L276) `StockBalanceSnapshotReport.dimension_columns`; [stock_balance_snapshot.py L262–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L262-L265) `StockBalanceSnapshotReport.get_conditions`

**Tests cited** `TestStockBalanceSnapshot.test_inventory_dimension_added_after_the_sync`

---

<a id="e-stk-rpt-2-168"></a>

### E-STK-RPT-2-168 · Warehouses allowed in the snapshot

`report` · trigger `called-by:StockBalanceSnapshotReport.get_conditions` · applies to Stock Balance report · confidence high

Without a `warehouse` and without a `warehouse_type` filter no warehouse restriction is applied. Otherwise the allowed warehouses are read from the live `Warehouse` table by running the live warehouse filters over it: the selected warehouses with their descendants, and the warehouse type.

**Evidence** [stock_balance_snapshot.py L278–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L278-L286) `StockBalanceSnapshotReport.get_warehouses`; [stock_balance.py L600–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L600-L615) `StockBalanceReport.apply_warehouse_filters`; [warehouse.py L382–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L382-L414) `apply_warehouse_filter`

---

<a id="e-stk-rpt-2-169"></a>

### E-STK-RPT-2-169 · Dimensions that become part of the snapshot grouping

`report` · trigger `called-by:StockBalanceSnapshotReport.load_ledger` · applies to Stock Balance report · confidence high

An inventory dimension is grouped on when its own filter is set or when `show_dimension_wise_stock` is set. These are the dimensions that the grouping key adds after item and warehouse, leaving out empty values.

**Evidence** [stock_balance_snapshot.py L288–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L288-L294) `StockBalanceSnapshotReport.get_grouped_dimensions`; [stock_balance.py L578–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L578-L588) `StockBalanceReport.get_group_by_key`

---

<a id="e-stk-rpt-2-170"></a>

### E-STK-RPT-2-170 · Previous quantity of serial item reconciliations in the snapshot

`calculation` · trigger `called-by:StockBalanceSnapshotReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance report, Stock Reconciliation · confidence high

Among the replayed rows, the snapshot takes the `Stock Reconciliation` rows of items with `has_serial_no` whose voucher line (`voucher_detail_no`) has exactly one ledger row. For each such `Stock Reconciliation Item` that has both a non-zero `qty` and a non-zero `current_qty`, the current quantity is remembered, to be deducted from the opening quantity when the row is applied. With no such rows nothing is read.

**Evidence** [stock_balance_snapshot.py L79–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L79-L85) `<module>`; [stock_balance_snapshot.py L296–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L296-L308) `StockBalanceSnapshotReport.prepare_stock_reco_voucher_wise_count`

---

<a id="e-stk-rpt-2-171"></a>

### E-STK-RPT-2-171 · Ordinary movements are summed per segment between replayed rows

`calculation` · trigger `called-by:StockBalanceSnapshotReport.get_segments_sql` · applies to Stock Balance report · confidence high

Rows that are not replayed are summed per item, warehouse, `dimension_key` and segment, where the segment number is the count of replayed rows of that item and warehouse up to the row. Opening quantity and value take the rows flagged as opening. The other rows add non-negative quantities to the in quantity and negative ones, sign removed, to the out quantity, and likewise for value. Balance quantity and value are the sums of all rows, and the segment takes the smallest `row_no` of its rows as its position.

**Formula**

in_qty = sum of non-opening actual_qty &gt;= 0; out_qty = sum of -actual_qty &lt; 0; bal_qty = sum of actual_qty

**Evidence** [stock_balance_snapshot.py L99–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L99-L119) `<module>`

**Tests cited** `TestStockBalanceSnapshot.test_ordinary_movements_are_summed_in_duckdb`, `TestStockBalanceSnapshot.test_stock_reconciliation_resets_the_balance`

---

<a id="e-stk-rpt-2-172"></a>

### E-STK-RPT-2-172 · Descriptive values of a segment come from its last row

`calculation` · trigger `called-by:StockBalanceSnapshotReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance report · confidence high

For every segment the company, the valuation rate and each inventory dimension value are taken from the row with the largest `row_no`, even when that value is empty.

**Evidence** [stock_balance_snapshot.py L310–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L310-L314) `StockBalanceSnapshotReport.get_segments_sql`; [stock_balance_snapshot.py L40–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L40-L40) `<module>`

---

<a id="e-stk-rpt-2-173"></a>

### E-STK-RPT-2-173 · Applying a replayed row or a segment to its balance row

`calculation` · trigger `called-by:StockBalanceSnapshotReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance report · confidence high

Each change is assigned to its grouping key, and a zeroed balance row is created for a new key. A replayed ledger row goes through the live row calculation. A segment adds its balance quantity and value to the separate whole item and warehouse balance when dimension-wise stock is shown, adds its eight movement figures to the row, and overwrites the valuation rate and dimension values with its own.

**Evidence** [stock_balance_snapshot.py L316–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L316-L333) `StockBalanceSnapshotReport.apply_change`; [stock_balance_snapshot.py L29–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L29-L38) `<module>`; [stock_balance.py L539–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L539-L549) `StockBalanceReport.get_item_warehouse_balance`

---

<a id="e-stk-rpt-2-174"></a>

### E-STK-RPT-2-174 · Latest valuation rate per item and warehouse from the synced ledger

`calculation` · trigger `called-by:StockBalanceReport.set_pool_rate_on_dimension_rows (snapshot)` · applies to Stock Balance report · confidence high

For the item and warehouse pairs of the given rows, the snapshot takes the `valuation_rate` of the latest uncancelled synced ledger row posted on or before the to date, latest by `posting_datetime`, then `creation`, then name. With no rows the result is empty. The live report calls this only when dimension-wise stock is shown or a dimension filter is set.

**Evidence** [stock_balance_snapshot.py L335–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L335-L345) `StockBalanceSnapshotReport.get_latest_valuation_rates`; [stock_balance_snapshot.py L89–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L89-L97) `<module>`; [stock_balance.py L261–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L261-L278) `StockBalanceReport.set_pool_rate_on_dimension_rows`

---

<a id="e-stk-rpt-2-175"></a>

### E-STK-RPT-2-175 · Snapshot query results are returned as field dictionaries

`data-model` · trigger `called-by:snapshot queries` · applies to Stock Balance report · confidence high

`run_sql` executes a query on the DuckDB connection with its parameters and returns every row as a mapping from column name to value, so the snapshot rows can be processed by the same code as live ledger rows.

**Evidence** [stock_balance_snapshot.py L347–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L347-L350) `StockBalanceSnapshotReport.run_sql`

---

<a id="e-stk-rpt-2-176"></a>

### E-STK-RPT-2-176 · Stock Ledger report checks and empty results

`report` · trigger `report:Stock Ledger, called-by:Negative Batch Report execute` · applies to Stock Ledger report · confidence high

The report refuses a from date later than the to date and shows a notice when a submitted `Repost Item Valuation` is queued or in progress. It builds the columns, resolves the item list and applies the warehouse permissions. It returns the columns with no rows when the item list was restricted and is empty, or when the permitted warehouses leave nothing to show.

**Refused when**

- Refused when the from date is later than the to date.

**Evidence** [stock_ledger.py L26–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L26-L36) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [utils.py L776–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L776-L783) `is_reposting_item_valuation_in_progress`; [negative_batch_report.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L8-L8) `<module>`

**Tests cited** `TestStockLedgerReport.test_rejects_reversed_date_range`

---

<a id="e-stk-rpt-2-177"></a>

### E-STK-RPT-2-177 · Which opening row the stock ledger shows

`report` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

The report picks one of three opening calculations. With a `batch_no` filter the batch opening is used. Otherwise, when an inventory dimension filter (or a project filter handled as a dimension) is set, the dimension opening is computed per item and warehouse and summed into one row. Otherwise the plain item and warehouse opening is used. Any opening row is placed first in the data.

**Evidence** [stock_ledger.py L38–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L38-L71) `execute`

---

<a id="e-stk-rpt-2-178"></a>

### E-STK-RPT-2-178 · Stock ledger running figures start from the opening row

`calculation` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

The running quantity and stock value start from the first opening row, or from zero without one. With a batch filter and a non-zero opening quantity they also seed the running balance of that batch. Dimension openings seed one running quantity and value per combination of the selected dimension values, item and warehouse.

**Evidence** [stock_ledger.py L73–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L73-L83) `execute`; [stock_ledger.py L201–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L201-L207) `set_opening_row_for_inv_dimension`

---

<a id="e-stk-rpt-2-179"></a>

### E-STK-RPT-2-179 · Bundle lines are read only for the batch filter or the segregated view

`report` · trigger `report:Stock Ledger` · applies to Stock Ledger report, Serial and Batch Bundle · confidence high

Serial and batch bundle lines are loaded only when `segregate_serial_batch_bundle` or `batch_no` is set. The lines of all bundles named by the listed ledger rows are read ordered by bundle and line number, limited to the filtered batch when one is chosen, and grouped by bundle. Without any bundle nothing is read.

**Evidence** [stock_ledger.py L59–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L59-L63) `execute`; [stock_ledger.py L276–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L276-L299) `get_serial_batch_bundle_details`

---

<a id="e-stk-rpt-2-180"></a>

### E-STK-RPT-2-180 · A row of a filtered batch keeps only that batch quantity and value

`calculation` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

When bundle lines were loaded but the view is not segregated, the row quantity (`actual_qty`) and value difference are replaced by the sums over the loaded bundle lines, because a bundle can contain other batches.

**Evidence** [stock_ledger.py L155–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L155-L158) `set_bundle_qty_and_value`; [stock_ledger.py L89–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L89-L92) `execute`

---

<a id="e-stk-rpt-2-181"></a>

### E-STK-RPT-2-181 · Segregated view splits a ledger row into one line per bundle line

`report` · trigger `called-by:execute` · applies to Stock Ledger report · confidence high

In the segregated view a ledger row with bundle lines is replaced by one line per bundle line. Each line shows its quantity as in or out quantity, an outgoing rate of value divided by quantity for outward lines, and the incoming rate only for inward lines. Balance quantity and value start at the row balance before the transaction and advance line by line; the average rate is balance value over balance quantity, or 0.

**Edge cases**

- The split lines skip the later per row steps for dimension balances, in and out quantities and reconciliation handling.

**Formula**

balance qty = balance before + line qty; balance value = value before + line value difference

**Evidence** [stock_ledger.py L229–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L229-L273) `get_segregated_bundle_entries`; [stock_ledger.py L93–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L93-L98) `execute`

**Tests cited** `TestStockLedgerReport.test_batch_rows_show_the_batch_valuation_rate`, `TestStockLedgerReport.test_include_uom_works_with_segregated_bundles`

---

<a id="e-stk-rpt-2-182"></a>

### E-STK-RPT-2-182 · Segregated lines under a batch filter show the batch running balance

`calculation` · trigger `called-by:get_segregated_bundle_entries` · applies to Stock Ledger report · confidence high

With a `batch_no` filter, each bundle line with a batch adds its quantity and value to a running total for that batch, and the line shows that total as its balance quantity and stock value instead of the item balance.

**Evidence** [stock_ledger.py L248–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L248-L260) `get_segregated_bundle_entries`

---

<a id="e-stk-rpt-2-183"></a>

### E-STK-RPT-2-183 · Running balance by inventory dimension

`calculation` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

When dimension filters are set, every ledger row adds its quantity and value difference to a running total keyed by the selected dimension values, item and warehouse, starting at zero for a new key. The row balance quantity and stock value are replaced by that total.

**Evidence** [stock_ledger.py L210–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L210-L226) `set_balance_value_for_inv_dimesion`; [stock_ledger.py L100–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L100-L101) `execute`

---

<a id="e-stk-rpt-2-184"></a>

### E-STK-RPT-2-184 · Running balance of a batch without bundles

`calculation` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

With a `batch_no` filter the balance is accumulated by the report: the row quantity, rounded to the system float precision, and the value difference are added to the running figures, and rows with their own `batch_no` also add to a total for that batch, which supplies the quantity in the segregated view. A `Stock Reconciliation` row with zero quantity resets both figures to the balance stored on the ledger row. The average rate is running value over running quantity, or 0.

**Formula**

valuation_rate = stock_value / actual_qty when actual_qty is not zero

**Evidence** [stock_ledger.py L103–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L103-L126) `execute`; [stock_ledger.py L59–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L59-L59) `execute`

---

<a id="e-stk-rpt-2-185"></a>

### E-STK-RPT-2-185 · In quantity, out quantity and outgoing rate of a ledger line

`calculation` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

Each line shows the positive part of its quantity as in quantity and the negative part, with its sign, as out quantity. An outward line shows as outgoing rate the value difference divided by the quantity and shows an incoming rate of 0. A further branch for reconciliation rows with negative quantity can never run, because negative quantities are already handled by the first branch.

**Evidence** [stock_ledger.py L128–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L128-L135) `execute`

**Tests cited** `TestStockLedgerReport.test_in_out_quantities_and_running_balance`

---

<a id="e-stk-rpt-2-186"></a>

### E-STK-RPT-2-186 · Change shown for a reconciliation that records no quantity

`calculation` · trigger `report:Stock Ledger` · applies to Stock Ledger report, Stock Reconciliation · confidence high

For a `Stock Reconciliation` line with zero quantity, the change is the balance after the row minus the previous balance, taken from the previous listed line of the same item and warehouse, or from the ledger when there is none. A positive change is shown as in quantity and a negative one, with its sign, as out quantity.

**Evidence** [stock_ledger.py L137–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L137-L145) `execute`; [stock_ledger.py L161–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L161-L168) `set_reconciliation_in_out_qty`

**Tests cited** `TestStockLedgerReport.test_reconciliation_first_in_the_range_shows_its_change`

---

<a id="e-stk-rpt-2-187"></a>

### E-STK-RPT-2-187 · Balance quantity before a ledger row

`calculation` · trigger `called-by:set_reconciliation_in_out_qty` · applies to Stock Ledger report · confidence high

The previous balance is the `qty_after_transaction` of the latest uncancelled ledger row of the same item and warehouse that is earlier in posting time, or has the same posting time and an earlier creation. Without such a row it is 0.

**Evidence** [stock_ledger.py L171–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L171-L190) `get_qty_before_entry`

---

<a id="e-stk-rpt-2-188"></a>

### E-STK-RPT-2-188 · Extra columns for an included unit of measure

`report` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

When `include_uom` is given, each ledger line carries the conversion factor of its item for that unit. After the rows are built, a new column is added next to every convertible column: rates are multiplied by the factor and quantities divided by it, and a missing factor leaves the cell empty. Without the unit nothing is added.

**Evidence** [stock_ledger.py L146–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L146-L152) `execute`; [utils.py L678–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L678-L724) `update_included_uom_in_report`

**Tests cited** `TestStockLedgerReport.test_outgoing_rate_in_the_include_uom_keeps_the_full_rate`

---

<a id="e-stk-rpt-2-189"></a>

### E-STK-RPT-2-189 · Conversion factor used on the opening row

`calculation` · trigger `called-by:execute` · applies to Stock Ledger report · confidence high

The opening row is converted to the included unit only when exactly one item is selected and that item is among the item details; its conversion factor is used, and in every other case the factor is 0, which leaves the converted cells of the opening row empty.

**Evidence** [stock_ledger.py L193–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L193-L198) `get_opening_conversion_factor`; [stock_ledger.py L68–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L68-L71) `execute`; [utils.py L708–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L708-L714) `update_included_uom_in_report`

**Tests cited** `TestStockLedgerReport.test_opening_row_is_converted_to_the_include_uom`

---

<a id="e-stk-rpt-2-190"></a>

### E-STK-RPT-2-190 · Stock Ledger columns

`report` · trigger `report:Stock Ledger, called-by:get_stock_ledger_preview` · applies to Stock Ledger report, Stock Ledger Entry preview · confidence high

The columns are date, item, item name, stock unit, one link column per inventory dimension, in quantity, out quantity, balance quantity, warehouse, item group, brand, description, incoming rate, average balance rate, outgoing rate, balance value, value change, voucher type, voucher number, bundle, batch, serial number, project and company. The average and outgoing rate columns take their type from `valuation_field_type` and format as company currency only when it is Currency. The bundle, batch and serial columns are hidden unless `segregate_serial_batch_bundle` is set. The same column list is reused by the stock ledger preview of an unsaved transaction.

**Evidence** [stock_ledger.py L302–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L302-L400) `get_columns`; [stock_ledger.py L401–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L401-L475) `get_columns`; [stock_controller.py L2964–3005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2964-L3005) `get_stock_ledger_preview`

---

<a id="e-stk-rpt-2-191"></a>

### E-STK-RPT-2-191 · Ledger rows listed by the Stock Ledger

`report` · trigger `report:Stock Ledger, called-by:Available Serial No report` · applies to Stock Ledger report · confidence high

The report lists uncancelled ledger rows with `docstatus` below 2 whose posting time lies from the start of the from date to the last microsecond of the to date, ordered by posting time and then creation. Item list, `voucher_no`, `project`, `company` and the inventory dimension values are applied when given, dimension fields being selected as well; a filter that is itself a dimension field is applied only as a dimension. Warehouses include their descendants.

**Edge cases**

- Permissions on the ledger itself are not applied by this query; the callers narrow items and warehouses first.

**Evidence** [stock_ledger.py L478–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L478-L524) `get_stock_ledger_entries`; [stock_ledger.py L536–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L536-L538) `get_stock_ledger_entries`; [warehouse.py L382–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L382-L414) `apply_warehouse_filter`; [available_serial_no.py L13–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L13-L17) `<module>`

---

<a id="e-stk-rpt-2-192"></a>

### E-STK-RPT-2-192 · Batch filter on the listed ledger rows

`report` · trigger `called-by:get_stock_ledger_entries` · applies to Stock Ledger report · confidence high

With a `batch_no` filter a row is listed when it names that batch directly or uses one of the bundles that contain it. Those bundles are the submitted batch bundles with a voucher number that have a line with the batch. With no such bundle only the direct batch field is matched.

**Evidence** [stock_ledger.py L526–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L526-L534) `get_stock_ledger_entries`; [stock_ledger.py L541–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L541-L558) `get_serial_and_batch_bundles`

---

<a id="e-stk-rpt-2-193"></a>

### E-STK-RPT-2-193 · Inventory dimension field names

`data-model` · trigger `called-by:get_stock_ledger_entries and get_opening_balance` · applies to Stock Ledger report · confidence high

The inventory dimension filters and columns of the ledger use the `fieldname` of every configured inventory dimension.

**Evidence** [stock_ledger.py L561–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L561-L562) `get_inventory_dimension_fields`

---

<a id="e-stk-rpt-2-194"></a>

### E-STK-RPT-2-194 · Items selected for the Stock Ledger

`permission` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

Selected item codes take precedence over the other item filters. Without them a `brand` (one or a list) and an `item_group` with its sub-groups narrow the items. When at least one of these applies, the matching items are read with the user permissions on `Item`, and an empty result ends the report without rows. With no item filter at all the item list is left unrestricted.

**Evidence** [stock_ledger.py L565–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L565-L590) `get_items`; [stock_ledger.py L31–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L31-L33) `execute`

**Tests cited** `TestStockLedgerReport.test_item_group_filter_lists_only_permitted_items`, `TestStockLedgerReport.test_filters_to_requested_item_only`

---

<a id="e-stk-rpt-2-195"></a>

### E-STK-RPT-2-195 · Item details added to ledger lines

`report` · trigger `report:Stock Ledger, called-by:Available Serial No report` · applies to Stock Ledger report · confidence high

For the selected items, or else the items found in the listed rows, the report reads name, item name, description, item group, brand and stock unit, and with `include_uom` also the conversion factor of that unit from `UOM Conversion Detail`, keeping the first row per item. These values are copied onto each ledger line.

**Evidence** [stock_ledger.py L593–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L593-L621) `get_item_details`; [stock_ledger.py L86–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L86-L89) `execute`

---

<a id="e-stk-rpt-2-196"></a>

### E-STK-RPT-2-196 · Unused text condition builder of the stock ledger

`report` · trigger `no caller in the report` · applies to Stock Ledger report · confidence high

`get_sle_conditions` builds a text condition for warehouse, voucher number, batch, project and inventory dimension filters. The code marks it as unused, and the report builds its query without it.

**Evidence** [stock_ledger.py L624–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L624-L642) `get_sle_conditions`

---

<a id="e-stk-rpt-2-197"></a>

### E-STK-RPT-2-197 · Batch opening is zero for a batch of an unreadable item

`permission` · trigger `called-by:execute when batch_no is set` · applies to Stock Ledger report · confidence high

When the batch belongs to an item the user may not read, the opening row shows zero quantity, rate and value and no ledger figures are read.

**Evidence** [stock_ledger.py L645–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L645-L653) `get_opening_balance_from_batch`

---

<a id="e-stk-rpt-2-198"></a>

### E-STK-RPT-2-198 · Batch opening balance from ledger rows and bundle lines

`calculation` · trigger `called-by:execute when batch_no is set` · applies to Stock Ledger report · confidence high

The batch opening sums quantity and value difference of submitted, uncancelled ledger rows of the company posted before the from date that name the batch, narrowed to the selected items and to the selected warehouses with their descendants. To this is added the sum over bundle lines of the batch with `docstatus` 1 joined to uncancelled ledger rows before the from date, under the same warehouse, item and company filters. Missing values count as 0, and the average rate is value over quantity when the combined quantity is not zero.

**Formula**

opening qty = ledger rows naming the batch + bundle lines of the batch; rate = value / qty

**Evidence** [stock_ledger.py L655–731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L655-L731) `get_opening_balance_from_batch`

**Tests cited** `TestStockLedgerReport.test_batch_opening_includes_the_warehouses_of_a_group`

---

<a id="e-stk-rpt-2-199"></a>

### E-STK-RPT-2-199 · Plain opening needs item, warehouse and from date

`report` · trigger `report:Stock Ledger, called-by:Available Serial No report` · applies to Stock Ledger report · confidence high

No plain opening row is produced unless an item, a warehouse and a from date are all given, or when the warehouse selection resolves to nothing. A single item code is treated as a list of one.

**Evidence** [stock_ledger.py L734–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L734-L744) `get_opening_balance`

---

<a id="e-stk-rpt-2-200"></a>

### E-STK-RPT-2-200 · Opening Stock reconciliations on the from date belong to the opening

`calculation` · trigger `called-by:get_opening_balance` · applies to Stock Ledger report, Stock Reconciliation · confidence high

Reconciliations with `purpose` Opening Stock that have uncancelled ledger rows for the selected items and warehouses dated exactly on the from date are removed from the listed rows and counted in the opening balance instead.

**Evidence** [stock_ledger.py L746–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L746-L773) `get_opening_balance`

**Tests cited** `TestStockLedgerReport.test_opening_stock_reconciliation_on_from_date_non_midnight_time`

---

<a id="e-stk-rpt-2-201"></a>

### E-STK-RPT-2-201 · Plain opening takes the last balance of every item and warehouse

`calculation` · trigger `called-by:get_opening_balance` · applies to Stock Ledger report · confidence high

For each selected item and warehouse the latest ledger row before the from date (or an included opening reconciliation) is taken, latest by posting time, creation and name, after filtering by `voucher_no`, `project`, `company` and dimension values. Their balance quantities and stock values are summed, a missing result counting as 0, and the opening rate is total value over total quantity, or 0.

**Formula**

opening qty = sum over item-warehouse of last qty_after_transaction

**Evidence** [stock_ledger.py L775–822](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L775-L822) `get_opening_balance`

**Tests cited** `TestStockLedgerReport.test_multi_warehouse_opening_balance_aggregation`, `TestStockLedgerReport.test_tied_creation_terminal_sle_is_not_summed_twice`

---

<a id="e-stk-rpt-2-202"></a>

### E-STK-RPT-2-202 · Warehouse user permissions restrict the Stock Ledger

`permission` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

When the user has no warehouse permission applying to `Stock Ledger Entry`, nothing is changed. Otherwise the permitted warehouses, intersected with the selected ones and their descendants when a warehouse filter is set, are reduced to non-group warehouses and replace the warehouse filter. When none remain the report returns no rows.

**Evidence** [stock_ledger.py L825–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L825-L839) `apply_permitted_warehouses`

**Tests cited** `TestStockLedgerReport.test_opening_of_a_warehouse_the_user_may_not_read_is_hidden`

---

<a id="e-stk-rpt-2-203"></a>

### E-STK-RPT-2-203 · Group warehouses expand to their descendants

`report` · trigger `called-by:get_opening_balance_from_batch, get_opening_balance, apply_permitted_warehouses, get_opening_balance_for_inv_dimension` · applies to Stock Ledger report · confidence high

Selected warehouse names are expanded to every warehouse whose tree bounds `lft` and `rgt` lie within those of a selected one. An empty selection gives an empty list, and names that match nothing are returned as given.

**Evidence** [stock_ledger.py L842–866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L842-L866) `get_matching_warehouses`

---

<a id="e-stk-rpt-2-204"></a>

### E-STK-RPT-2-204 · Text warehouse condition helper

`report` · trigger `called-by:get_sle_conditions` · applies to Stock Ledger report · confidence high

`get_warehouse_condition` returns an empty text without warehouses or when none is found, and otherwise a condition that the ledger warehouse lies within the tree bounds of any selected warehouse.

**Evidence** [stock_ledger.py L869–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L869-L896) `get_warehouse_condition`

---

<a id="e-stk-rpt-2-205"></a>

### E-STK-RPT-2-205 · Item group condition including sub-groups

`report` · trigger `called-by:get_items, Gross Profit report, Product Bundle Balance report, Itemwise Recommended Reorder Level report` · applies to Stock Ledger report, gross profit, product bundle balance and reorder level reports · confidence high

`get_item_group_condition` restricts items to those whose group lies within the tree bounds of the given `Item Group`, itself included. An unknown group gives no condition. With a query table it returns a query condition and otherwise a text condition.

**Evidence** [stock_ledger.py L899–915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L899-L915) `get_item_group_condition`; [gross_profit.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L20-L20) `<module>`; [product_bundle_balance.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L15-L15) `<module>`; [itemwise_recommended_reorder_level.py L72–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.py#L72-L72) `get_item_info`

---

<a id="e-stk-rpt-2-206"></a>

### E-STK-RPT-2-206 · Opening per item and warehouse under dimension filters

`calculation` · trigger `called-by:execute` · applies to Stock Ledger report · confidence high

With dimension filters the opening sums quantity and value difference of uncancelled ledger rows posted before the from date, per item and warehouse, limited to the dimension values, the company and the selected warehouses with their descendants. Items are the selected list, or else all items the user is permitted to read. Without a from date there is no opening.

**Evidence** [stock_ledger.py L918–957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L918-L957) `get_opening_balance_for_inv_dimension`

**Tests cited** `TestStockLedgerReport.test_project_opening_counts_only_permitted_items`

---

<a id="e-stk-rpt-2-207"></a>

### E-STK-RPT-2-207 · Single opening row of a dimension filtered ledger

`calculation` · trigger `called-by:execute` · applies to Stock Ledger report · confidence high

The per item and warehouse openings are added into one opening row with total quantity, total value and a rate of value over quantity, or 0 when the quantity is zero. Without openings the row is empty.

**Evidence** [stock_ledger.py L960–973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L960-L973) `get_inv_dimension_opening_row`

---

<a id="e-stk-rpt-2-208"></a>

### E-STK-RPT-2-208 · Which filters are treated as dimension filters

`report` · trigger `called-by:execute` · applies to Stock Ledger report · confidence high

Every inventory dimension whose filter has a value is treated as a dimension filter. A `project` filter is treated the same way when no `Inventory Dimension` has Project as its reference document.

**Evidence** [stock_ledger.py L976–987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L976-L987) `get_inv_dimension_wise_value`

---

<a id="e-stk-rpt-2-209"></a>

### E-STK-RPT-2-209 · Cancelled voucher report checks its filters and lists rows

`report` · trigger `report:Stock Ledger Entries of Cancelled Vouchers` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

The report refuses a from date later than the to date and a missing `company`, then checks that the user may see that company. It returns its columns and the ledger rows that are still active although their voucher is cancelled. It is available to the roles Stock Manager and System Manager.

**Refused when**

- Refused when the from date is later than the to date.
- Refused when no company is selected.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L11–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L11-L20) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [stock_ledger_entries_of_cancelled_vouchers.json L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.json#L1-L32) `<module>`

---

<a id="e-stk-rpt-2-210"></a>

### E-STK-RPT-2-210 · Company permission of the cancelled voucher report

`permission` · trigger `called-by:execute` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

When the user permissions restrict the `company` link of `Stock Ledger Entry` and the chosen company is not among the allowed values, the report is refused with a permission error. Without such a restriction any company is accepted.

**Refused when**

- Refused with a permission error when the chosen company is outside the user permissions.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L23–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L23-L29) `validate_company_permission`

---

<a id="e-stk-rpt-2-211"></a>

### E-STK-RPT-2-211 · User permission values that apply to stock ledger rows

`permission` · trigger `called-by:validate_company_permission and apply_filters` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

For every link field of `Stock Ledger Entry` that does not ignore user permissions, the allowed values are the user's permitted records of the linked type whose permission applies to all documents or specifically to `Stock Ledger Entry`. Fields without any such value are unrestricted, and a user without user permissions gets no restriction at all. The permissions are read directly because the report roles have no role permission on the ledger.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L32–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L32-L58) `get_allowed_values`

---

<a id="e-stk-rpt-2-212"></a>

### E-STK-RPT-2-212 · Columns of the cancelled voucher report

`report` · trigger `report:Stock Ledger Entries of Cancelled Vouchers` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

The columns are ledger entry, voucher type, voucher number, posting date, item, warehouse, quantity, stock value difference and the uncancelled serial and batch bundle.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L61–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L61-L123) `get_columns`

---

<a id="e-stk-rpt-2-213"></a>

### E-STK-RPT-2-213 · Cancelled voucher rows are collected per voucher type and sorted

`report` · trigger `report:Stock Ledger Entries of Cancelled Vouchers` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

Rows are collected separately for every voucher type concerned and then sorted by posting date and voucher number.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L126–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L126-L132) `get_data`

---

<a id="e-stk-rpt-2-214"></a>

### E-STK-RPT-2-214 · Voucher types inspected for cancelled vouchers

`report` · trigger `called-by:get_data` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

A selected `voucher_type` is the only type inspected. Otherwise the types are the distinct voucher types of the active ledger rows that pass the report filters. Types without a database table are dropped.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L135–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L135-L143) `get_voucher_types`

---

<a id="e-stk-rpt-2-215"></a>

### E-STK-RPT-2-215 · Active ledger rows of cancelled vouchers

`report` · trigger `called-by:get_data` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

For one voucher type the report joins active ledger rows to their voucher and keeps those whose voucher has `docstatus` 2. It also shows a submitted serial and batch bundle that matches the row voucher type, voucher number, voucher line, item and warehouse, when there is one.

**Edge cases**

- A voucher that no longer exists is not listed, because the voucher table is joined.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L146–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L146-L178) `get_uncancelled_entries`

---

<a id="e-stk-rpt-2-216"></a>

### E-STK-RPT-2-216 · Filters and user permission conditions on the cancelled voucher rows

`permission` · trigger `called-by:get_voucher_types and get_uncancelled_entries` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

Only rows with `is_cancelled` 0 are considered, narrowed by company, item, warehouse and the posting date range when given. Each user permission restriction on a ledger link field is added as a condition. When the system setting `apply_strict_user_permissions` is off, rows with that field empty are also allowed.

**Settings**

- System Settings `apply_strict_user_permissions`: when on, rows with an empty restricted field are excluded.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L181–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L181-L202) `apply_filters`

---

<a id="e-stk-rpt-2-217"></a>

### E-STK-RPT-2-217 · Repairing ledger rows of cancelled vouchers

`posting` · trigger `api:erpnext.stock.report.stock_ledger_entries_of_cancelled_vouchers.stock_ledger_entries_of_cancelled_vouchers.fix_uncancelled_entries` · applies to Stock Ledger Entries of Cancelled Vouchers report, Stock Ledger Entry · confidence high

The repair method is allowed only to Stock Manager and System Manager. It takes the selected rows, given as a list or JSON text, reduces them to distinct voucher type and number pairs and handles each. A voucher whose stored `docstatus` is not 2 is skipped without error. For the others the user permissions are checked and the voucher is repaired; a message then says the entries were cancelled and reposting queued, even when every voucher was skipped.

**Refused when**

- Refused when the user has neither of the two roles.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | n/a | n/a | all active ledger rows of the voucher are marked cancelled | no undo path in this method |

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L205–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L205-L223) `fix_uncancelled_entries`

---

<a id="e-stk-rpt-2-218"></a>

### E-STK-RPT-2-218 · The cancelled voucher report offers the repair on checked rows

`automation` · trigger `client` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

The report form has a button that sends the checked rows to the repair method after a confirmation and refreshes the report afterwards. With no row checked it refuses in the browser.

**Refused when**

- Refused in the browser when no row is checked.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.js L49–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.js#L49-L81) `<module>`

---

<a id="e-stk-rpt-2-219"></a>

### E-STK-RPT-2-219 · User permission check on every record the repair changes

`permission` · trigger `called-by:fix_uncancelled_entries` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

A user with no user permissions passes. Otherwise the voucher, every ledger row of the voucher and every serial and batch bundle that would be cancelled must each be permitted to the user; the first one that is not stops the request.

**Refused when**

- Refused with a permission error naming the voucher when any affected record is not permitted.

**Porting notes**

- The check runs voucher by voucher inside the loop, so a refusal can come after earlier vouchers were already repaired within the same request.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L226–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L226-L253) `validate_voucher_permission`

---

<a id="e-stk-rpt-2-220"></a>

### E-STK-RPT-2-220 · Cancelling the stale ledger rows of one voucher

`posting` · trigger `called-by:fix_uncancelled_entries` · applies to Stock Ledger Entries of Cancelled Vouchers report, Stock Ledger Entry · confidence high

The repair reads the active ledger rows of the voucher, ordered by posting time and creation; with none it does nothing. Otherwise all active rows of the voucher are marked cancelled with the current time and user, the voucher bundles are cancelled and later entries are queued for reposting. No reversing ledger rows are created.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | n/a | n/a | rows are flagged cancelled, no amounts are written | none |

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L256–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L256-L269) `fix_voucher`; [stock_ledger.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L429-L435) `set_as_cancel`

---

<a id="e-stk-rpt-2-221"></a>

### E-STK-RPT-2-221 · Which serial and batch bundles the repair cancels

`state` · trigger `called-by:validate_voucher_permission and cancel_serial_and_batch_bundles` · applies to Stock Ledger Entries of Cancelled Vouchers report, Serial and Batch Bundle · confidence high

The bundles are those of the same voucher type and number with a `docstatus` other than 0 that are either not yet flagged cancelled or still submitted. Bundles recorded under a different voucher type, such as a POS invoice or asset repair, are not included.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L272–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L272-L279) `get_bundles_to_cancel`

---

<a id="e-stk-rpt-2-222"></a>

### E-STK-RPT-2-222 · Bundles are cancelled directly and unlinked from the ledger

`state` · trigger `called-by:fix_voucher` · applies to Stock Ledger Entries of Cancelled Vouchers report, Serial and Batch Bundle · confidence high

Each affected bundle and its entry lines are set to cancelled with `docstatus` 2 by direct update, and ledger rows that point to these bundles lose the bundle link. Without bundles nothing is changed.

**Porting notes**

- The direct update skips the document events of the bundle.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L282–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L282-L301) `cancel_serial_and_batch_bundles`

---

<a id="e-stk-rpt-2-223"></a>

### E-STK-RPT-2-223 · Reposting queued after the repair

`automation` · trigger `called-by:fix_voucher` · applies to Stock Ledger Entries of Cancelled Vouchers report, Repost Item Valuation · confidence high

For every distinct item and warehouse among the cancelled rows, one `Repost Item Valuation` based on Item and Warehouse is created and submitted from the posting date and time of the earliest such row, with the row company. Permissions and link checks are ignored for that document.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L304–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L304-L325) `repost_future_entries`; [stock_controller.py L3315–3334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3315-L3334) `create_repost_item_valuation_entry`

---

<a id="e-stk-rpt-2-224"></a>

### E-STK-RPT-2-224 · Invariant check report returns annotated ledger rows

`report` · trigger `report:Stock Ledger Invariant Check` · applies to Stock Ledger Invariant Check report · confidence high

The report returns its columns and the active ledger rows of one item and warehouse, each annotated with consistency figures. It is offered to the System Manager role.

**Evidence** [stock_ledger_invariant_check.py L35–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L35-L38) `execute`; [stock_ledger_invariant_check.py L41–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L41-L43) `get_data`; [stock_ledger_invariant_check.json L1–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.json#L1-L27) `<module>`

---

<a id="e-stk-rpt-2-225"></a>

### E-STK-RPT-2-225 · Ledger rows read by the invariant check

`report` · trigger `called-by:get_data` · applies to Stock Ledger Invariant Check report · confidence high

All uncancelled ledger rows of the selected item and warehouse are read, ordered by posting time and creation, with no date limit and no permission filtering.

**Evidence** [stock_ledger_invariant_check.py L46–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L46-L52) `get_stock_ledger_entries`; [stock_ledger_invariant_check.py L12–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L12-L32) `<module>`

---

<a id="e-stk-rpt-2-226"></a>

### E-STK-RPT-2-226 · Expected running quantity and value of the invariant check

`calculation` · trigger `called-by:get_data and Stock Ledger Variance get_data` · applies to Stock Ledger Invariant Check report, Stock Ledger Variance report · confidence high

Starting from the given opening row, or from zero, the check adds each row quantity and value difference to running totals. For a `Stock Reconciliation` row with no batch, no bundle and not an adjustment entry, the expected quantity is reset to the `qty` of its reconciliation line, or to the row balance when the line is not found. An outward row also gets a consumption rate of value difference over quantity.

**Formula**

balance_qty += actual_qty; balance_stock_value += stock_value_difference

**Evidence** [stock_ledger_invariant_check.py L55–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L55-L86) `add_invariant_check_fields`

---

<a id="e-stk-rpt-2-227"></a>

### E-STK-RPT-2-227 · Difference figures of the invariant check

`calculation` · trigger `called-by:get_data and Stock Ledger Variance get_data` · applies to Stock Ledger Invariant Check report, Stock Ledger Variance report · confidence high

Each row gets the stock value divided by the quantity after the transaction (empty when that quantity is zero), the quantity difference between the ledger balance and the expected one, the gap between the ledger valuation rate and that derived rate (empty when the derived rate is empty or zero), and the difference between the summed value differences and the ledger stock value.

**Formula**

difference_in_qty = qty_after_transaction - expected; diff_value_diff = summed differences - stock_value

**Evidence** [stock_ledger_invariant_check.py L88–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L88-L98) `add_invariant_check_fields`

---

<a id="e-stk-rpt-2-228"></a>

### E-STK-RPT-2-228 · Which rows the invariant check compares with a queue

`calculation` · trigger `called-by:add_invariant_check_fields` · applies to Stock Ledger Invariant Check report, Stock Ledger Variance report · confidence high

Queue figures are computed only when the item valuation method is not Moving Average and the row has no serial and batch bundle, no serial number and no batch that is valued batch-wise. The valuation method is that of the item for the warehouse company.

**Evidence** [stock_ledger_invariant_check.py L114–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L114-L120) `maintains_fifo_queue`; [stock_ledger_invariant_check.py L60–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L60-L71) `add_invariant_check_fields`; [stock_ledger_invariant_check.py L100–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L100-L101) `add_invariant_check_fields`

---

<a id="e-stk-rpt-2-229"></a>

### E-STK-RPT-2-229 · Queue totals and queue differences

`calculation` · trigger `called-by:add_invariant_check_fields` · applies to Stock Ledger Invariant Check report, Stock Ledger Variance report · confidence high

The lots of `stock_queue` are totalled into queue quantity and queue value, giving a queue rate that is empty when the quantity is zero. The differences to the ledger balance quantity, stock value and valuation rate are recorded. When the previous row also has a queue value, the change of queue value, each side rounded to the stock value precision, and its difference to the row value difference are recorded; otherwise they stay empty.

**Formula**

fifo_stock_diff = round(queue value) - round(previous queue value); fifo_difference_diff = fifo_stock_diff - stock_value_difference

**Evidence** [stock_ledger_invariant_check.py L123–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L123-L145) `add_fifo_fields`

---

<a id="e-stk-rpt-2-230"></a>

### E-STK-RPT-2-230 · When an invariant check row counts as correct

`validation` · trigger `called-by:add_invariant_check_fields and Stock Ledger Variance has_difference` · applies to Stock Ledger Invariant Check report, Stock Ledger Variance report · confidence high

A row is correct when the quantity difference and queue quantity difference round to zero at the float precision, the value difference, queue value difference and queue change difference round to zero at the stock value precision, and the absolute rate gap times the quantity after the transaction is below one unit of that precision. Missing figures count as zero; the queue rate difference is not part of the test.

**Formula**

abs(valuation_diff * qty_after_transaction) &lt; 1 / 10^currency_precision

**Evidence** [stock_ledger_invariant_check.py L148–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L148-L156) `is_sle_has_correct_data`; [stock_ledger_invariant_check.py L64–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L64-L65) `add_invariant_check_fields`

---

<a id="e-stk-rpt-2-231"></a>

### E-STK-RPT-2-231 · Showing only entries from the first incorrect one

`report` · trigger `report:Stock Ledger Invariant Check` · applies to Stock Ledger Invariant Check report · confidence high

With `show_incorrect_entries` the report returns nothing when every row is correct. Otherwise it returns the rows starting one row before the first incorrect one, or from the first row when that one is already incorrect.

**Evidence** [stock_ledger_invariant_check.py L103–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L103-L111) `add_invariant_check_fields`

---

<a id="e-stk-rpt-2-232"></a>

### E-STK-RPT-2-232 · Invariant check columns and highlighting

`report` · trigger `report:Stock Ledger Invariant Check` · applies to Stock Ledger Invariant Check report · confidence high

The columns show the entry identity and voucher, batch and bundle, the quantity and rates, the expected and ledger quantities with their difference, the queue quantity and value with their differences, the summed value change, valuation rates from ledger, queue and value over quantity, and their differences. In the browser a difference column is coloured red when its absolute value exceeds 0.001.

**Evidence** [stock_ledger_invariant_check.py L159–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L159-L240) `get_columns`; [stock_ledger_invariant_check.py L241–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L241-L321) `get_columns`; [stock_ledger_invariant_check.js L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.js#L4-L12) `<module>`; [stock_ledger_invariant_check.js L42–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.js#L42-L48) `<module>`

---

<a id="e-stk-rpt-2-233"></a>

### E-STK-RPT-2-233 · Creating reposting entries from the invariant check

`automation` · trigger `api:erpnext.stock.report.stock_ledger_invariant_check.stock_ledger_invariant_check.create_reposting_entries` · applies to Stock Ledger Invariant Check report, Repost Item Valuation, Stock Ledger Variance report · confidence high

The method, callable only by POST, takes rows as a list or JSON text and for each submits a `Repost Item Valuation` based on Item and Warehouse with status Queued, from the row posting date and time, allowing negative stock. A given item or warehouse argument overrides the row values. Duplicate entry errors are skipped silently, and a message links the documents created; no role check is made in the method itself beyond what submitting the document requires.

**Edge cases**

- With no document created no message is shown.

**Evidence** [stock_ledger_invariant_check.py L324–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L324-L353) `create_reposting_entries`

---

<a id="e-stk-rpt-2-234"></a>

### E-STK-RPT-2-234 · The invariant check form creates one reposting at a time

`validation` · trigger `client` · applies to Stock Ledger Invariant Check report · confidence high

The report form lets the user create a reposting for exactly one checked row, after a confirmation that accounting and stock balance values will change. It passes the item and warehouse of the filters.

**Refused when**

- Refused in the browser when no row is checked.
- Refused in the browser when more than one row is checked.

**Evidence** [stock_ledger_invariant_check.js L52–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.js#L52-L91) `<module>`

---

<a id="e-stk-rpt-2-235"></a>

### E-STK-RPT-2-235 · Stock Ledger Variance report entry

`report` · trigger `report:Stock Ledger Variance` · applies to Stock Ledger Variance report · confidence high

The report copies its filters into a mutable form and returns its columns and the variance rows. It takes no date range.

**Evidence** [stock_ledger_variance.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.py#L14-L21) `execute`

---

<a id="e-stk-rpt-2-236"></a>

### E-STK-RPT-2-236 · Variance report columns

`report` · trigger `report:Stock Ledger Variance` · applies to Stock Ledger Variance report · confidence high

The columns are ledger entry, posting date and time, creation, item, warehouse, valuation method, voucher, batch and batch-wise valuation flag, quantity change, rates, ledger and expected quantity and their difference, queue quantity and value with differences, summed value changes, valuation rates from ledger, queue and value over quantity, and their differences.

**Evidence** [stock_ledger_variance.py L24–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.py#L24-L160) `get_columns`; [stock_ledger_variance.py L161–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.py#L161-L197) `get_columns`

---

<a id="e-stk-rpt-2-237"></a>

### E-STK-RPT-2-237 · Variance report shows the first faulty entry of each item and warehouse

`report` · trigger `report:Stock Ledger Variance` · applies to Stock Ledger Variance report · confidence high

For every item and warehouse pair found, the invariant check is run over its whole ledger. The first annotated row that has a difference of the chosen kind is added with the item, warehouse and valuation method, and the rest of that pair is not examined. The valuation method shown and tested is that of the item, or else that of the filtered company; pairs without any row are skipped.

**Porting notes**

- The whole ledger of every pair is loaded and annotated, one pair after another.

**Evidence** [stock_ledger_variance.py L200–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.py#L200-L234) `get_data`

---

<a id="e-stk-rpt-2-238"></a>

### E-STK-RPT-2-238 · Item and warehouse pairs checked for variance

`report` · trigger `called-by:get_data` · applies to Stock Ledger Variance report · confidence high

Pairs come from `Bin` records of stock items in non-group warehouses of the company, narrowed by item and warehouse filters. Disabled items and disabled warehouses are left out unless `include_disabled` is set.

**Evidence** [stock_ledger_variance.py L237–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.py#L237-L265) `get_item_warehouse_combinations`

---

<a id="e-stk-rpt-2-239"></a>

### E-STK-RPT-2-239 · Differences considered by the variance report depend on the valuation method

`calculation` · trigger `called-by:get_data` · applies to Stock Ledger Variance report · confidence high

For Moving Average the quantity difference is rounded at the float precision and the value difference and valuation rate difference at the stock value precision, using ledger figures only. For other methods the value difference also takes the queue value or queue change difference, the quantity difference also the queue quantity difference, and the valuation difference also the queue rate difference, whenever the ledger figure rounds to zero.

**Edge cases**

- The valuation rate gap is tested here without multiplying by the quantity, unlike the invariant check.

**Evidence** [stock_ledger_variance.py L268–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.py#L268-L284) `has_difference`

---

<a id="e-stk-rpt-2-240"></a>

### E-STK-RPT-2-240 · Kind of difference selected in the variance report

`report` · trigger `called-by:get_data` · applies to Stock Ledger Variance report · confidence high

With `difference_in` set to Qty, Value or Valuation only that difference counts. With any other value, including none, a row is reported when any of the three differs.

**Evidence** [stock_ledger_variance.py L286–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.py#L286-L295) `has_difference`

---
