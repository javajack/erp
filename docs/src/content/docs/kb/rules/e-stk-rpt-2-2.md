---
title: "E-STK-RPT-2: rules 128 to 248"
description: "Rule catalogue for Stock reports (part 2), part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Stock reports (part 2)](/kb/inventory/e-stk-rpt-2/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rpt-2-128"></a>

### E-STK-RPT-2-128 · Closed Accounting Periods considered

`validation` · trigger `called-by:validate_closed_periods` · applies to Accounting Period · confidence high

Periods of the company that are not disabled and have the document type marked closed apply, except those whose `exempted_role` the user holds.

**Evidence** [stock_and_account_value_comparison.py L433–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.py#L433-L448) `get_closed_accounting_periods`

---

<a id="e-stk-rpt-2-129"></a>

### E-STK-RPT-2-129 · Posting date and time of selected vouchers

`report` · trigger `called-by:create_gl_reposting_entries` · applies to Repost Item Valuation, Stock and Account Value Comparison · confidence high

Vouchers are looked up in batches of 1000 among non-cancelled ledger entries of the company; each keeps the minimum posting date and minimum posting time, and only exact type and number pairs count. The minimum date and the minimum time are taken independently, so they can come from different entries.

**Evidence** [stock_and_account_value_comparison.py L451–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.py#L451-L479) `get_stock_voucher_postings`

---

<a id="e-stk-rpt-2-130"></a>

### E-STK-RPT-2-130 · Already queued GL reposts

`report` · trigger `called-by:create_gl_reposting_entries` · applies to Repost Item Valuation, Stock and Account Value Comparison · confidence high

A voucher is pending when a submitted transaction repost limited to accounting ledgers is Queued or In Progress for it.

**Evidence** [stock_and_account_value_comparison.py L482–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.py#L482-L502) `get_pending_gl_reposting_vouchers`

---

<a id="e-stk-rpt-2-131"></a>

### E-STK-RPT-2-131 · Stock Balance run

`report` · trigger `report:Stock Balance` · applies to Stock Balance · confidence high

The report refuses a From Date after the To Date. The background snapshot variant makes the same check before running from the snapshot.

**Refused when**

- From Date after To Date.

**Evidence** [stock_balance.py L49–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L49-L60) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [stock_balance.py L55–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L55-L60) `execute_snapshot_report`

---

<a id="e-stk-rpt-2-132"></a>

### E-STK-RPT-2-132 · Report currency and precision

`defaulting` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

The report currency is the currency of the filtered company, or the default currency of Global Defaults when no company is filtered. The working precision (`float_precision`) is the system default of that name, or 3 when it is unset or zero. It is used in comparisons such as the in or out classification and the stranded value test.

**Evidence** [stock_balance.py L64–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L64-L85) `StockBalanceReport.__init__`; [stock_balance.py L77–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L77-L81) `StockBalanceReport.set_company_currency`

---

<a id="e-stk-rpt-2-133"></a>

### E-STK-RPT-2-133 · Stock Balance processing order

`report` · trigger `called-by:execute` · applies to Stock Balance · confidence high

Opening balances are loaded, the ledger is accumulated, pool rates are applied to dimension rows, rows are completed, columns are built if not already set, and unit conversion columns are added. The unit conversion step is followed by the alternate unit of measure columns.

**Evidence** [stock_balance.py L83–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L83-L100) `StockBalanceReport.run`

---

<a id="e-stk-rpt-2-134"></a>

### E-STK-RPT-2-134 · Opening rows from the closing balance

`calculation` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

Each closing balance row starts an item and warehouse row whose opening and balance quantity and value are the closing figures, with rate equal to value divided by quantity, or 0 for zero quantity.

**Formula**

val_rate = closing value / closing qty

**Evidence** [stock_balance.py L102–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L102-L129) `StockBalanceReport.prepare_opening_stock`

---

<a id="e-stk-rpt-2-135"></a>

### E-STK-RPT-2-135 · Which closing balance is used

`calculation` · trigger `called-by:StockBalanceReport.prepare_opening_stock` · applies to Stock Balance · confidence high

No closing balance is used when `ignore_closing_balance` or `show_dimension_wise_stock` is set. Otherwise the latest submitted Completed Stock Closing Entry of the company ending before the From Date is used, ledger reading starts the day after it, and its batch rows are dropped. This closing lookup applies no warehouse or item scope condition, and takes the greatest `to_date` and then creation.

**Evidence** [stock_balance.py L131–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L131-L154) `StockBalanceReport.get_entries_from_stock_closing_balance`; [stock_closing_entry.py L651–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L651-L665) `StockClosing.get_last_stock_closing_entry`

---

<a id="e-stk-rpt-2-136"></a>

### E-STK-RPT-2-136 · Filters applied to the closing balance

`report` · trigger `called-by:StockBalanceReport.get_entries_from_stock_closing_balance` · applies to Stock Balance · confidence high

Closing rows are limited by warehouse and item filters. With dimension filters, only rows keyed by item, warehouse and exactly those dimensions with the chosen values are read; without them only rows with no dimension key.

**Evidence** [stock_balance.py L156–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L156-L184) `StockBalanceReport.get_closing_balance_query`; [stock_balance.py L172–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L172-L184) `StockBalanceReport.apply_closing_dimension_filters`

---

<a id="e-stk-rpt-2-137"></a>

### E-STK-RPT-2-137 · Ledger entries for Stock Balance

`report` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

Non-cancelled entries with `docstatus` below 2 are joined to Item and ordered by posting date-time then creation, restricted by dimension, warehouse, item, date and company filters.

**Evidence** [stock_balance.py L186–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L186-L230) `StockBalanceReport.prepare_sle_query`

---

<a id="e-stk-rpt-2-138"></a>

### E-STK-RPT-2-138 · Accumulating the current ledger

`calculation` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

Opening vouchers and old serial reconciliations are collected, entries are streamed (held in memory when ageing is shown), Adjustment Entry rows are netted, and each entry is added to its row. Rows with no movement are then removed. The latest valuation rate of each item and warehouse is remembered during this pass only when all dimension rows are shown without a dimension filter.

**Evidence** [stock_balance.py L232–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L232-L259) `StockBalanceReport.prepare_item_warehouse_map_for_current_period`; [valuation_adjustment.py L765–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L765-L787) `AdjustmentNetting.net`; [stock_balance.py L310–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L310-L312) `StockBalanceReport.shows_whole_pools`

---

<a id="e-stk-rpt-2-139"></a>

### E-STK-RPT-2-139 · Old serial reconciliation lines in Stock Balance

`calculation` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance · confidence high

For serial items, reconciliation lines with exactly one non-cancelled ledger entry and non-zero `qty` and `current_qty` are recorded with their current quantity. The search follows the item, item group and warehouse filters including descendants. The company and the dates do not limit this search.

**Evidence** [stock_balance.py L376–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L376-L436) `StockBalanceReport.prepare_stock_reco_voucher_wise_count`

---

<a id="e-stk-rpt-2-140"></a>

### E-STK-RPT-2-140 · Movement of one ledger entry

`calculation` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance, Stock Reconciliation · confidence high

By default the movement is the entry quantity (`actual_qty`) and value difference. The rule differs for a `Stock Reconciliation` row that sets a balance, that has no batch or has serial text or a bundle, and whose grouping key has exactly two parts (item and warehouse, so no dimension values). There the movement is the recorded balance quantity and stock value minus the running quantity and value. If the row also has serial text and its line is listed as old style, the listed current quantity is subtracted from the opening quantity, the running quantity is reset to 0 and the entry quantity and value difference are used. Inventory dimension values of the row are overwritten from each entry.

**Evidence** [stock_balance.py L484–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L484-L507) `StockBalanceReport.prepare_item_warehouse_map`

---

<a id="e-stk-rpt-2-141"></a>

### E-STK-RPT-2-141 · Opening, incoming and outgoing classification

`calculation` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance · confidence high

Entries before the From Date, or belonging to an opening voucher, go to opening. Others up to the To Date go to incoming when zero or more after rounding, else outgoing as a positive figure, separately for quantity and value. Balance accumulates every movement and the rate is the latest entry's rate. The sign test is made after rounding to the float precision. Entries after the To Date, if any, would still add to the balance but to neither in nor out.

**Formula**

balance = opening + in - out

**Evidence** [stock_balance.py L509–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L509-L529) `StockBalanceReport.prepare_item_warehouse_map`

---

<a id="e-stk-rpt-2-142"></a>

### E-STK-RPT-2-142 · Adjustment flagged reconciliation rows

`calculation` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map` · applies to Stock Balance · confidence high

A row flagged as adjustment sets a balance only when it belongs to an Adjustment Entry; other flagged rows, such as write-offs of stranded value, are plain movements.

**Evidence** [stock_balance.py L531–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L531-L537) `StockBalanceReport.is_reconciled_balance`

---

<a id="e-stk-rpt-2-143"></a>

### E-STK-RPT-2-143 · Whole item and warehouse balance in dimension view

`calculation` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map` · applies to Stock Balance · confidence high

With dimension-wise stock, a separate running balance per item and warehouse, seeded from the undimensioned row if present, is used for reconciliation differences.

**Evidence** [stock_balance.py L539–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L539-L554) `StockBalanceReport.get_item_warehouse_balance`; [stock_balance.py L551–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L551-L554) `StockBalanceReport.add_to_item_warehouse_balance`

---

<a id="e-stk-rpt-2-144"></a>

### E-STK-RPT-2-144 · Dimension rows valued at the pool rate

`calculation` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

When dimension-wise stock is shown or a dimension is filtered, rows of items valued as one pool get the item-warehouse's latest valuation rate, and balance value becomes quantity times that rate. A missing rate counts as 0. Opening, incoming and outgoing values are left as accumulated.

**Formula**

bal_val = bal_qty * latest valuation_rate

**Evidence** [stock_balance.py L261–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L261-L278) `StockBalanceReport.set_pool_rate_on_dimension_rows`; [stock_balance.py L306–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L306-L312) `<module>`

---

<a id="e-stk-rpt-2-145"></a>

### E-STK-RPT-2-145 · Stranded pool value

`calculation` · trigger `called-by:StockBalanceReport.set_pool_rate_on_dimension_rows` · applies to Stock Balance · confidence high

When all dimensions are shown unfiltered, pool value not explained by quantity times rate, if non-zero at float precision, is added to the row without dimensions, which is created if missing.

**Evidence** [stock_balance.py L280–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L280-L304) `StockBalanceReport.get_pool_balances`; [stock_balance.py L294–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L294-L304) `StockBalanceReport.add_stranded_pool_values`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-2-146"></a>

### E-STK-RPT-2-146 · Items valued in one pool

`calculation` · trigger `called-by:StockBalanceReport.set_pool_rate_on_dimension_rows` · applies to Stock Balance · confidence high

A serial item is pooled unless it uses serial-wise valuation. A batch item is pooled only if its method (item or company) is Moving Average and batch-wise valuation is turned off in Stock Settings. Other items are always pooled.

**Evidence** [stock_balance.py L314–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L314-L344) `StockBalanceReport.get_pool_valuation_details`; [stock_balance.py L331–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L331-L344) `StockBalanceReport.is_valued_in_pool`

---

<a id="e-stk-rpt-2-147"></a>

### E-STK-RPT-2-147 · Latest valuation rate per item and warehouse

`calculation` · trigger `called-by:StockBalanceReport.set_pool_rate_on_dimension_rows` · applies to Stock Balance · confidence high

The rate is that of the latest non-cancelled entry dated up to the To Date, ordered by posting date-time, creation and name.

**Evidence** [stock_balance.py L346–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L346-L374) `StockBalanceReport.get_latest_valuation_rates`

---

<a id="e-stk-rpt-2-148"></a>

### E-STK-RPT-2-148 · Completing and filtering Stock Balance rows

`report` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

With ageing data, ageing is computed warehouse-wise. Each row gets variant values, age figures and reserved stock (0 when none). Rows with zero balance quantity and value are hidden only when `include_zero_stock_items` is off. Computing ageing overwrites the `show_warehouse_wise_stock` filter with true. The zero test is exact, without rounding.

**Evidence** [stock_balance.py L438–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L438-L470) `StockBalanceReport.prepare_new_data`

---

<a id="e-stk-rpt-2-149"></a>

### E-STK-RPT-2-149 · Reserved stock shown

`calculation` · trigger `called-by:StockBalanceReport.prepare_new_data` · applies to Stock Balance, Stock Reservation Entry · confidence high

Reserved stock of an item and warehouse is the sum of reserved minus delivered, transferred and consumed quantity over submitted reservations not Closed or Delivered whose delivered quantity is below the reserved quantity.

**Formula**

reserved = sum(reserved - delivered - transferred - consumed)

**Evidence** [stock_balance.py L472–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L472-L482) `StockBalanceReport.get_sre_reserved_qty_details`; [stock_reservation_entry.py L1039–1063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1039-L1063) `get_sre_reserved_qty_for_items_and_warehouses`

---

<a id="e-stk-rpt-2-151"></a>

### E-STK-RPT-2-151 · Row key and inventory dimensions

`data-model` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance · confidence high

The Stock Balance keys each row by the tuple of the entry's `item_code` and `warehouse`. It then goes through the inventory dimension fields in the order of the configured dimensions and appends the entry's value for a dimension when that value is non-empty and either that dimension is filtered or `show_dimension_wise_stock` is set. An empty value adds nothing to the key. The same key is used for closing balance rows, ledger entries and snapshot changes.

**Edge cases**

- Only the values go into the key, not the field names. An entry that has a value only in one dimension and an entry that has the same value only in another dimension therefore fall into the same row.
- With no dimension filter and without `show_dimension_wise_stock`, the key is always item and warehouse.

**Porting notes**

- An inventory dimension is a configurable extra column on the stock ledger; its field name is the `target_fieldname` of the `Inventory Dimension` record, listed in creation order.

**Evidence** [stock_balance.py L578–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L578-L588) `StockBalanceReport.get_group_by_key`; [stock_balance.py L939–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L939-L940) `StockBalanceReport.get_inventory_dimension_fields`; [inventory_dimension.py L484–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L484-L496) `get_inventory_dimensions`; [stock_balance.py L102–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L102-L108) `StockBalanceReport.prepare_opening_stock`; [stock_balance_snapshot.py L316–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L316-L319) `StockBalanceSnapshotReport.apply_change`

**Tests cited** `TestStockBalanceSnapshot.test_sparse_inventory_dimensions_group_like_the_live_key`

---

<a id="e-stk-rpt-2-152"></a>

### E-STK-RPT-2-152 · Empty balance row

`data-model` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance · confidence high

When a change arrives for a key that has no row yet, the report creates one. The row takes `item_code`, `warehouse`, `item_group`, `company`, `stock_uom` and `item_name` from the entry, and `currency` from the report's company currency. Opening, in, out and balance quantities and values and the valuation rate (`val_rate`) all start at 0. The company currency is the default currency of the filtered company, or the global default currency when no company is filtered.

**Evidence** [stock_balance.py L556–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L556-L576) `StockBalanceReport.initialize_data`; [stock_balance.py L77–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L77-L81) `StockBalanceReport.set_company_currency`; [stock_balance.py L301–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L301-L302) `StockBalanceReport.add_stranded_pool_values`

---

<a id="e-stk-rpt-2-153"></a>

### E-STK-RPT-2-153 · Dimension filters on the ledger

`report` · trigger `called-by:StockBalanceReport.prepare_sle_query` · applies to Stock Balance · confidence high

The ledger query of the live Stock Balance selects every inventory dimension field of the stock ledger. For each dimension that has a filter value, it keeps only entries whose value is among the chosen ones. Without configured dimensions the query is left unchanged.

**Evidence** [stock_balance.py L590–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L590-L598) `StockBalanceReport.apply_inventory_dimensions_filters`

---

<a id="e-stk-rpt-2-154"></a>

### E-STK-RPT-2-154 · Warehouse filters of Stock Balance

`report` · trigger `called-by:StockBalanceReport.prepare_sle_query` · applies to Stock Balance · confidence high

With a `warehouse` filter, an entry matches when its warehouse is one of the chosen warehouses or lies below one of them in the warehouse tree (`lft` and `rgt` bounds). A single warehouse given as text is treated as a list of one. With a `warehouse_type` filter, only entries in warehouses of that type are kept. Both filters apply together, and if no warehouse has the type, no entry matches. The same routine filters the live ledger query, the closing balance rows and, in the snapshot run, the list of allowed warehouses.

**Edge cases**

- When none of the chosen warehouse names exists, the list of tree ranges is empty and reading its first element raises an unhandled error.

**Evidence** [stock_balance.py L600–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L600-L615) `StockBalanceReport.apply_warehouse_filters`; [warehouse.py L382–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L382-L414) `apply_warehouse_filter`; [stock_balance.py L168–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L168-L170) `StockBalanceReport.get_closing_balance_query`

**Tests cited** `TestStockBalance.test_child_warehouse_balances`, `TestStockBalance.test_warehouse_type_applies_with_a_warehouse`

---

<a id="e-stk-rpt-2-155"></a>

### E-STK-RPT-2-155 · Item filters of Stock Balance

`report` · trigger `called-by:StockBalanceReport.prepare_sle_query` · applies to Stock Balance · confidence high

The Stock Balance applies three item filters together. `item_group` keeps items of that group or of any group below it, read without user permission checks. `item_code` keeps the listed items. `brand` keeps items with exactly that brand. They restrict both the live ledger query and the closing balance rows, and the snapshot run applies them when it picks its items.

**Evidence** [stock_balance.py L617–628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L617-L628) `StockBalanceReport.apply_items_filters`; [stock_balance.py L168–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L168-L170) `StockBalanceReport.get_closing_balance_query`; [stock_balance_snapshot.py L229–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L229-L230) `StockBalanceSnapshotReport.register_items`

**Tests cited** `TestStockBalance.test_item_group`

---

<a id="e-stk-rpt-2-156"></a>

### E-STK-RPT-2-156 · Date limits of Stock Balance

`calculation` · trigger `called-by:StockBalanceReport.prepare_sle_query` · applies to Stock Balance · confidence high

The live ledger query excludes entries posted after the To Date (`to_date`). The from date is not a lower limit: earlier entries are read so that they can form the opening balance. A lower limit applies only when `ignore_closing_balance` is not set and a stock closing balance was loaded as opening; entries posted before `start_from`, the day after that closing ends, are then excluded.

**Settings**

- The report filter `ignore_closing_balance` removes the lower date limit.

**Evidence** [stock_balance.py L630–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L630-L637) `StockBalanceReport.apply_date_filters`; [stock_balance.py L147–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L147-L147) `StockBalanceReport.get_entries_from_stock_closing_balance`

---

<a id="e-stk-rpt-2-157"></a>

### E-STK-RPT-2-157 · Opening vouchers

`data-model` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance, Stock Entry, Stock Reconciliation · confidence high

The Stock Balance collects the names of the vouchers that always count as opening stock: submitted `Stock Entry` records whose `is_opening` is Yes, and submitted `Stock Reconciliation` records whose `purpose` is Opening Stock, both posted on or before the To Date. The names are kept per voucher type. Ledger entries of these vouchers are added to opening quantity and value even when they are posted inside the period, just as entries posted before the from date are.

**Edge cases**

- The voucher lookup is not limited by company, warehouse or item; only ledger entries that pass the report filters are affected.

**Evidence** [stock_balance.py L907–936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L907-L936) `StockBalanceReport.get_opening_vouchers`; [stock_balance.py L509–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L509-L513) `StockBalanceReport.prepare_item_warehouse_map`

**Tests cited** `TestStockBalanceSnapshot.test_opening_voucher_cancelled_after_the_sync_stays_opening`

---

<a id="e-stk-rpt-2-158"></a>

### E-STK-RPT-2-158 · Stock Balance columns

`report` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

The Stock Balance columns are, in order: item, item name, item group, warehouse, one link column per inventory dimension (only with `show_dimension_wise_stock`, labelled with the dimension's reference document type), stock unit, balance quantity (`bal_qty`), balance value, opening quantity, opening value, in quantity, in value, out quantity, out value, valuation rate, reserved stock and company. With `show_stock_ageing_data` the columns `average_age`, `earliest_age` and `latest_age` follow. With `show_variant_attributes` one column per item attribute follows, using the attribute name as both label and field name. Balance and opening values are formatted in company currency, but `in_val` and `out_val` are plain Float columns.

**Settings**

- The filter `valuation_field_type` sets the type of the valuation rate column, Currency when empty. The company currency format is attached only when the filter is exactly Currency.

**Porting notes**

- Columns marked `convertible` (quantities, reserved stock and the valuation rate) are the ones that get an extra column for an included unit; the value columns do not.

**Evidence** [stock_balance.py L639–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L639-L770) `StockBalanceReport.get_columns`; [stock_balance.py L1007–1009](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L1007-L1009) `<module>`; [inventory_dimension.py L484–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L484-L496) `get_inventory_dimensions`

**Tests cited** `TestStockBalance.test_show_item_attr`

---

<a id="e-stk-rpt-2-159"></a>

### E-STK-RPT-2-159 · Include UOM columns

`calculation` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

With `include_uom`, each Stock Balance column marked convertible gets a copy to its right whose field name ends in `_alt`. A quantity is divided by the item's conversion factor for that unit and a rate is multiplied by it, without extra rounding. An item with no factor, or a factor of zero, gets empty cells. The factors are read from `UOM Conversion Detail` rows of items for that unit; the read is limited to the listed items only when `item_code` or `item_group` is filtered. If no factor at all is found, no column is added.

**Conditions**

- The filter `include_uom` is set.
- At least one conversion factor for the unit is found.

**Edge cases**

- The converted column label carries the unit, written as a per-unit label for rates.

**Formula**

converted quantity = quantity / conversion_factor; converted rate = rate * conversion_factor

**Evidence** [stock_balance.py L772–777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L772-L777) `StockBalanceReport.add_additional_uom_columns`; [stock_balance.py L860–882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L860-L882) `StockBalanceReport.get_itemwise_conversion_factor`; [utils.py L746–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L746-L757) `add_additional_uom_columns`

**Tests cited** `TestStockBalance.test_uom_converted_info`, `TestStockBalance.test_include_uom_leaves_items_without_that_uom_blank`

---

<a id="e-stk-rpt-2-160"></a>

### E-STK-RPT-2-160 · Alternate UOM balance columns

`calculation` · trigger `called-by:StockBalanceReport.run` · applies to Stock Balance · confidence high

With `show_alt_uom_balance`, the Stock Balance adds two columns directly after the balance quantity (`bal_qty`): first the alternate unit (`alt_uom`), then the balance in that unit (`alt_uom_bal_qty`). Each row of an item that has an alternate unit shows that unit and `bal_qty` divided by its conversion factor, without rounding, or 0 when the factor is zero. A row of an item without one shows an empty unit and 0. Nothing is added when no listed item has an alternate unit, or when the balance quantity column is not found.

**Conditions**

- The filter `show_alt_uom_balance` is set.
- At least one listed item has a unit other than its stock unit.

**Edge cases**

- This step runs after the `include_uom` columns are added, so the two new columns sit between the balance quantity and its converted copy.

**Formula**

alt balance = bal_qty / conversion_factor

**Evidence** [stock_balance.py L779–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L779-L827) `StockBalanceReport.add_alt_uom_columns`; [stock_balance.py L97–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L97-L98) `StockBalanceReport.run`; [stock_balance.py L773–777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L773-L777) `StockBalanceReport.add_additional_uom_columns`

**Tests cited** `TestStockBalance.test_alt_uom_balance_single_uom`, `TestStockBalance.test_alt_uom_balance_no_alternate_uom`

---

<a id="e-stk-rpt-2-161"></a>

### E-STK-RPT-2-161 · Choice of the alternate unit

`data-model` · trigger `called-by:StockBalanceReport.add_alt_uom_columns` · applies to Stock Balance, Item · confidence high

For the items present in the report rows, the alternate unit of an item is the `UOM Conversion Detail` row of that item with the lowest row order (`idx`) whose unit differs from the item's stock unit. Only that one unit and its `conversion_factor` are used. With no report rows nothing is read.

**Evidence** [stock_balance.py L829–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L829-L858) `StockBalanceReport.get_item_alt_uom_map`

**Tests cited** `TestStockBalance.test_alt_uom_balance_uses_first_alternate_uom`

---

<a id="e-stk-rpt-2-162"></a>

### E-STK-RPT-2-162 · Variant attribute values in Stock Balance

`report` · trigger `called-by:StockBalanceReport.prepare_new_data` · applies to Stock Balance, Item Variant Attribute · confidence high

With `show_variant_attributes`, the report maps each item to its `Item Variant Attribute` values, keyed by attribute name, and copies them into every row of that item. The code means to limit the read to the listed items when `item_code` or `item_group` is filtered, but it takes those items from the report rows before any row has been added, so all attribute records are always read.

**Edge cases**

- The attribute names are written as row keys, so an attribute named like a row field would overwrite that field.

**Evidence** [stock_balance.py L884–905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L884-L905) `StockBalanceReport.get_variant_values_for`; [stock_balance.py L447–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L447-L453) `StockBalanceReport.prepare_new_data`; [stock_balance.py L70–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L70-L70) `StockBalanceReport.__init__`

**Tests cited** `TestStockBalance.test_show_item_attr`

---

<a id="e-stk-rpt-2-163"></a>

### E-STK-RPT-2-163 · Ageing figures on a Stock Balance row

`calculation` · trigger `called-by:StockBalanceReport.prepare_new_data` · applies to Stock Balance · confidence high

With `show_stock_ageing_data`, each Stock Balance row takes the ageing queue of its item and warehouse; rows split by inventory dimension share that queue. Slots in batch form are first cut to the quantity, date and value shape, slots without a posting date are dropped, and the rest are sorted by date. The average age is the quantity-weighted age in days at the To Date, rounded to 2 decimals. The earliest age is the age of the oldest slot and the latest age that of the newest. All three are 0 when there is no queue or no dated slot, and the sorted queue is stored on the row only when it has slots.

**Edge cases**

- A slot whose first element is not a number (a serial number slot) counts as a quantity of 1.

**Formula**

average_age = round(sum(days from slot date to to_date * slot_qty) / sum(slot_qty), 2), or 0 when the total quantity is 0

**Evidence** [stock_balance.py L942–966](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L942-L966) `StockBalanceReport.get_row_stock_ageing_data`; [stock_balance.py L954–966](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L954-L966) `get_stock_ageing_data`; [stock_ageing.py L84–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L84-L86) `normalize_fifo_queue`; [stock_ageing.py L128–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L128-L142) `get_average_age`; [stock_ageing.py L285–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L285-L286) `is_qty_slot`; [stock_balance.py L439–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L439-L456) `StockBalanceReport.prepare_new_data`

**Tests cited** `TestStockBalance.test_stock_ageing_data_accepts_batchwise_valuation_slots`

---

<a id="e-stk-rpt-2-164"></a>

### E-STK-RPT-2-164 · Stock balance rows without any figure are dropped

`report` · trigger `called-by:StockBalanceReport.prepare_item_warehouse_map_for_current_period, StockBalanceSnapshotReport.prepare_item_warehouse_map_for_current_period, Warehouse Wise Item Balance Age and Value report` · applies to Stock Balance report, Warehouse Wise Item Balance Age and Value report · confidence high

`filter_items_with_no_transactions` looks at every balance row and every value in it except the inventory dimension fields passed in and the keys `item_code`, `warehouse`, `item_name`, `item_group`, `project`, `stock_uom`, `company` and `val_rate`. Each remaining value is converted to a number, rounded to the given float precision and written back into the row. A row in which all of these rounded values are zero is removed after the whole map has been examined, whether or not zero stock items were requested. The Stock Balance precision is the system float precision, or 3 when that is unset.

**Edge cases**

- A row with opening stock but no movement is kept because its opening and balance figures are not zero.
- The row's `currency` key is not on the excluded list. Text that is not a number converts to 0, so every surviving row has its currency overwritten with 0.
- A caller that passes no dimension fields also has any dimension values converted in the same way.

**Evidence** [stock_balance.py L969–1004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L969-L1004) `filter_items_with_no_transactions`; [stock_balance.py L84–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L84-L84) `StockBalanceReport.run`; [data.py L1123–1133](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1133) `flt`

---

<a id="e-stk-rpt-2-165"></a>

### E-STK-RPT-2-165 · Variant attribute names offered by the stock balance

`report` · trigger `called-by:StockBalanceReport.get_columns` · applies to Stock Balance report · confidence high

`get_variants_attributes` returns the names of all `Item Attribute` records, with no filter and no ordering of its own. The stock balance uses it to know which variant attribute columns to add.

**Evidence** [stock_balance.py L1007–1009](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L1007-L1009) `get_variants_attributes`; [stock_balance.py L762–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L762-L770) `StockBalanceReport.get_columns`

---

<a id="e-stk-rpt-2-166"></a>

### E-STK-RPT-2-166 · Snapshot stock balance refuses ageing data and needs a completed sync

`validation` · trigger `report:Stock Balance when the report is set to run from a snapshot (execute_snapshot_report)` · applies to Stock Balance report · confidence high

The report framework runs the snapshot variant of Stock Balance when the report's `snapshot_report` flag is set, through the entry point `execute_snapshot_report`, which imports `execute` of the snapshot module only at that moment. The shipped report definition has `snapshot_report` set to 0, so this path is used only where snapshot running is enabled for the report. The date range is checked first, so a from date after the to date is refused. The run is then refused when `show_stock_ageing_data` is set, because ageing needs live serial and batch lookups, and next when there is no complete DuckDB sync of `Stock Ledger Entry`. A sync is complete when it is submitted and none of its table copies is still pending; the newest such sync is used. The report opens a DuckDB connection on the sync file, runs with the creation time of that sync, and closes the connection even if the run fails.

**Refused when**

- Refused when the from date is later than the to date: the user is told the from date must be before the to date.
- Refused when stock ageing data is requested: the user is told to uncheck it or to turn off the snapshot option.
- Refused when no complete sync of the stock ledger exists: the user is told a DuckDB sync is needed.

**Evidence** [stock_balance_snapshot.py L122–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L122-L139) `execute`; [stock_balance.py L55–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L55-L60) `execute_snapshot_report`; [utils.py L39–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L39-L43) `validate_date_range`; [report.py L214–219](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/report/report.py#L214-L219) `Report.execute_script_report`; [database.py L96–109](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/duckdb/database.py#L96-L109) `get_latest_complete_sync`; [stock_balance.json L1–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.json#L1-L30) `<module>`

**Tests cited** `TestStockBalanceSnapshot.test_ageing_columns_are_refused`, `TestStockBalanceSnapshot.test_requires_a_sync`

---

<a id="e-stk-rpt-2-167"></a>

### E-STK-RPT-2-167 · A stock closing changed after the sync is not used as the snapshot opening

`calculation` · trigger `called-by:StockBalanceReport.prepare_opening_stock (snapshot)` · applies to Stock Balance report · confidence high

Before the snapshot run uses a stored closing balance as opening, it looks up the latest submitted, Completed `Stock Closing Entry` of the filtered company that ends before the from date. When that entry's `modified` time is later than the sync, the run returns no opening rows, so the whole ledger is read from the sync instead, because a closing submitted after the sync can count entries the sync lacks. Otherwise the live rule applies: no closing rows when `ignore_closing_balance` or `show_dimension_wise_stock` is set or no closing exists, and only rows without a batch are used. The sync time (`synced_at`) is stored by the snapshot report when it is created.

**Edge cases**

- When the closing is rejected, `start_from` stays empty, so no lower date limit is applied to the ledger.
- Only the latest closing is examined; the run does not fall back to an earlier one.

**Evidence** [stock_balance_snapshot.py L157–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L157-L164) `StockBalanceSnapshotReport.get_entries_from_stock_closing_balance`; [stock_closing_entry.py L651–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L651-L665) `StockClosing.get_last_stock_closing_entry`; [stock_balance.py L131–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L131-L154) `StockBalanceReport.get_entries_from_stock_closing_balance`; [stock_balance_snapshot.py L152–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L152-L155) `StockBalanceSnapshotReport.__init__`

**Tests cited** `TestStockBalanceSnapshot.test_closing_after_the_sync_is_not_used`

---

<a id="e-stk-rpt-2-168"></a>

### E-STK-RPT-2-168 · Cancelled opening vouchers still count as opening in the snapshot

`calculation` · trigger `called-by:StockBalanceSnapshotReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance report, Stock Entry, Stock Reconciliation · confidence high

The snapshot run takes the live list of opening vouchers (submitted `Stock Entry` with `is_opening` equal to Yes and submitted `Stock Reconciliation` with `purpose` Opening Stock, posted up to the to date) and adds the cancelled ones (`docstatus` 2) that meet the same conditions. This is needed because a voucher cancelled after the sync still has ledger rows in the synced copy.

**Evidence** [stock_balance_snapshot.py L166–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L166-L179) `StockBalanceSnapshotReport.get_opening_vouchers`; [stock_balance.py L907–936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L907-L936) `StockBalanceReport.get_opening_vouchers`

**Tests cited** `TestStockBalanceSnapshot.test_opening_voucher_cancelled_after_the_sync_stays_opening`

---

<a id="e-stk-rpt-2-169"></a>

### E-STK-RPT-2-169 · Snapshot computation of current period balances

`report` · trigger `called-by:StockBalanceReport.run (snapshot)` · applies to Stock Balance report · confidence high

For the current period the snapshot run collects the opening vouchers, loads the ledger copy and counts serial number reconciliations. It combines the individually replayed ledger rows with the pre-summed segments, sorts them by `row_no` and passes them through `AdjustmentNetting`. That step merges consecutive rows of one Adjustment Entry (a `Stock Reconciliation` of that purpose, flagged `is_adjustment_entry`, whose document status is not draft) for the same item and warehouse into one entry: quantity and value difference are summed, and balance quantity, stock value and rate come from the last row. Each resulting change is applied in order. Finally rows with no figures are removed, keeping the inventory dimension fields out of the zero test.

**Evidence** [stock_balance_snapshot.py L181–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L181-L193) `StockBalanceSnapshotReport.prepare_item_warehouse_map_for_current_period`; [valuation_adjustment.py L758–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L758-L764) `AdjustmentNetting.is_adjustment`; [valuation_adjustment.py L765–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L765-L808) `AdjustmentNetting.net`

**Tests cited** `TestStockBalanceSnapshot.test_adjustment_entry_is_a_plain_delta`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-2-170"></a>

### E-STK-RPT-2-170 · Ledger rows copied for the snapshot and how each is flagged

`calculation` · trigger `called-by:StockBalanceSnapshotReport.load_ledger` · applies to Stock Balance report · confidence high

The snapshot copies into a temporary table the synced ledger rows that match the report conditions and belong to an allowed item, numbered by `posting_datetime` and then `creation`. A row counts as opening when its posting date is before the from date, or it belongs to an opening `Stock Entry`, or to an opening `Stock Reconciliation`. A row is marked for individual replay when it is a `Stock Reconciliation` row, or its quantity is negative and smaller in size than one unit of the float precision, or its value difference is negative and smaller than that unit; only these rows keep their ledger name.

**Edge cases**

- The float precision is the system value, or 3 when it is unset.

**Formula**

unit = 10 ^ -float_precision

**Evidence** [stock_balance_snapshot.py L42–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L42-L65) `<module>`; [stock_balance_snapshot.py L201–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L201-L222) `StockBalanceSnapshotReport.load_ledger`; [stock_balance.py L84–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L84-L84) `StockBalanceReport.run`

**Tests cited** `TestStockBalanceSnapshot.test_small_negative_amounts_keep_the_live_rounding`

---

<a id="e-stk-rpt-2-171"></a>

### E-STK-RPT-2-171 · Grouping key of dimensions and full columns for replayed rows

`calculation` · trigger `called-by:StockBalanceSnapshotReport.load_ledger` · applies to Stock Balance report · confidence high

For grouping, each copied row gets a `dimension_key` made of the non-empty values of the grouped inventory dimensions, or nothing when no dimension is grouped. All dimension columns are copied as well. A second temporary table adds, for the replayed rows only, the remaining fields the live calculation reads, such as voucher, batch, serial and bundle fields, balances after the transaction and the item details.

**Evidence** [stock_balance_snapshot.py L203–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L203-L223) `StockBalanceSnapshotReport.load_ledger`; [stock_balance_snapshot.py L67–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L67-L77) `<module>`

**Tests cited** `TestStockBalanceSnapshot.test_sparse_inventory_dimensions_group_like_the_live_key`

---

<a id="e-stk-rpt-2-172"></a>

### E-STK-RPT-2-172 · Items taken into the snapshot

`report` · trigger `called-by:StockBalanceSnapshotReport.load_ledger` · applies to Stock Balance report · confidence high

The snapshot first finds the distinct item codes of ledger rows that match the report conditions, narrowed to the selected item codes when the item filter is set. It then reads those items from the live database in batches of `BATCH_SIZE` 1000, applying the live item filters, and registers name, item group, stock unit, item name and `has_serial_no` as the item table of the snapshot. Ledger rows of items not registered are left out by the join.

**Evidence** [stock_balance_snapshot.py L225–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L225-L237) `StockBalanceSnapshotReport.register_items`; [stock_balance_snapshot.py L239–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L239-L244) `StockBalanceSnapshotReport.get_ledger_item_codes`; [stock_balance_snapshot.py L22–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L22-L40) `<module>`; [stock_balance_snapshot.py L61–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L61-L63) `<module>`; [stock_balance.py L617–628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L617-L628) `StockBalanceReport.apply_items_filters`

---

<a id="e-stk-rpt-2-173"></a>

### E-STK-RPT-2-173 · Ledger conditions of the snapshot

`report` · trigger `called-by:StockBalanceSnapshotReport.load_ledger` · applies to Stock Balance report · confidence high

The snapshot reads ledger rows with `docstatus` below 2, not cancelled and posted on or before the to date. A lower date limit from the stock closing (`start_from`) is applied only when such a closing was used and `ignore_closing_balance` is not set. Company, the allowed warehouses (when a warehouse or warehouse type filter is set) and the selected values of each inventory dimension are applied when given.

**Edge cases**

- An empty list of allowed warehouses is still applied and yields no rows.

**Evidence** [stock_balance_snapshot.py L246–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L246-L267) `StockBalanceSnapshotReport.get_conditions`

**Tests cited** `TestStockBalanceSnapshot.test_item_and_warehouse_filters`

---

<a id="e-stk-rpt-2-174"></a>

### E-STK-RPT-2-174 · Inventory dimensions added after the sync read as empty

`defaulting` · trigger `called-by:StockBalanceSnapshotReport.load_ledger and get_conditions` · applies to Stock Balance report · confidence high

Each inventory dimension is mapped to its column of the synced `Stock Ledger Entry` table. A dimension that was added after the sync has no column there and is read as an empty value, so it never groups a row and a filter on it matches nothing.

**Evidence** [stock_balance_snapshot.py L269–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L269-L276) `StockBalanceSnapshotReport.dimension_columns`; [stock_balance_snapshot.py L262–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L262-L265) `StockBalanceSnapshotReport.get_conditions`

**Tests cited** `TestStockBalanceSnapshot.test_inventory_dimension_added_after_the_sync`

---

<a id="e-stk-rpt-2-175"></a>

### E-STK-RPT-2-175 · Warehouses allowed in the snapshot

`report` · trigger `called-by:StockBalanceSnapshotReport.get_conditions` · applies to Stock Balance report · confidence high

Without a `warehouse` and without a `warehouse_type` filter no warehouse restriction is applied. Otherwise the allowed warehouses are read from the live `Warehouse` table by running the live warehouse filters over it: the selected warehouses with their descendants, and the warehouse type.

**Evidence** [stock_balance_snapshot.py L278–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L278-L286) `StockBalanceSnapshotReport.get_warehouses`; [stock_balance.py L600–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L600-L615) `StockBalanceReport.apply_warehouse_filters`; [warehouse.py L382–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L382-L414) `apply_warehouse_filter`

---

<a id="e-stk-rpt-2-176"></a>

### E-STK-RPT-2-176 · Dimensions that become part of the snapshot grouping

`report` · trigger `called-by:StockBalanceSnapshotReport.load_ledger` · applies to Stock Balance report · confidence high

An inventory dimension is grouped on when its own filter is set or when `show_dimension_wise_stock` is set. These are the dimensions that the grouping key adds after item and warehouse, leaving out empty values.

**Evidence** [stock_balance_snapshot.py L288–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L288-L294) `StockBalanceSnapshotReport.get_grouped_dimensions`; [stock_balance.py L578–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L578-L588) `StockBalanceReport.get_group_by_key`

---

<a id="e-stk-rpt-2-177"></a>

### E-STK-RPT-2-177 · Previous quantity of serial item reconciliations in the snapshot

`calculation` · trigger `called-by:StockBalanceSnapshotReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance report, Stock Reconciliation · confidence high

Among the replayed rows, the snapshot takes the `Stock Reconciliation` rows of items with `has_serial_no` whose voucher line (`voucher_detail_no`) has exactly one ledger row. For each such `Stock Reconciliation Item` that has both a non-zero `qty` and a non-zero `current_qty`, the current quantity is remembered, to be deducted from the opening quantity when the row is applied. With no such rows nothing is read.

**Edge cases**

- The one-row test counts only rows that are in the snapshot copy, so the report's ledger conditions (dates, warehouses, dimensions, items) limit it. The live report's count is not limited by date.

**Evidence** [stock_balance_snapshot.py L79–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L79-L85) `<module>`; [stock_balance_snapshot.py L296–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L296-L308) `StockBalanceSnapshotReport.prepare_stock_reco_voucher_wise_count`; [stock_balance.py L496–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L496-L501) `StockBalanceReport.prepare_item_warehouse_map`

---

<a id="e-stk-rpt-2-178"></a>

### E-STK-RPT-2-178 · Descriptive values of a segment come from its last row

`calculation` · trigger `called-by:StockBalanceSnapshotReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance report · confidence high

For every segment the company, the valuation rate and each inventory dimension value are taken from the row with the largest `row_no`, even when that value is empty.

**Evidence** [stock_balance_snapshot.py L310–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L310-L314) `StockBalanceSnapshotReport.get_segments_sql`; [stock_balance_snapshot.py L40–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L40-L40) `<module>`

---

<a id="e-stk-rpt-2-179"></a>

### E-STK-RPT-2-179 · Applying a replayed row or a segment to its balance row

`calculation` · trigger `called-by:StockBalanceSnapshotReport.prepare_item_warehouse_map_for_current_period` · applies to Stock Balance report · confidence high

The snapshot assigns each change to its grouping key and creates a zeroed row for a new key. A replayed ledger row goes through the live row calculation. A segment first adds its balance quantity and value to the separate whole item and warehouse balance, which exists only when `show_dimension_wise_stock` is set. It then adds its eight movement figures (opening, in, out and balance, each as quantity and value) to the row, sets the valuation rate to its own `valuation_rate` and overwrites every dimension value of the row with its own.

**Evidence** [stock_balance_snapshot.py L316–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L316-L333) `StockBalanceSnapshotReport.apply_change`; [stock_balance_snapshot.py L29–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L29-L38) `<module>`; [stock_balance.py L539–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L539-L549) `StockBalanceReport.get_item_warehouse_balance`; [stock_balance.py L551–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L551-L554) `StockBalanceReport.add_to_item_warehouse_balance`

---

<a id="e-stk-rpt-2-180"></a>

### E-STK-RPT-2-180 · Latest valuation rate per item and warehouse from the synced ledger

`calculation` · trigger `called-by:StockBalanceReport.set_pool_rate_on_dimension_rows (snapshot)` · applies to Stock Balance report · confidence high

For the item and warehouse pairs of the rows it is given, the snapshot takes the `valuation_rate` of the latest uncancelled synced ledger row posted on or before the to date, latest by `posting_datetime`, then `creation`, then name. With no rows the result is empty. The rates are used only when `show_dimension_wise_stock` is set or a dimension is filtered, to revalue dimension rows of items valued at item and warehouse level. Unlike the live report, the snapshot run records no rate while it applies changes, so it looks the rate up this way for every such pair.

**Edge cases**

- The lookup is not limited by company or by dimension values.

**Evidence** [stock_balance_snapshot.py L335–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L335-L345) `StockBalanceSnapshotReport.get_latest_valuation_rates`; [stock_balance_snapshot.py L89–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L89-L97) `<module>`; [stock_balance.py L261–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L261-L278) `StockBalanceReport.set_pool_rate_on_dimension_rows`; [stock_balance.py L243–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L243-L255) `StockBalanceReport.prepare_item_warehouse_map_for_current_period`

---

<a id="e-stk-rpt-2-181"></a>

### E-STK-RPT-2-181 · Snapshot query results are returned as field dictionaries

`data-model` · trigger `called-by:snapshot queries` · applies to Stock Balance report · confidence high

`run_sql` executes a query on the DuckDB connection with its parameters and returns every row as a mapping from column name to value, so the snapshot rows can be processed by the same code as live ledger rows.

**Evidence** [stock_balance_snapshot.py L347–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance_snapshot.py#L347-L350) `StockBalanceSnapshotReport.run_sql`

---

<a id="e-stk-rpt-2-182"></a>

### E-STK-RPT-2-182 · Stock Ledger report checks and empty results

`report` · trigger `report:Stock Ledger, called-by:Negative Batch Report execute` · applies to Stock Ledger report · confidence high

The Stock Ledger report first refuses a from date later than the to date. It then shows a notice, without stopping, when a submitted `Repost Item Valuation` is Queued or In Progress. It builds the columns, resolves the item list (rule [E-STK-RPT-2-200](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-200)) and applies the user's warehouse permissions (rule [E-STK-RPT-2-208](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-208)), which can rewrite the warehouse filter. It returns the columns with no rows when the item list is restricted and empty, or when no permitted warehouse remains.

**Refused when**

- Refused when both dates are given and the from date is later than the to date: the user is told the from date must be before the to date.

**Evidence** [stock_ledger.py L26–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L26-L36) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [utils.py L776–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L776-L783) `is_reposting_item_valuation_in_progress`; [negative_batch_report.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L8-L8) `<module>`

**Tests cited** `TestStockLedgerReport.test_rejects_reversed_date_range`

---

<a id="e-stk-rpt-2-183"></a>

### E-STK-RPT-2-183 · Which opening row the stock ledger shows

`report` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

The Stock Ledger chooses one of three opening calculations. With a `batch_no` filter the batch opening is used (rule [E-STK-RPT-2-203](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-203) and rule [E-STK-RPT-2-204](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-204)). Otherwise, when there is a dimension filter value, the opening is computed per item and warehouse (rule [E-STK-RPT-2-212](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-212)) and summed into one row (rule [E-STK-RPT-2-213](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-213)). A `project` filter counts as a dimension here when no inventory dimension refers to `Project`. Otherwise the plain opening is used (rule [E-STK-RPT-2-205](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-205)). The opening row or rows are placed before the ledger rows; an empty result adds no row.

**Evidence** [stock_ledger.py L38–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L38-L71) `execute`; [stock_ledger.py L976–988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L976-L988) `get_inv_dimension_wise_value`; [stock_ledger.py L960–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L960-L962) `get_inv_dimension_opening_row`

---

<a id="e-stk-rpt-2-184"></a>

### E-STK-RPT-2-184 · Stock ledger running figures start from the opening row

`calculation` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

The running quantity and stock value of the Stock Ledger start from the `qty_after_transaction` and `stock_value` of the first opening row, or from 0 without one. With a `batch_no` filter and a non-zero opening quantity they also start the running balance of that batch. Each per item and warehouse dimension opening seeds its own running quantity and value, keyed by the selected dimension values, `item_code` and `warehouse`.

**Evidence** [stock_ledger.py L73–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L73-L83) `execute`; [stock_ledger.py L201–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L201-L207) `set_opening_row_for_inv_dimension`

---

<a id="e-stk-rpt-2-185"></a>

### E-STK-RPT-2-185 · Bundle lines are read only for the batch filter or the segregated view

`report` · trigger `report:Stock Ledger` · applies to Stock Ledger report, Serial and Batch Bundle · confidence high

Serial and batch bundle lines (`Serial and Batch Entry`) are loaded only when `segregate_serial_batch_bundle` or `batch_no` is set. The lines of all bundles named by the listed ledger rows are read ordered by bundle and line number, limited to the filtered batch when one is chosen, and grouped by bundle. Each line supplies quantity, incoming rate, value difference, batch and serial number. When no listed row names a bundle, nothing is read.

**Evidence** [stock_ledger.py L59–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L59-L63) `execute`; [stock_ledger.py L276–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L276-L299) `get_serial_batch_bundle_details`

---

<a id="e-stk-rpt-2-186"></a>

### E-STK-RPT-2-186 · A row of a filtered batch keeps only that batch quantity and value

`calculation` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

When bundle lines were loaded but the view is not segregated, the row quantity (`actual_qty`) and value difference are replaced by the sums over the loaded bundle lines, because a bundle can contain other batches.

**Edge cases**

- Bundle lines are loaded without segregation only under a `batch_no` filter, so this replacement happens only then.
- The balance quantity and value of the row are not changed here; the batch running balance does that afterwards.

**Evidence** [stock_ledger.py L155–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L155-L158) `set_bundle_qty_and_value`; [stock_ledger.py L89–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L89-L92) `execute`; [stock_ledger.py L62–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L62-L63) `execute`

---

<a id="e-stk-rpt-2-187"></a>

### E-STK-RPT-2-187 · Segregated view splits a ledger row into one line per bundle line

`report` · trigger `called-by:execute` · applies to Stock Ledger report · confidence high

In the segregated view a ledger row that has bundle lines is replaced by one output line per bundle line, which carries the row's fields overwritten by the line's. A positive quantity is shown as in quantity, and a negative one, with its sign, as out quantity. An outward line shows an outgoing rate of line value difference divided by line quantity, otherwise 0; the incoming rate is kept only for inward lines. Balance quantity and value start at the ledger row's balance before the transaction and advance line by line. The average rate is balance value over balance quantity, or 0 when the quantity is zero. No step is rounded.

**Edge cases**

- The split lines skip the later steps for each row: dimension running balances, the report's batch running totals for the row, in and out quantities and reconciliation changes. A later reconciliation row also does not see them as the previous line.
- With an included unit, every split line gets the conversion factor of the item.

**Formula**

balance qty = balance before + line qty; balance value = value before + line value difference

**Evidence** [stock_ledger.py L229–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L229-L273) `get_segregated_bundle_entries`; [stock_ledger.py L93–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L93-L98) `execute`; [stock_ledger.py L96–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L96-L98) `execute`; [stock_ledger.py L145–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L145-L145) `execute`

**Tests cited** `TestStockLedgerReport.test_include_uom_works_with_segregated_bundles`

---

<a id="e-stk-rpt-2-188"></a>

### E-STK-RPT-2-188 · Segregated lines under a batch filter show the batch running balance

`calculation` · trigger `called-by:get_segregated_bundle_entries` · applies to Stock Ledger report · confidence high

With a `batch_no` filter, each bundle line with a batch adds its quantity and value to a running total for that batch, and the line shows that total as its balance quantity and stock value instead of the item balance.

**Evidence** [stock_ledger.py L248–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L248-L260) `get_segregated_bundle_entries`

---

<a id="e-stk-rpt-2-189"></a>

### E-STK-RPT-2-189 · Running balance by inventory dimension

`calculation` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

When there is at least one dimension filter value (including a `project` filter treated as a dimension), each unsegregated ledger row adds its quantity and value difference to a running total keyed by all selected filter values, its item and its warehouse, starting at 0 for a new key unless an opening seeded it. The row's balance quantity and stock value are replaced by that total. The key is built from the filter values, not from the row's own values, so several chosen values of one dimension share one total.

**Edge cases**

- With a `batch_no` filter the batch running balance is written afterwards and replaces these figures.

**Evidence** [stock_ledger.py L210–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L210-L226) `set_balance_value_for_inv_dimesion`; [stock_ledger.py L100–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L100-L101) `execute`; [stock_ledger.py L41–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L41-L46) `execute`; [stock_ledger.py L982–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L982-L985) `get_inv_dimension_wise_value`; [stock_ledger.py L103–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L103-L103) `execute`

---

<a id="e-stk-rpt-2-190"></a>

### E-STK-RPT-2-190 · Running balance of a batch without bundles

`calculation` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

With a `batch_no` filter the report accumulates the balance itself for each unsegregated row. It adds the row quantity, rounded to the system float precision, and the unrounded value difference to the running figures. A row with its own `batch_no` also adds both, unrounded, to a total for that batch, and in the segregated view the quantity shown is taken from that batch total while the value stays the running value. A `Stock Reconciliation` row with zero quantity resets both figures to the balance stored on the ledger row. The average rate is running value over running quantity, or 0 when the quantity is zero.

**Edge cases**

- In the segregated view, rows split from bundles do not add to the running value, so a later row without a bundle can show a value and average rate that leave them out.
- When the system float precision setting is unset it reads as 0, and the added quantity is rounded to whole units.

**Formula**

valuation_rate = stock_value / actual_qty when actual_qty is not zero

**Evidence** [stock_ledger.py L103–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L103-L126) `execute`; [stock_ledger.py L59–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L59-L59) `execute`; [stock_ledger.py L93–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L93-L98) `execute`

**Tests cited** `TestStockLedgerReport.test_batch_rows_show_the_batch_valuation_rate`

---

<a id="e-stk-rpt-2-191"></a>

### E-STK-RPT-2-191 · In quantity, out quantity and outgoing rate of a ledger line

`calculation` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

Each line shows the positive part of its quantity as in quantity and the negative part, with its sign, as out quantity. An outward line shows as outgoing rate the value difference divided by the quantity and shows an incoming rate of 0. A further branch for reconciliation rows with negative quantity can never run, because negative quantities are already handled by the first branch.

**Edge cases**

- An inward or zero line keeps the incoming rate stored on the ledger row and has no outgoing rate.

**Evidence** [stock_ledger.py L128–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L128-L135) `execute`

**Tests cited** `TestStockLedgerReport.test_in_out_quantities_and_running_balance`

---

<a id="e-stk-rpt-2-192"></a>

### E-STK-RPT-2-192 · Change shown for a reconciliation that records no quantity

`calculation` · trigger `report:Stock Ledger` · applies to Stock Ledger report, Stock Reconciliation · confidence high

For an unsegregated `Stock Reconciliation` line whose quantity, in quantity and out quantity are all zero, the change is the line's balance quantity minus the previous balance. The previous balance is taken from the previous listed line of the same item and warehouse, as that line is shown (after any dimension or batch adjustment), or from the ledger when there is no such line (rule [E-STK-RPT-2-193](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-193)). A positive change is shown as in quantity and a negative one, with its sign, as out quantity; no change leaves both at zero.

**Evidence** [stock_ledger.py L137–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L137-L145) `execute`; [stock_ledger.py L161–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L161-L168) `set_reconciliation_in_out_qty`

**Tests cited** `TestStockLedgerReport.test_reconciliation_first_in_the_range_shows_its_change`

---

<a id="e-stk-rpt-2-193"></a>

### E-STK-RPT-2-193 · Balance quantity before a ledger row

`calculation` · trigger `called-by:set_reconciliation_in_out_qty` · applies to Stock Ledger report · confidence high

The previous balance is the `qty_after_transaction` of the latest uncancelled ledger row of the same item and warehouse that is earlier in posting time, or has the same posting time and an earlier creation. Without such a row it is 0.

**Evidence** [stock_ledger.py L171–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L171-L190) `get_qty_before_entry`

---

<a id="e-stk-rpt-2-194"></a>

### E-STK-RPT-2-194 · Extra columns for an included unit of measure

`report` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

When `include_uom` is given and there is at least one output row, the Stock Ledger adds a column to the right of each convertible column: in, out and balance quantity, incoming rate, average balance rate and outgoing rate. The new field name is the original followed by the unit in field-name form. A rate is multiplied by the row's conversion factor and typed Currency; a quantity is divided by it and typed Float; a missing or zero factor leaves the cell empty. A row that lacks the original figure gets no converted value. Without the unit nothing is added.

**Evidence** [stock_ledger.py L146–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L146-L152) `execute`; [utils.py L678–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L678-L724) `update_included_uom_in_report`; [stock_ledger.py L335–405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L335-L405) `get_columns`

**Tests cited** `TestStockLedgerReport.test_include_uom_works_with_segregated_bundles`, `TestStockLedgerReport.test_opening_row_is_converted_to_the_include_uom`

---

<a id="e-stk-rpt-2-195"></a>

### E-STK-RPT-2-195 · Conversion factor used on the opening row

`calculation` · trigger `called-by:execute` · applies to Stock Ledger report · confidence high

The opening row is converted to the included unit only when exactly one item is selected and that item is among the item details; its conversion factor is used, and in every other case the factor is 0, which leaves the converted cells of the opening row empty.

**Evidence** [stock_ledger.py L193–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L193-L198) `get_opening_conversion_factor`; [stock_ledger.py L68–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L68-L71) `execute`; [utils.py L708–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L708-L714) `update_included_uom_in_report`

**Tests cited** `TestStockLedgerReport.test_opening_row_is_converted_to_the_include_uom`

---

<a id="e-stk-rpt-2-196"></a>

### E-STK-RPT-2-196 · Stock Ledger columns

`report` · trigger `report:Stock Ledger, called-by:get_stock_ledger_preview` · applies to Stock Ledger report, Stock Ledger Entry preview · confidence high

The columns are date, item, item name, stock unit, one link column per inventory dimension, in quantity, out quantity, balance quantity, warehouse, item group, brand, description, incoming rate, average balance rate, outgoing rate, balance value, value change, voucher type, voucher number, bundle, batch, serial number, project and company. The average and outgoing rate columns take their type from `valuation_field_type` and format as company currency only when it is Currency. The bundle, batch and serial columns are hidden unless `segregate_serial_batch_bundle` is set. The stock ledger preview of an unsaved transaction builds on this column definition but filters it: hidden columns are dropped and only item, stock unit, in quantity, out quantity, balance quantity, warehouse, incoming rate, outgoing rate, balance value and value change are shown.

**Evidence** [stock_ledger.py L302–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L302-L400) `get_columns`; [stock_ledger.py L401–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L401-L475) `get_columns`; [stock_controller.py L2964–3005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2964-L3005) `get_stock_ledger_preview`; [stock_controller.py L3042–3055](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3042-L3055) `get_columns`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-stk-rpt-2-197"></a>

### E-STK-RPT-2-197 · Ledger rows listed by the Stock Ledger

`report` · trigger `report:Stock Ledger, called-by:Available Serial No report` · applies to Stock Ledger report · confidence high

The report lists uncancelled ledger rows with `docstatus` below 2 whose posting time lies from the start of the from date to the last microsecond of the to date, ordered by posting time and then creation. Item list, `voucher_no`, `project`, `company` and the inventory dimension values are applied when given, dimension fields being selected as well; a filter that is itself a dimension field is applied only as a dimension. Warehouses include their descendants. The older text builder `get_sle_conditions` is not part of this query; see rule [E-STK-RPT-2-202](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-202).

**Edge cases**

- Permissions on the ledger itself are not applied by this query; the callers narrow items and warehouses first.

**Evidence** [stock_ledger.py L478–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L478-L524) `get_stock_ledger_entries`; [stock_ledger.py L536–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L536-L538) `get_stock_ledger_entries`; [warehouse.py L382–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L382-L414) `apply_warehouse_filter`; [available_serial_no.py L13–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L13-L17) `<module>`; [stock_ledger.py L624–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L624-L625) `get_sle_conditions`

---

<a id="e-stk-rpt-2-198"></a>

### E-STK-RPT-2-198 · Batch filter on the listed ledger rows

`report` · trigger `called-by:get_stock_ledger_entries` · applies to Stock Ledger report · confidence high

With a `batch_no` filter a row is listed when it names that batch directly or uses one of the bundles that contain it. Those bundles are the submitted batch bundles with a voucher number that have a line with the batch. With no such bundle only the direct batch field is matched.

**Evidence** [stock_ledger.py L526–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L526-L534) `get_stock_ledger_entries`; [stock_ledger.py L541–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L541-L558) `get_serial_and_batch_bundles`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-2-199"></a>

### E-STK-RPT-2-199 · Inventory dimension field names

`data-model` · trigger `called-by:get_stock_ledger_entries and get_opening_balance` · applies to Stock Ledger report · confidence high

The Stock Ledger query selects and filters on the field name of every configured inventory dimension. The names are the `target_fieldname` values of the `Inventory Dimension` records, in creation order and without duplicates.

**Evidence** [stock_ledger.py L561–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L561-L562) `get_inventory_dimension_fields`; [inventory_dimension.py L484–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L484-L496) `get_inventory_dimensions`; [stock_ledger.py L512–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L512-L517) `get_stock_ledger_entries`

---

<a id="e-stk-rpt-2-200"></a>

### E-STK-RPT-2-200 · Items selected for the Stock Ledger

`permission` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

Selected item codes (`item_code`) take precedence over the other item filters. Without them, a `brand` (one value or a list) and an `item_group` with its sub-groups narrow the items, both applying together. When at least one of these conditions exists, the matching items are read with the user's permissions on `Item`, and an empty result ends the report without rows. With no condition the item list is left unrestricted, and no item permission check is made by this step.

**Edge cases**

- An `item_group` that does not exist produces no condition, so without a brand the item list is unrestricted.

**Evidence** [stock_ledger.py L565–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L565-L590) `get_items`; [stock_ledger.py L31–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L31-L33) `execute`; [stock_ledger.py L899–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L899-L912) `get_item_group_condition`

**Tests cited** `TestStockLedgerReport.test_item_group_filter_lists_only_permitted_items`

---

<a id="e-stk-rpt-2-201"></a>

### E-STK-RPT-2-201 · Item details added to ledger lines

`report` · trigger `report:Stock Ledger, called-by:Available Serial No report` · applies to Stock Ledger report · confidence high

For the selected items, or else the items found in the listed ledger rows, the report reads name, item name, description, item group, brand and stock unit, and with `include_uom` also the conversion factor of that unit from `UOM Conversion Detail`, keeping the first record per item. With no items at all nothing is read. These values are copied onto every ledger row, replacing any row field of the same name.

**Evidence** [stock_ledger.py L593–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L593-L621) `get_item_details`; [stock_ledger.py L86–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L86-L89) `execute`

---

<a id="e-stk-rpt-2-202"></a>

### E-STK-RPT-2-202 · What the unused ledger condition builder would filter

`report` · trigger `called-by:none (no caller found in erpnext)` · applies to Stock Ledger report · confidence high

`get_sle_conditions` is marked in the code as unused and nothing calls it, and the report builds its query without it, so it changes no report result and needs no port. It would build a text fragment that joins with "and": a warehouse condition from `get_warehouse_condition` when a `warehouse` filter yields one, an equality test for each of `voucher_no`, `batch_no` and `project` that is set, and a membership test for each inventory dimension filter that is set. With no filter it returns an empty string.

**Evidence** [stock_ledger.py L624–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L624-L642) `get_sle_conditions`

---

<a id="e-stk-rpt-2-203"></a>

### E-STK-RPT-2-203 · Batch opening is zero for a batch of an unreadable item

`permission` · trigger `called-by:execute when batch_no is set` · applies to Stock Ledger report · confidence high

With a `batch_no` filter, the Stock Ledger first looks up the item of the batch. When the batch has an item and the user may not read that `Item`, the opening row shows zero quantity, average rate and stock value, and no ledger figures are read.

**Evidence** [stock_ledger.py L645–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L645-L653) `get_opening_balance_from_batch`

---

<a id="e-stk-rpt-2-204"></a>

### E-STK-RPT-2-204 · Batch opening balance from ledger rows and bundle lines

`calculation` · trigger `called-by:execute when batch_no is set` · applies to Stock Ledger report · confidence high

The batch opening has two parts that are added together. The first sums quantity and value difference of ledger rows with that `batch_no` that are submitted, not cancelled, of the filtered company and posted before the from date. The second sums quantity and value difference of the batch's submitted bundle lines (`Serial and Batch Entry`) joined to uncancelled ledger rows before the from date. Both parts honour the selected items and the selected warehouses with their descendants. Missing sums count as 0. The average rate is value over quantity, and stays 0 when the combined quantity is 0.

**Edge cases**

- Narrowing by project, voucher number, brand, item group or inventory dimension is not applied to the batch opening.
- A ledger row that both names the batch and has a bundle line for it is counted in both parts.
- The opening row is returned even when both parts are zero.

**Formula**

opening qty = ledger rows naming the batch + bundle lines of the batch; rate = value / qty

**Evidence** [stock_ledger.py L655–731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L655-L731) `get_opening_balance_from_batch`

**Tests cited** `TestStockLedgerReport.test_batch_opening_includes_the_warehouses_of_a_group`

---

<a id="e-stk-rpt-2-205"></a>

### E-STK-RPT-2-205 · Plain opening needs item, warehouse and from date

`report` · trigger `report:Stock Ledger, called-by:Available Serial No report` · applies to Stock Ledger report · confidence high

The plain opening row of the ledger is computed only when an item, a warehouse and a from date are all given; otherwise no opening row is produced and the listed rows are left as they are. A single item code is treated as a list of one. The selected warehouses are expanded to their descendants (rule [E-STK-RPT-2-209](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-209)). When the conditions are met, an opening row is returned even if every figure is zero.

**Edge cases**

- A warehouse filter filled in by the user's warehouse permissions (rule [E-STK-RPT-2-208](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-208)) also satisfies the warehouse requirement in the Stock Ledger.

**Evidence** [stock_ledger.py L734–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L734-L744) `get_opening_balance`; [available_serial_no.py L34–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L34-L34) `execute`; [stock_ledger.py L817–822](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L817-L822) `get_opening_balance`

---

<a id="e-stk-rpt-2-206"></a>

### E-STK-RPT-2-206 · Opening Stock reconciliations on the from date belong to the opening

`calculation` · trigger `called-by:get_opening_balance` · applies to Stock Ledger report, Stock Reconciliation · confidence high

Before the plain opening is computed, the report finds `Stock Reconciliation` vouchers with `purpose` Opening Stock that have uncancelled ledger rows, for the selected items and warehouses, posted exactly on the from date. Every listed row of those vouchers is removed from the caller's list of ledger rows, and their ledger rows on the from date are counted in the opening instead.

**Edge cases**

- The removal changes the caller's list in place, so the Stock Ledger does not list these rows and the Available Serial No report treats them as opening entries.

**Evidence** [stock_ledger.py L746–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L746-L773) `get_opening_balance`; [available_serial_no.py L33–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L33-L39) `execute`

**Tests cited** `TestStockLedgerReport.test_opening_stock_reconciliation_on_from_date_non_midnight_time`

---

<a id="e-stk-rpt-2-207"></a>

### E-STK-RPT-2-207 · Plain opening takes the last balance of every item and warehouse

`calculation` · trigger `called-by:get_opening_balance` · applies to Stock Ledger report · confidence high

For each selected item and warehouse, the plain opening takes the latest uncancelled ledger row before the from date (or of an included opening reconciliation on that date), latest by `posting_datetime`, then `creation`, then name. The `voucher_no`, `project`, `company` and inventory dimension filters are applied before that latest row is chosen. The `qty_after_transaction` and `stock_value` of these rows are summed, an empty result counting as 0. The average rate is total value over total quantity, or 0 when the quantity is 0. No figure is rounded.

**Formula**

opening qty = sum over item-warehouse of last qty_after_transaction

**Evidence** [stock_ledger.py L775–822](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L775-L822) `get_opening_balance`

**Tests cited** `TestStockLedgerReport.test_multi_warehouse_opening_balance_aggregation`

---

<a id="e-stk-rpt-2-208"></a>

### E-STK-RPT-2-208 · Warehouse user permissions restrict the Stock Ledger

`permission` · trigger `report:Stock Ledger` · applies to Stock Ledger report · confidence high

The Stock Ledger reads the warehouses that the user's warehouse permissions allow for `Stock Ledger Entry`. When there are none, nothing is changed. Otherwise the permitted warehouses, intersected with the selected warehouses and their descendants when a warehouse filter is set, are reduced to non-group warehouses, and that list replaces the warehouse filter. When the list is empty the report returns its columns with no rows.

**Edge cases**

- Because the filter is replaced, later steps behave as if the user had selected these warehouses, including the opening balance.

**Evidence** [stock_ledger.py L825–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L825-L839) `apply_permitted_warehouses`; [stock_ledger.py L32–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L32-L33) `execute`; [stock_ledger.py L735–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L735-L736) `get_opening_balance`

**Tests cited** `TestStockLedgerReport.test_opening_of_a_warehouse_the_user_may_not_read_is_hidden`

---

<a id="e-stk-rpt-2-209"></a>

### E-STK-RPT-2-209 · Group warehouses expand to their descendants

`report` · trigger `called-by:get_opening_balance_from_batch, get_opening_balance, apply_permitted_warehouses, get_opening_balance_for_inv_dimension` · applies to Stock Ledger report · confidence high

Selected warehouse names are expanded to every warehouse whose tree bounds `lft` and `rgt` lie within those of a selected one. An empty selection gives an empty list, and names that match nothing are returned as given.

**Evidence** [stock_ledger.py L842–866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L842-L866) `get_matching_warehouses`

---

<a id="e-stk-rpt-2-210"></a>

### E-STK-RPT-2-210 · Text warehouse condition helper

`report` · trigger `called-by:get_sle_conditions` · applies to Stock Ledger report · confidence high

`get_warehouse_condition` returns an empty text when no warehouse is given or none of the names exists. Otherwise it returns a text condition that the ledger warehouse lies within the `lft` and `rgt` bounds of any selected warehouse. A single name is treated as a list of one. Its only caller is `get_sle_conditions`, which is itself unused, so it affects no report.

**Evidence** [stock_ledger.py L869–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L869-L896) `get_warehouse_condition`; [stock_ledger.py L624–628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L624-L628) `get_sle_conditions`

---

<a id="e-stk-rpt-2-211"></a>

### E-STK-RPT-2-211 · Item group condition including sub-groups

`report` · trigger `called-by:get_items, Gross Profit report, Product Bundle Balance report, Itemwise Recommended Reorder Level report` · applies to Stock Ledger report, gross profit, product bundle balance and reorder level reports · confidence high

`get_item_group_condition` restricts items to those whose group lies within the tree bounds of the given `Item Group`, itself included. An unknown group gives no condition. With a query table it returns a query condition and otherwise a text condition.

**Evidence** [stock_ledger.py L899–915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L899-L915) `get_item_group_condition`; [gross_profit.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L20-L20) `<module>`; [product_bundle_balance.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L15-L15) `<module>`; [itemwise_recommended_reorder_level.py L72–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.py#L72-L72) `get_item_info`

---

<a id="e-stk-rpt-2-212"></a>

### E-STK-RPT-2-212 · Opening per item and warehouse under dimension filters

`calculation` · trigger `called-by:execute` · applies to Stock Ledger report · confidence high

With dimension filter values, the opening is summed per item and warehouse from uncancelled ledger rows with `docstatus` below 2 posted before the from date: the sum of quantity and the sum of value difference. The rows are limited to the dimension values (a list matches any of them), the `company` filter and the selected warehouses with their descendants. Items are the resolved item list, or else all items the user's permissions allow. Without a from date there is no opening.

**Edge cases**

- The voucher number filter is not applied to this opening.
- An Opening Stock reconciliation posted on the from date is not moved into this opening, unlike the plain opening.

**Evidence** [stock_ledger.py L918–957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L918-L957) `get_opening_balance_for_inv_dimension`

**Tests cited** `TestStockLedgerReport.test_project_opening_counts_only_permitted_items`, `TestStockLedgerReport.test_project_filter_keeps_the_opening_without_a_warehouse`

---

<a id="e-stk-rpt-2-213"></a>

### E-STK-RPT-2-213 · Single opening row of a dimension filtered ledger

`calculation` · trigger `called-by:execute` · applies to Stock Ledger report · confidence high

The per item and warehouse openings of a dimension filtered ledger are added into one opening row with total quantity, total stock value and an average rate of value over quantity, or 0 when the quantity is 0. Without openings the result is empty and no opening row is shown.

**Evidence** [stock_ledger.py L960–973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L960-L973) `get_inv_dimension_opening_row`; [stock_ledger.py L67–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L67-L67) `execute`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-2-214"></a>

### E-STK-RPT-2-214 · Which filters are treated as dimension filters

`report` · trigger `called-by:execute` · applies to Stock Ledger report · confidence high

Every inventory dimension whose filter has a value is treated as a dimension filter. A `project` filter is treated the same way when no `Inventory Dimension` has Project as its reference document.

**Evidence** [stock_ledger.py L976–987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L976-L987) `get_inv_dimension_wise_value`

---

<a id="e-stk-rpt-2-215"></a>

### E-STK-RPT-2-215 · Cancelled voucher report checks its filters and lists rows

`report` · trigger `report:Stock Ledger Entries of Cancelled Vouchers` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

The report refuses a from date later than the to date and a missing `company`, then checks that the user may see that company. It returns its columns and the ledger rows that are still active although their voucher is cancelled. It is available to the roles Stock Manager and System Manager.

**Refused when**

- Refused when the from date is later than the to date.
- Refused when no company is selected.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L11–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L11-L20) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [stock_ledger_entries_of_cancelled_vouchers.json L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.json#L1-L32) `<module>`

**Tests cited** `TestStockLedgerEntriesOfCancelledVouchers.test_company_is_mandatory`

---

<a id="e-stk-rpt-2-216"></a>

### E-STK-RPT-2-216 · Company permission of the cancelled voucher report

`permission` · trigger `called-by:execute` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

When the user permissions restrict the `company` link of `Stock Ledger Entry` and the chosen company is not among the allowed values, the report is refused with a permission error. Without such a restriction any company is accepted.

**Refused when**

- Refused with a permission error when the chosen company is outside the user permissions.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L23–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L23-L29) `validate_company_permission`

**Tests cited** `TestStockLedgerEntriesOfCancelledVouchers.test_company_user_permission`

---

<a id="e-stk-rpt-2-217"></a>

### E-STK-RPT-2-217 · User permission values that apply to stock ledger rows

`permission` · trigger `called-by:validate_company_permission and apply_filters` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

For every link field of `Stock Ledger Entry` that does not ignore user permissions, the allowed values are the user's permitted records of the linked type whose permission applies to all documents or specifically to `Stock Ledger Entry`. Fields without any such value are unrestricted, and a user without user permissions gets no restriction at all. The permissions are read directly because the report roles have no role permission on the ledger.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L32–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L32-L58) `get_allowed_values`

---

<a id="e-stk-rpt-2-218"></a>

### E-STK-RPT-2-218 · Columns of the cancelled voucher report

`report` · trigger `report:Stock Ledger Entries of Cancelled Vouchers` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

The columns are ledger entry, voucher type, voucher number, posting date, item, warehouse, quantity, stock value difference and the uncancelled serial and batch bundle.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L61–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L61-L123) `get_columns`

---

<a id="e-stk-rpt-2-219"></a>

### E-STK-RPT-2-219 · Cancelled voucher rows are collected per voucher type and sorted

`report` · trigger `report:Stock Ledger Entries of Cancelled Vouchers` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

The rows are collected separately for every voucher type concerned and then sorted together, ascending by posting date and then voucher number.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L126–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L126-L132) `get_data`

---

<a id="e-stk-rpt-2-220"></a>

### E-STK-RPT-2-220 · Voucher types inspected for cancelled vouchers

`report` · trigger `called-by:get_data` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

A selected `voucher_type` is the only type inspected. Otherwise the types are the distinct voucher types of the active ledger rows that pass the report filters. Types without a database table are dropped.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L135–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L135-L143) `get_voucher_types`

---

<a id="e-stk-rpt-2-221"></a>

### E-STK-RPT-2-221 · Active ledger rows of cancelled vouchers

`report` · trigger `called-by:get_data` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

For one voucher type the report joins active ledger rows to their voucher and keeps those whose voucher has `docstatus` 2. It also shows a submitted serial and batch bundle that matches the row voucher type, voucher number, voucher line, item and warehouse, when there is one.

**Edge cases**

- A voucher that no longer exists is not listed, because the voucher table is joined.
- When several submitted bundles match one ledger row, the join lists that row once per bundle.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L146–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L146-L178) `get_uncancelled_entries`

---

<a id="e-stk-rpt-2-222"></a>

### E-STK-RPT-2-222 · Filters and user permission conditions on the cancelled voucher rows

`permission` · trigger `called-by:get_voucher_types and get_uncancelled_entries` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

The cancelled voucher report considers only ledger rows with `is_cancelled` 0. The `company`, `item_code` and `warehouse` filters are exact matches, so a group warehouse does not include its children. The from and to dates limit the posting date inclusively when given. Each user permission restriction on a ledger link field adds a condition that the field is among the allowed values. When the system setting `apply_strict_user_permissions` is off, rows with that field empty are also allowed.

**Settings**

- System Settings `apply_strict_user_permissions`: when on, rows with an empty restricted field are excluded.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L181–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L181-L202) `apply_filters`

**Tests cited** `TestStockLedgerEntriesOfCancelledVouchers.test_company_user_permission`

---

<a id="e-stk-rpt-2-223"></a>

### E-STK-RPT-2-223 · User permission check on every record the repair changes

`permission` · trigger `called-by:fix_uncancelled_entries` · applies to Stock Ledger Entries of Cancelled Vouchers report · confidence high

A user with no user permissions passes. Otherwise the voucher, every ledger row of the voucher (cancelled ones included) and every serial and batch bundle that the repair would cancel must each pass the user permission check. The first record that does not stops the request.

**Refused when**

- Refused with a permission error naming the voucher when any affected record is not permitted.

**Porting notes**

- The check runs voucher by voucher inside the loop, so a refusal can come after earlier vouchers were already repaired within the same request.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L226–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L226-L253) `validate_voucher_permission`

**Tests cited** `TestStockLedgerEntriesOfCancelledVouchers.test_restricted_bundle_blocks_repair`

---

<a id="e-stk-rpt-2-224"></a>

### E-STK-RPT-2-224 · Cancelling the stale ledger rows of one voucher

`posting` · trigger `called-by:fix_uncancelled_entries` · applies to Stock Ledger Entries of Cancelled Vouchers report, Stock Ledger Entry · confidence high

The repair reads the active ledger rows of the voucher (`is_cancelled` 0), ordered by posting time and creation. With none it does nothing, and bundles are left untouched. Otherwise every active row of the voucher is marked cancelled with the current time and user by a direct update, the voucher's bundles are cancelled (rule [E-STK-RPT-2-226](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-226)) and later entries are queued for reposting (rule [E-STK-RPT-2-227](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-227)). No reversing ledger rows are created.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | n/a | n/a | rows are flagged cancelled, no amounts are written | none |

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L256–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L256-L269) `fix_voucher`; [stock_ledger.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L429-L435) `set_as_cancel`

**Tests cited** `TestStockLedgerEntriesOfCancelledVouchers.test_fix_reposts_future_entries`

---

<a id="e-stk-rpt-2-225"></a>

### E-STK-RPT-2-225 · Which serial and batch bundles the repair cancels

`state` · trigger `called-by:validate_voucher_permission and cancel_serial_and_batch_bundles` · applies to Stock Ledger Entries of Cancelled Vouchers report, Serial and Batch Bundle · confidence high

The bundles are those of the same voucher type and number with a `docstatus` other than 0 that are either not yet flagged cancelled or still submitted. Bundles recorded under a different voucher type, such as a POS invoice or asset repair, are not included.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L272–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L272-L279) `get_bundles_to_cancel`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-2-226"></a>

### E-STK-RPT-2-226 · Bundles are cancelled directly and unlinked from the ledger

`state` · trigger `called-by:fix_voucher` · applies to Stock Ledger Entries of Cancelled Vouchers report, Serial and Batch Bundle · confidence high

Each affected bundle and its entry lines are set to cancelled with `docstatus` 2 by direct update, and ledger rows that point to these bundles lose the bundle link. Without bundles nothing is changed.

**Porting notes**

- The direct update skips the document events of the bundle.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L282–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L282-L301) `cancel_serial_and_batch_bundles`

---

<a id="e-stk-rpt-2-227"></a>

### E-STK-RPT-2-227 · Reposting queued after the repair

`automation` · trigger `called-by:fix_voucher` · applies to Stock Ledger Entries of Cancelled Vouchers report, Repost Item Valuation · confidence high

For every distinct item and warehouse among the cancelled rows, one `Repost Item Valuation` based on Item and Warehouse is created and submitted from the posting date and time of the earliest such row, with the row company. Permissions and link checks are ignored for that document.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L304–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L304-L325) `repost_future_entries`; [stock_controller.py L3315–3334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3315-L3334) `create_repost_item_valuation_entry`; [stock_controller.py L3317–3334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3317-L3334) `create_repost_item_valuation_entry`

**Tests cited** `TestStockLedgerEntriesOfCancelledVouchers.test_fix_reposts_future_entries`

---

<a id="e-stk-rpt-2-228"></a>

### E-STK-RPT-2-228 · Invariant check report returns annotated ledger rows

`report` · trigger `report:Stock Ledger Invariant Check` · applies to Stock Ledger Invariant Check report · confidence high

The Stock Ledger Invariant Check returns its columns and the active ledger rows of the item and warehouse given in the filters, each annotated with consistency figures. The server does not check that the two filters are filled in. The report is offered to the System Manager role.

**Evidence** [stock_ledger_invariant_check.py L35–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L35-L38) `execute`; [stock_ledger_invariant_check.py L41–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L41-L43) `get_data`; [stock_ledger_invariant_check.json L1–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.json#L1-L27) `<module>`

---

<a id="e-stk-rpt-2-229"></a>

### E-STK-RPT-2-229 · Ledger rows read by the invariant check

`report` · trigger `called-by:get_data` · applies to Stock Ledger Invariant Check report · confidence high

All uncancelled ledger rows of the selected item and warehouse are read, ordered by posting time and creation, with no date limit and no permission filtering.

**Evidence** [stock_ledger_invariant_check.py L46–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L46-L52) `get_stock_ledger_entries`; [stock_ledger_invariant_check.py L12–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L12-L32) `<module>`

---

<a id="e-stk-rpt-2-230"></a>

### E-STK-RPT-2-230 · Expected running quantity and value of the invariant check

`calculation` · trigger `called-by:Stock Ledger Invariant Check get_data, Stock Ledger Variance get_data, StockLedgerAudit.get_first_incorrect_sle (scheduler:weekly)` · applies to Stock Ledger Invariant Check report, Stock Ledger Variance report · confidence high

The check starts its running quantity and value from the `qty_after_transaction` and `stock_value` of an opening row passed by the caller, or from 0. It adds each row's quantity and value difference in posting order. For a `Stock Reconciliation` row with no batch, no bundle and not an adjustment entry, the running expected quantity is replaced by the `qty` of its reconciliation line, or by the row's balance when the line is not found; the running value is not reset. A row with negative quantity also gets a consumption rate of value difference over quantity. A row with a batch gets the batch's `use_batchwise_valuation` flag.

**Formula**

balance_qty += actual_qty; balance_stock_value += stock_value_difference

**Evidence** [stock_ledger_invariant_check.py L55–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L55-L86) `add_invariant_check_fields`; [stock_ledger_audit.py L112–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger_audit.py#L112-L113) `StockLedgerAudit.get_first_incorrect_sle`

**Tests cited** `TestStockLedgerInvariantCheck.test_show_incorrect_entries`

---

<a id="e-stk-rpt-2-231"></a>

### E-STK-RPT-2-231 · Difference figures of the invariant check

`calculation` · trigger `called-by:get_data and Stock Ledger Variance get_data` · applies to Stock Ledger Invariant Check report, Stock Ledger Variance report · confidence high

Each row gets the stock value divided by the quantity after the transaction (empty when that quantity is zero), the quantity difference between the ledger balance and the expected one, the gap between the ledger valuation rate and that derived rate (empty when the derived rate is empty or zero), and the difference between the summed value differences and the ledger stock value.

**Formula**

difference_in_qty = qty_after_transaction - expected; diff_value_diff = summed differences - stock_value

**Evidence** [stock_ledger_invariant_check.py L88–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L88-L98) `add_invariant_check_fields`

---

<a id="e-stk-rpt-2-232"></a>

### E-STK-RPT-2-232 · Which rows the invariant check compares with a queue

`calculation` · trigger `called-by:add_invariant_check_fields` · applies to Stock Ledger Invariant Check report, Stock Ledger Variance report · confidence high

Queue figures are computed for a row only when the valuation method is not Moving Average and the row has no serial and batch bundle, no serial number and no batch that is valued batch-wise. The valuation method is the item's own, or else that of the warehouse's company (with no company, the Stock Settings method, or FIFO). A row that is skipped keeps its queue figures empty.

**Evidence** [stock_ledger_invariant_check.py L114–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L114-L120) `maintains_fifo_queue`; [stock_ledger_invariant_check.py L60–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L60-L71) `add_invariant_check_fields`; [stock_ledger_invariant_check.py L100–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L100-L101) `add_invariant_check_fields`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`

**Tests cited** `TestStockLedgerInvariantCheck.test_moving_average_item_skips_fifo_queue_checks`, `TestStockLedgerInvariantCheck.test_batch_item_skips_fifo_queue_checks`

---

<a id="e-stk-rpt-2-233"></a>

### E-STK-RPT-2-233 · Queue totals and queue differences

`calculation` · trigger `called-by:add_invariant_check_fields` · applies to Stock Ledger Invariant Check report, Stock Ledger Variance report · confidence high

The lots of `stock_queue` (quantity and rate, a missing rate counting as 0; an empty queue text counting as no lots) are totalled into queue quantity and queue value. The queue rate is value over quantity, empty when the quantity is 0. The differences of the ledger balance quantity and stock value to the queue totals are recorded, and the ledger valuation rate minus the queue rate, which is empty when the queue rate is empty or 0. When the previous row also has a queue value, the change in queue value (each side rounded to the stock value precision) and that change minus the row's value difference are recorded; otherwise both stay empty.

**Formula**

fifo_stock_diff = round(queue value) - round(previous queue value); fifo_difference_diff = fifo_stock_diff - stock_value_difference

**Evidence** [stock_ledger_invariant_check.py L123–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L123-L145) `add_fifo_fields`

**Tests cited** `TestStockLedgerInvariantCheck.test_null_rate_in_fifo_queue_is_valued_at_zero`

---

<a id="e-stk-rpt-2-234"></a>

### E-STK-RPT-2-234 · When an invariant check row counts as correct

`validation` · trigger `called-by:add_invariant_check_fields and Stock Ledger Variance has_difference` · applies to Stock Ledger Invariant Check report, Stock Ledger Variance report · confidence high

A row is correct when the quantity difference and queue quantity difference round to zero at the float precision, the value difference, queue value difference and queue change difference round to zero at the stock value precision, and the absolute rate gap times the quantity after the transaction is below one unit of that precision. Missing figures count as zero; the queue rate difference is not part of the test.

**Edge cases**

- The float precision is the system value, or 3 when unset; the stock value precision is that of the ledger's stock value field.

**Formula**

abs(valuation_diff * qty_after_transaction) &lt; 1 / 10^currency_precision

**Evidence** [stock_ledger_invariant_check.py L148–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L148-L156) `is_sle_has_correct_data`; [stock_ledger_invariant_check.py L64–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L64-L65) `add_invariant_check_fields`; [utils.py L957–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L957-L958) `get_stock_value_precision`

**Tests cited** `TestStockLedgerInvariantCheck.test_rounded_stock_values_are_not_incorrect`

---

<a id="e-stk-rpt-2-235"></a>

### E-STK-RPT-2-235 · Showing only entries from the first incorrect one

`report` · trigger `report:Stock Ledger Invariant Check` · applies to Stock Ledger Invariant Check report · confidence high

With `show_incorrect_entries` the report returns nothing when every row is correct. Otherwise it returns the rows starting one row before the first incorrect one, or from the first row when that one is already incorrect.

**Evidence** [stock_ledger_invariant_check.py L103–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L103-L111) `add_invariant_check_fields`

**Tests cited** `TestStockLedgerInvariantCheck.test_show_incorrect_entries`

---

<a id="e-stk-rpt-2-236"></a>

### E-STK-RPT-2-236 · Invariant check columns and highlighting

`report` · trigger `report:Stock Ledger Invariant Check` · applies to Stock Ledger Invariant Check report · confidence high

The columns show the entry identity and voucher, batch and bundle, the quantity and rates, the expected and ledger quantities with their difference, the queue quantity and value with their differences, the summed value change, valuation rates from ledger, queue and value over quantity, and their differences. In the browser a difference column is coloured red when its absolute value exceeds 0.001.

**Evidence** [stock_ledger_invariant_check.py L159–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L159-L240) `get_columns`; [stock_ledger_invariant_check.py L241–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L241-L321) `get_columns`; [stock_ledger_invariant_check.js L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.js#L4-L12) `<module>`; [stock_ledger_invariant_check.js L42–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.js#L42-L48) `<module>`

---

<a id="e-stk-rpt-2-237"></a>

### E-STK-RPT-2-237 · Stock Ledger Variance report entry

`report` · trigger `report:Stock Ledger Variance` · applies to Stock Ledger Variance report · confidence high

The report copies its filters into a mutable form and returns its columns and the variance rows. It takes no date range.

**Evidence** [stock_ledger_variance.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.py#L14-L21) `execute`

---

<a id="e-stk-rpt-2-238"></a>

### E-STK-RPT-2-238 · Variance report columns

`report` · trigger `report:Stock Ledger Variance` · applies to Stock Ledger Variance report · confidence high

The Stock Ledger Variance columns are, in order: ledger entry, posting date, posting time, creation, item, warehouse, valuation method, voucher type and number, batch, batch-wise valuation flag, quantity change, incoming rate, consumption rate, ledger quantity, expected quantity and their difference, the queue contents (`stock_queue`), queue quantity and its difference, balance value, queue value and their difference, value change, summed value change and its difference to the balance value, queue value change and its difference to the value change, valuation rate, queue valuation rate and their difference, and value over quantity with its difference to the valuation rate.

**Evidence** [stock_ledger_variance.py L24–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.py#L24-L160) `get_columns`; [stock_ledger_variance.py L161–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.py#L161-L197) `get_columns`

---

<a id="e-stk-rpt-2-239"></a>

### E-STK-RPT-2-239 · Variance report shows the first faulty entry of each item and warehouse

`report` · trigger `report:Stock Ledger Variance` · applies to Stock Ledger Variance report · confidence high

For every item and warehouse pair found, the invariant check is run over its whole ledger. The first annotated row with a difference of the chosen kind is added with the item, warehouse and valuation method, and the rest of that pair is not examined. The valuation method used for this test and shown is the item's, or else that of the filtered company. Pairs without ledger rows are skipped.

**Edge cases**

- This method choice does not fall back to Stock Settings or FIFO; when neither is set the pair is tested as a queue valued item.

**Porting notes**

- The whole ledger of every pair is loaded and annotated, one pair after another.

**Evidence** [stock_ledger_variance.py L200–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.py#L200-L234) `get_data`; [stock_ledger_variance.py L201–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.py#L201-L203) `get_data`

---

<a id="e-stk-rpt-2-240"></a>

### E-STK-RPT-2-240 · Item and warehouse pairs checked for variance

`report` · trigger `called-by:get_data` · applies to Stock Ledger Variance report · confidence high

Pairs come from `Bin` records of stock items in non-group warehouses of the company, narrowed by item and warehouse filters. Disabled items and disabled warehouses are left out unless `include_disabled` is set.

**Evidence** [stock_ledger_variance.py L237–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.py#L237-L265) `get_item_warehouse_combinations`

---

<a id="e-stk-rpt-2-241"></a>

### E-STK-RPT-2-241 · Differences considered by the variance report depend on the valuation method

`calculation` · trigger `called-by:get_data` · applies to Stock Ledger Variance report · confidence high

For Moving Average the quantity difference is rounded at the float precision and the value difference and valuation rate difference at the stock value precision, using ledger figures only. For other methods the value difference also takes the queue value or queue change difference, the quantity difference also the queue quantity difference, and the valuation difference also the queue rate difference, whenever the ledger figure rounds to zero.

**Edge cases**

- The valuation rate gap is tested here without multiplying by the quantity, unlike the invariant check.

**Evidence** [stock_ledger_variance.py L268–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.py#L268-L284) `has_difference`

**Tests cited** `TestStockLedgerVariance.test_emptied_fifo_queue_is_reported_on_its_own_entry`

---

<a id="e-stk-rpt-2-242"></a>

### E-STK-RPT-2-242 · Kind of difference selected in the variance report

`report` · trigger `called-by:get_data` · applies to Stock Ledger Variance report · confidence high

With `difference_in` set to Qty, Value or Valuation only that difference counts. With any other value, including none, a row is reported when any of the three differs.

**Evidence** [stock_ledger_variance.py L286–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.py#L286-L295) `has_difference`

---

<a id="e-stk-rpt-2-243"></a>

### E-STK-RPT-2-243 · Projected quantity report assembly

`report` · trigger `report:Stock Projected Qty` · applies to Stock Projected Qty report · confidence high

The Stock Projected Qty report shows a notice when a submitted `Repost Item Valuation` is Queued or In Progress. It reads the bins and the eligible items and builds one row per bin, in item and warehouse order. A bin is skipped when its item is not eligible (not a stock item, disabled, past its end of life, or not the filtered item), when a `brand` is selected and differs, or when an `item_group` is selected and the item's group is neither that group nor below it.

**Evidence** [stock_projected_qty.py L18–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L18-L43) `execute`; [utils.py L776–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L776-L783) `is_reposting_item_valuation_in_progress`; [stock_projected_qty.py L251–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L251-L251) `get_bin_list`; [stock_projected_qty.py L298–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L298-L311) `get_item_map`

---

<a id="e-stk-rpt-2-244"></a>

### E-STK-RPT-2-244 · POS reservations are deducted from projected quantity

`calculation` · trigger `called-by:execute` · applies to Stock Projected Qty report · confidence high

For each listed bin the quantity reserved by POS invoices for that item and warehouse is read and, when non-zero, subtracted from the bin projected quantity; it is also shown in its own column. It counts submitted `POS Invoice` item and packed item quantities whose invoice has no consolidated invoice yet.

**Formula**

projected = bin projected_qty - reserved_qty_for_pos

**Evidence** [stock_projected_qty.py L52–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L52-L54) `execute`; [pos_invoice.py L1057–1073](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1057-L1073) `get_pos_reserved_qty_from_table`; [pos_invoice.py L1048–1054](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1048-L1054) `get_pos_reserved_qty_map`

**Tests cited** `TestStockProjectedQty.test_shortage_qty_takes_off_pos_reserved_qty`

---

<a id="e-stk-rpt-2-245"></a>

### E-STK-RPT-2-245 · Reorder levels and shortage quantity

`calculation` · trigger `called-by:execute` · applies to Stock Projected Qty report · confidence high

The reorder level and reorder quantity are those of the item reorder row for the bin warehouse, the last one winning, else 0. When either is non-zero and the level is above the projected quantity, the shortage is level minus projected quantity; otherwise it is 0.

**Edge cases**

- The projected quantity used is the one after the POS deduction.

**Formula**

shortage = level - projected, when (level or reorder qty) and level &gt; projected

**Evidence** [stock_projected_qty.py L45–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L45-L58) `execute`

**Tests cited** `TestStockProjectedQty.test_shortage_qty_from_reorder_level`, `TestStockProjectedQty.test_shortage_qty_takes_off_pos_reserved_qty`

---

<a id="e-stk-rpt-2-246"></a>

### E-STK-RPT-2-246 · Columns of a projected quantity row

`report` · trigger `report:Stock Projected Qty` · applies to Stock Projected Qty report · confidence high

Each row gives item, name, description, item group, brand, warehouse, stock unit, actual, planned, requested, ordered, reserved, production reserved, production plan reserved, subcontract reserved, POS reserved, reserved stock, projected, reorder level, reorder quantity and shortage.

**Evidence** [stock_projected_qty.py L60–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L60-L84) `execute`; [stock_projected_qty.py L93–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L93-L230) `get_columns`

---

<a id="e-stk-rpt-2-247"></a>

### E-STK-RPT-2-247 · Projected quantity in an included unit

`report` · trigger `report:Stock Projected Qty` · applies to Stock Projected Qty report · confidence high

With `include_uom` each row uses the conversion factor of its item for that unit, and every convertible quantity column gets an extra column with the quantity divided by the factor, empty when there is no factor.

**Evidence** [stock_projected_qty.py L86–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L86-L90) `execute`; [utils.py L686–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L686-L724) `update_included_uom_in_report`

**Tests cited** `TestStockProjectedQty.test_include_uom_leaves_items_without_that_uom_blank`

---

<a id="e-stk-rpt-2-248"></a>

### E-STK-RPT-2-248 · Server method that repairs the selected cancelled vouchers

`state` · trigger `api:erpnext.stock.report.stock_ledger_entries_of_cancelled_vouchers.stock_ledger_entries_of_cancelled_vouchers.fix_uncancelled_entries, client` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

`fix_uncancelled_entries` may be called only by a Stock Manager or System Manager. It takes the selected report rows, as a list or JSON text, and reduces them to distinct pairs of voucher type and voucher number. A voucher whose `docstatus` is no longer 2 is skipped without a message, because the data sent by the browser may be stale. For each remaining voucher the user permissions are checked (rule [E-STK-RPT-2-223](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-223)) and the voucher is repaired (rule [E-STK-RPT-2-224](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-224)). A success message is then shown once, saying that the ledger entries of the selected vouchers were cancelled and reposting was queued, even when every voucher was skipped.

**Refused when**

- Refused with a permission error when the user has neither the Stock Manager nor the System Manager role.
- Refused with a permission error when a record the repair would change is not permitted to the user (rule [E-STK-RPT-2-223](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-223)).

**Edge cases**

- The repair covers the whole voucher, not only the item and warehouse of the selected row.
- The browser button asks for at least one checked row and a confirmation, and refreshes the report afterwards.

**Porting notes**

- The method commits nothing itself between vouchers, so it relies on the framework request transaction to undo earlier vouchers when a later one is refused.

**Evidence** [stock_ledger_entries_of_cancelled_vouchers.py L205–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L205-L223) `fix_uncancelled_entries`; [stock_ledger_entries_of_cancelled_vouchers.js L55–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.js#L55-L76) `<module>`

**Tests cited** `TestStockLedgerEntriesOfCancelledVouchers.test_fix_requires_stock_manager`, `TestStockLedgerEntriesOfCancelledVouchers.test_fix_reposts_future_entries`

**Audit** round 3 (after the re-read): faithful

---
