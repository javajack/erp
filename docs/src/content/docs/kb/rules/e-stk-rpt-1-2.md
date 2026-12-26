---
title: "E-STK-RPT-1: rules 121 to 240"
description: "Rule catalogue for Stock reports (part 1), part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Stock reports (part 1)](/kb/inventory/e-stk-rpt-1/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rpt-1-121"></a>

### E-STK-RPT-1-121 · Signed per-serial movement history

`calculation` · trigger `called-by:get_data` · applies to Incorrect Serial No Valuation · confidence high

Each entry is expanded to one movement per serial number. For a bundled entry, the quantity is the bundle entry's quantity and the value is its `incoming_rate`, negated when the quantity is not above 0. For an entry with serial number text, each number moves +1 when `actual_qty` is above 0 and -1 otherwise, with the entry's rate, negated for outward movements. Entries with neither are skipped.

**Formula**

movement value = rate * sign(quantity)

**Evidence** [incorrect_serial_no_valuation.py L46–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_no_valuation/incorrect_serial_no_valuation.py#L46-L68) `prepare_serial_nos`

---

<a id="e-stk-rpt-1-122"></a>

### E-STK-RPT-1-122 · Serial number flagged as incorrectly valued

`validation` · trigger `called-by:get_incorrect_serial_nos` · applies to Incorrect Serial No Valuation, Serial No · confidence high

Running quantity and running value are accumulated over all movements of a serial number. It is flagged if, after any movement dated on or after From Date (any movement when there is no From Date), the running quantity is 0 while the value is not 0, or the running quantity is below 0. The comparisons are exact, without rounding.

**Evidence** [incorrect_serial_no_valuation.py L96–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_no_valuation/incorrect_serial_no_valuation.py#L96-L108) `check_incorrect_serial_data`

**Tests cited** `TestIncorrectSerialNoValuation.test_period_discrepancy_uses_opening_balance_without_showing_history`

---

<a id="e-stk-rpt-1-123"></a>

### E-STK-RPT-1-123 · Listing and totals of flagged serial numbers

`report` · trigger `called-by:get_data` · applies to Incorrect Serial No Valuation · confidence high

For each flagged serial number, its movements dated on or after From Date are listed. Its full-history quantity and value are added to an overall balance row. A serial total row and blank separator follow unless both its total quantity and value are exactly 0. The overall balance row is always appended last, even when nothing is flagged.

**Evidence** [incorrect_serial_no_valuation.py L71–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_serial_no_valuation/incorrect_serial_no_valuation.py#L71-L93) `get_incorrect_serial_nos`

---

<a id="e-stk-rpt-1-124"></a>

### E-STK-RPT-1-124 · Incorrect Stock Value Report preconditions

`validation` · trigger `report:Incorrect Stock Value Report` · applies to Incorrect Stock Value Report, Company, Account · confidence high

The report runs only for a company with perpetual inventory enabled and only when a stock account is selected. A missing company falls back to the default company for the perpetual inventory check.

**Settings**

- Company `enable_perpetual_inventory` must be on.

**Refused when**

- Perpetual inventory is not enabled for the company.
- No stock account is selected.

**Evidence** [incorrect_stock_value_report.py L16–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L16-L28) `execute`; [__init__.py L79–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L79-L91) `is_perpetual_inventory_enabled`

**Tests cited** `TestIncorrectStockValueReport.test_account_is_required`

---

<a id="e-stk-rpt-1-125"></a>

### E-STK-RPT-1-125 · Starting date found from the first account and stock mismatch

`calculation` · trigger `called-by:get_data` · applies to Incorrect Stock Value Report, GL Entry, Stock Ledger Entry · confidence high

A given From Date is used as is. Without one, the search starts at the earliest posting date of any Stock Ledger Entry and steps one day at a time up to today, returning the first date on which the account balance and stock value differ by more than 0.1. If none is found, or the ledger is empty, the report is empty.

**Edge cases**

- When a From Date is supplied it is also passed into the search function, but the report itself uses it directly and performs no mismatch search.

**Porting notes**

- The search runs balance queries for each day and can be slow on long histories.

**Evidence** [incorrect_stock_value_report.py L31–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L31-L48) `get_unsync_date`; [incorrect_stock_value_report.py L51–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L51-L54) `get_data`

**Tests cited** `TestIncorrectStockValueReport.test_differences_dated_today_are_checked`

---

<a id="e-stk-rpt-1-126"></a>

### E-STK-RPT-1-126 · Account balance and stock value compared on a date

`calculation` · trigger `called-by:get_unsync_date` · applies to Account, Warehouse, Stock Ledger Entry · confidence high

The account side is the account balance on the date in company currency. The stock side is the sum of `stock_value_difference` of non-cancelled ledger rows of the company up to that date. When the company has more than one non-group Stock account, only non-group warehouses mapped to this account are summed. Both sides are rounded to the precision of the Journal Entry Account debit in account currency.

**Edge cases**

- With several stock accounts but no warehouse mapped to this one, the warehouse restriction is empty and the whole company's stock value is summed.

**Evidence** [utils.py L2045–2079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2045-L2079) `get_stock_and_account_balance`; [utils.py L72–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L72-L96) `get_stock_value_on`; [incorrect_stock_value_report.py L41–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L41-L43) `get_unsync_date`

---

<a id="e-stk-rpt-1-127"></a>

### E-STK-RPT-1-127 · Warehouses belonging to the selected stock account

`report` · trigger `called-by:get_data` · applies to Incorrect Stock Value Report, Warehouse, Account · confidence high

If the company has at most one non-group account of type Stock, no warehouse restriction is used. Otherwise only non-group warehouses whose resolved inventory account is the selected account are used, and if there are none the report is empty.

**Evidence** [incorrect_stock_value_report.py L77–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L77-L95) `get_account_warehouses`; [incorrect_stock_value_report.py L56–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L56-L58) `get_data`

**Tests cited** `TestIncorrectStockValueReport.test_rows_of_warehouses_under_another_account_are_left_out`

---

<a id="e-stk-rpt-1-128"></a>

### E-STK-RPT-1-128 · Inventory account resolved per warehouse

`defaulting` · trigger `called-by:get_account_warehouses` · applies to Warehouse, Account, Company · confidence medium

A warehouse's inventory account is its own `account`; when it has none, the account is resolved by the warehouse account helper using parent warehouses and the company's stock accounts, without raising an error. Warehouses that end up with no account are left out.

**Open questions**

- The exact fallback order is defined by the warehouse account helper outside this package.

**Evidence** [__init__.py L33–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L33-L55) `get_warehouse_account_map`; [incorrect_stock_value_report.py L91–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L91-L95) `get_account_warehouses`

---

<a id="e-stk-rpt-1-129"></a>

### E-STK-RPT-1-129 · Stock value breaks against the running ledger value

`calculation` · trigger `called-by:execute` · applies to Incorrect Stock Value Report, Stock Ledger Entry · confidence high

Entries of the company from the starting date onward, with no upper date limit, non-cancelled, in the relevant warehouses and ordered by posting date-time and creation, are checked per item and warehouse. The expected stock value is the running value plus the entry's `stock_value_difference`. An entry is listed when its stored `stock_value` differs from it by more than 0.1, showing the expected value and absolute difference. The running value then continues from the expected value, not the stored one.

**Formula**

expected value = previous expected value + stock value difference

**Evidence** [incorrect_stock_value_report.py L60–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L60-L74) `get_data`; [incorrect_stock_value_report.py L98–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L98-L119) `get_entries_from`

**Tests cited** `TestIncorrectStockValueReport.test_later_entries_of_the_same_day_follow_the_running_value`, `TestIncorrectStockValueReport.test_wrong_stock_value_is_found_when_the_ledger_matches_the_accounts`

---

<a id="e-stk-rpt-1-130"></a>

### E-STK-RPT-1-130 · Running stock value before the starting date

`calculation` · trigger `called-by:get_data` · applies to Incorrect Stock Value Report, Stock Ledger Entry · confidence high

The starting running value per item and warehouse is the sum of `stock_value_difference` of the company's non-cancelled entries dated before the starting date, for the items and warehouses that occur in the checked entries; a pair with none starts at 0. Columns show the entry, posting date and time, voucher, item, warehouse, expected value, stored value and difference.

**Evidence** [incorrect_stock_value_report.py L122–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L122-L140) `get_stock_values_before`; [incorrect_stock_value_report.py L143–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L143-L195) `get_columns`

---

<a id="e-stk-rpt-1-131"></a>

### E-STK-RPT-1-131 · Item Balance (Simple) lists every item with its bin quantities

`report` · trigger `report:Item Balance (Simple)` · applies to Item Balance (Simple), Item, Bin · confidence high

The report left-joins every Item to its Bin records and shows item code, name, group, brand, description, warehouse and balance quantity (`actual_qty`). Items without a Bin appear once with blank warehouse and quantity. It reads no filters, so disabled items and zero quantities are included. Company restrictions on the Item master limit the items when they apply to the user.

**Evidence** [item_balance_(simple).py L10–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_balance_(simple)/item_balance_(simple).py#L10-L11) `execute`; [item_balance_(simple).py L14–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_balance_(simple)/item_balance_(simple).py#L14-L35) `get_columns`; [item_balance_(simple).py L38–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_balance_(simple)/item_balance_(simple).py#L38-L59) `get_data`

---

<a id="e-stk-rpt-1-132"></a>

### E-STK-RPT-1-132 · Item Price Stock requires price read permission

`permission` · trigger `report:Item Price Stock` · applies to Item Price Stock, Item Price · confidence high

The report refuses to run unless the user has read permission on Item Price.

**Refused when**

- The user lacks read permission on Item Price.

**Evidence** [item_price_stock.py L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_price_stock/item_price_stock.py#L11-L17) `execute`

**Tests cited** `TestItemPriceStock.test_users_who_cannot_read_item_prices_cannot_run_it`

---

<a id="e-stk-rpt-1-133"></a>

### E-STK-RPT-1-133 · Current item prices combined with bin stock

`report` · trigger `called-by:execute` · applies to Item Price Stock, Item Price, Bin · confidence high

Each Item Price valid today (no `valid_from` or one not after today, and no `valid_upto` or one not before today) is joined to its item and left-joined to the item's Bins, giving one row per price and warehouse. An item filter and Item company restrictions narrow the rows. Price list status and whether the item is disabled are not checked.

**Evidence** [item_price_stock.py L104–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_price_stock/item_price_stock.py#L104-L146) `get_data`

**Tests cited** `TestItemPriceStock.test_only_current_prices_are_listed_with_their_uom_and_party`

---

<a id="e-stk-rpt-1-134"></a>

### E-STK-RPT-1-134 · Item Price Stock row values

`report` · trigger `called-by:get_data` · applies to Item Price Stock · confidence high

A row shows item code and name, the price's brand, warehouse, available stock (`actual_qty`, 0 when missing), stock UOM, price UOM, currency, customer and supplier. A price flagged for buying fills the buying price list and rate, one flagged for selling fills the selling pair, and a price flagged both fills both. Unfilled price lists are blank and rates 0.

**Evidence** [item_price_stock.py L148–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_price_stock/item_price_stock.py#L148-L183) `get_item_price_qty_data`; [item_price_stock.py L20–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_price_stock/item_price_stock.py#L20-L101) `get_columns`

**Tests cited** `TestItemPriceStock.test_price_uom_and_stock_uom_are_shown_apart`

---

<a id="e-stk-rpt-1-135"></a>

### E-STK-RPT-1-135 · Buying and selling rate lookup per price record

`report` · trigger `called-by:get_item_price_qty_data` · applies to Item Price · confidence high

Given the Item Price records found, the buying lookup returns price list and `price_list_rate` for those with `buying` set, and the selling lookup for those with `selling` set. With no records it returns an empty map.

**Evidence** [item_price_stock.py L186–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_price_stock/item_price_stock.py#L186-L209) `get_price_map`

---

<a id="e-stk-rpt-1-136"></a>

### E-STK-RPT-1-136 · Item Prices report row assembly

`calculation` · trigger `report:Item Prices` · applies to Item Prices · confidence high

The report has one row per selected item in item code order with name, group, brand, description, stock UOM, last purchase rate, valuation rate, selling prices, buying prices and BOM rate. The three rates default to 0 and are rounded to the currency precision, or 2 when that precision is zero or unset.

**Evidence** [item_prices.py L13–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L13-L45) `execute`; [item_prices.py L48–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L48-L65) `get_columns`

---

<a id="e-stk-rpt-1-137"></a>

### E-STK-RPT-1-137 · Currency precision source

`calculation` · trigger `called-by:execute` · applies to Item Prices · confidence high

Currency precision is the default `currency_precision` when set, otherwise the number of decimals implied by the default `number_format` (falling back to the pattern #,###.##).

**Evidence** [utils.py L1328–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1328-L1334) `get_currency_precision`; [item_prices.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L26-L26) `execute`

---

<a id="e-stk-rpt-1-138"></a>

### E-STK-RPT-1-138 · Items included in the Item Prices report

`report` · trigger `called-by:execute` · applies to Item Prices, Item · confidence high

The `items` filter keeps only enabled items for Enabled Items only and only disabled items for Disabled Items only; any other value includes all. Company restrictions on the Item master apply.

**Evidence** [item_prices.py L68–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L68-L91) `get_item_details`

---

<a id="e-stk-rpt-1-139"></a>

### E-STK-RPT-1-139 · Current price list text per item

`report` · trigger `called-by:execute` · applies to Item Prices, Item Price, Price List · confidence high

Prices from enabled price lists that are valid today are grouped per item into buying (when `buying` is set) and otherwise selling. Several prices of one group are joined with a comma. A price flagged both buying and selling appears only under buying. The currency symbol of the price list currency is used, or the price's currency code when there is no symbol.

**Evidence** [item_prices.py L97–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L97-L144) `get_price_list`

**Tests cited** `TestItemPrices.test_price_list_shows_current_prices_with_uom_and_party`

---

<a id="e-stk-rpt-1-140"></a>

### E-STK-RPT-1-140 · Price label format

`report` · trigger `called-by:get_price_list` · applies to Item Prices · confidence high

A price is written as currency, rate rounded to 2 decimals, a dash and the price list name, then a slash and UOM when the price has one, then in parentheses the customer, supplier and batch that are set, comma separated.

**Evidence** [item_prices.py L147–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L147-L155) `get_price_label`

---

<a id="e-stk-rpt-1-141"></a>

### E-STK-RPT-1-141 · Last purchase rate per stock unit

`calculation` · trigger `called-by:execute` · applies to Item Prices, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

The candidates are lines of submitted Purchase Orders (dated by transaction date), submitted non-return Purchase Receipts, and submitted non-return Purchase Invoices that update stock. Each rate is `base_rate` divided by `conversion_factor`, so it is in company currency per stock unit. Ordered by item, date and line creation, the last one wins. No company filter applies.

**Formula**

rate = base_rate / conversion_factor

**Evidence** [item_prices.py L158–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L158-L216) `get_last_purchase_rate`

**Tests cited** `TestItemPrices.test_last_purchase_rate_is_per_stock_uom`, `TestItemPrices.test_later_purchase_on_the_same_day_sets_the_last_purchase_rate`, `TestItemPrices.test_later_purchase_return_does_not_set_the_last_purchase_rate`

---

<a id="e-stk-rpt-1-142"></a>

### E-STK-RPT-1-142 · BOM rate per unit

`calculation` · trigger `called-by:execute` · applies to Item Prices, BOM · confidence high

For BOMs that are both active and default, the BOM rate of the produced item is `base_total_cost` divided by the BOM `quantity`, in company currency. The first such BOM returned per item is used; document status is not checked.

**Formula**

bom_rate = base_total_cost / quantity

**Evidence** [item_prices.py L219–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L219-L234) `get_item_bom_rate`

**Tests cited** `TestItemPrices.test_bom_rate_of_a_foreign_currency_bom_is_in_company_currency`

---

<a id="e-stk-rpt-1-143"></a>

### E-STK-RPT-1-143 · Item valuation rate across warehouses

`calculation` · trigger `called-by:execute` · applies to Item Prices, Bin · confidence high

The valuation rate is the quantity-weighted average of Bin `valuation_rate` over Bins with `actual_qty` above 0, across all warehouses and companies.

**Formula**

val_rate = sum(actual_qty * valuation_rate) / sum(actual_qty)

**Evidence** [item_prices.py L237–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L237-L255) `get_valuation_rate`

---

<a id="e-stk-rpt-1-144"></a>

### E-STK-RPT-1-144 · Items with negative projected quantity

`report` · trigger `report:Item Shortage Report` · applies to Item Shortage Report, Bin, Item, Warehouse · confidence high

The report lists Bins of enabled items (`disabled` 0) whose `projected_qty` is below 0, lowest first, with the warehouse's company and item details. It can be limited to a company and to selected warehouses.

**Edge cases**

- The Item Shortage Summary dashboard chart uses this report.

**Evidence** [item_shortage_report.py L22–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_shortage_report/item_shortage_report.py#L22-L62) `get_data`

**Tests cited** `TestItemShortageReport.test_item_shortage_report`

---

<a id="e-stk-rpt-1-145"></a>

### E-STK-RPT-1-145 · Selected warehouses include their descendants

`report` · trigger `called-by:get_data` · applies to Item Shortage Report, Warehouse · confidence high

Each selected warehouse is expanded to itself plus all warehouses below it, without duplicates.

**Evidence** [item_shortage_report.py L65–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_shortage_report/item_shortage_report.py#L65-L70) `get_warehouses_with_descendants`; [item_shortage_report.py L56–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_shortage_report/item_shortage_report.py#L56-L57) `get_data`

**Tests cited** `TestItemShortageReport.test_group_warehouse_includes_its_warehouses`

---

<a id="e-stk-rpt-1-146"></a>

### E-STK-RPT-1-146 · Item Shortage Report output and columns

`report` · trigger `report:Item Shortage Report` · applies to Item Shortage Report · confidence high

When there is no shortage, the report returns no columns, no rows and an empty chart. Otherwise it shows warehouse, item, actual, ordered, requested (`indented_qty`), planned, reserved, reserved for production, subcontracting and production plan, and projected quantities, company, item name and description.

**Evidence** [item_shortage_report.py L10–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_shortage_report/item_shortage_report.py#L10-L19) `execute`; [item_shortage_report.py L90–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_shortage_report/item_shortage_report.py#L90-L180) `get_columns`

**Tests cited** `TestItemShortageReport.test_quantity_columns_add_up_to_the_projected_qty`

---

<a id="e-stk-rpt-1-147"></a>

### E-STK-RPT-1-147 · Item shortage chart

`report` · trigger `called-by:execute` · applies to Item Shortage Report · confidence high

The bar chart plots the projected quantity against item code for the first 10 rows, the deepest shortages. Rows of the same item in different warehouses appear as separate bars.

**Evidence** [item_shortage_report.py L73–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_shortage_report/item_shortage_report.py#L73-L87) `get_chart_data`

---

<a id="e-stk-rpt-1-148"></a>

### E-STK-RPT-1-148 · Item Variant Details template selection

`validation` · trigger `report:Item Variant Details` · applies to Item Variant Details, Item · confidence high

Templates are chosen by items or by item groups, never both; with neither there are no templates. Both lists accept a single name or a list. Templates are Items with `has_variants` 1 read with the user's permissions and ordered by name. Explicitly chosen items are included even if disabled; an item group choice includes enabled templates of those groups and their descendants.

**Refused when**

- Both the Items and the Item Groups filters are filled.

**Edge cases**

- The Item form opens this report with that item preselected.

**Evidence** [item_variant_details.py L24–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L24-L43) `get_templates`; [item_variant_details.py L46–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L46-L55) `get_item_groups_with_descendants`; [item.js L243–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L243-L243) `<module>`

**Tests cited** `TestItemVariantDetails.test_items_and_item_groups_filters_are_exclusive`, `TestItemVariantDetails.test_item_group_filter_includes_templates_of_descendant_groups`

---

<a id="e-stk-rpt-1-149"></a>

### E-STK-RPT-1-149 · Item Variant Details variant grouping

`report` · trigger `report:Item Variant Details` · applies to Item Variant Details, Item · confidence high

Variants are the enabled Items (`disabled` 0) whose `variant_of` is a chosen template, read with the user's permissions. With no templates the report is empty; with templates but no variants it shows a message and is empty. For each template that has variants, in template order, a subtotal row is followed by its variant rows; templates without variants are omitted.

**Refused when**

- A message reports that there are no variants for the selected filters.

**Evidence** [item_variant_details.py L17–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L17-L21) `execute`; [item_variant_details.py L58–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L58-L87) `get_data`

**Tests cited** `TestItemVariantDetails.test_variants_grouped_under_their_templates`

---

<a id="e-stk-rpt-1-150"></a>

### E-STK-RPT-1-150 · Item Variant Details variant row figures

`calculation` · trigger `called-by:get_data` · applies to Item Variant Details · confidence high

Each variant row, indented one level, shows its attribute values, stock UOM, current stock (actual quantity) and in-production quantity (planned quantity), the number of distinct open sales orders, average buying and selling price list rates, and the report currency. Missing figures are 0.

**Evidence** [item_variant_details.py L90–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L90-L122) `get_variant_rows`; [item_variant_details.py L283–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L283-L287) `get_stock_details_map`

---

<a id="e-stk-rpt-1-151"></a>

### E-STK-RPT-1-151 · Item Variant Details template subtotal

`calculation` · trigger `called-by:get_data` · applies to Item Variant Details · confidence high

The template row counts each open sales order once even if it contains several variants. Current stock and in-production quantity are summed only when all shown variants have the same stock UOM, which is then shown; otherwise those three cells are blank. No price averages are shown on the template row.

**Evidence** [item_variant_details.py L125–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L125-L147) `get_template_row`

**Tests cited** `TestItemVariantDetails.test_template_stock_left_blank_when_variant_uoms_differ`, `TestItemVariantDetails.test_template_totals_leave_out_variants_hidden_by_user_permissions`

---

<a id="e-stk-rpt-1-152"></a>

### E-STK-RPT-1-152 · Item Variant Details columns

`report` · trigger `report:Item Variant Details` · applies to Item Variant Details, Item Variant Attribute · confidence high

After item and item group, one column is added for each distinct attribute of the chosen templates, in attribute row order, followed by average buying and selling rate, stock UOM, current stock, in production and open sales orders.

**Evidence** [item_variant_details.py L150–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L150-L218) `get_columns`

---

<a id="e-stk-rpt-1-153"></a>

### E-STK-RPT-1-153 · Item Variant Details warehouse filter expansion

`report` · trigger `called-by:get_data` · applies to Item Variant Details, Warehouse · confidence high

Each selected warehouse is expanded to itself and all its descendants, without duplicates; the same set restricts both stock quantities and open sales order lines.

**Evidence** [item_variant_details.py L221–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L221-L229) `get_selected_warehouses`; [item_variant_details.py L73–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L73-L75) `get_data`

**Tests cited** `TestItemVariantDetails.test_warehouse_filter_includes_descendants_of_group_warehouses`, `TestItemVariantDetails.test_warehouse_filter_accepts_a_single_warehouse_string`

---

<a id="e-stk-rpt-1-154"></a>

### E-STK-RPT-1-154 · Open sales orders counted per variant

`calculation` · trigger `called-by:get_data` · applies to Item Variant Details, Sales Order · confidence high

A sales order is open for a variant when it is submitted (`docstatus` 1), its status is neither Closed nor Completed, and one of its lines for that variant has `delivered_qty` below `qty`. When warehouses are selected, only lines in those warehouses count. Orders are read with the user's permissions and each order counts once per variant.

**Evidence** [item_variant_details.py L232–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L232-L257) `get_open_sales_orders`

**Tests cited** `TestItemVariantDetails.test_open_orders_leave_out_delivered_and_closed_orders`

---

<a id="e-stk-rpt-1-155"></a>

### E-STK-RPT-1-155 · Variant current stock and planned quantity

`calculation` · trigger `called-by:get_variant_rows` · applies to Item Variant Details, Bin · confidence high

Stock figures sum Bin `actual_qty` (current stock) and `planned_qty` (in production) per variant. The Bins are restricted to the selected warehouses, if any, and additionally to the warehouses the user's Warehouse permissions applicable to Item allow, if any; both restrictions apply together.

**Evidence** [item_variant_details.py L260–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L260-L289) `get_stock_details_map`

**Tests cited** `TestItemVariantDetails.test_current_stock_counts_only_permitted_warehouses`, `TestItemVariantDetails.test_permission_for_another_doctype_does_not_limit_current_stock`

---

<a id="e-stk-rpt-1-156"></a>

### E-STK-RPT-1-156 · Average variant list prices

`calculation` · trigger `called-by:get_variant_rows` · applies to Item Variant Details, Item Price · confidence high

The average buying rate and average selling rate of a variant are the plain average of `price_list_rate` over Item Prices flagged for that side which are in the report currency, have no customer and no supplier, have a blank UOM or the item's stock UOM, and are valid today. A missing `valid_from` or `valid_upto` leaves that end open. The price list's enabled state is not checked.

**Formula**

average rate = mean of qualifying price_list_rate values

**Evidence** [item_variant_details.py L300–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L300-L321) `get_price_map`

**Tests cited** `TestItemVariantDetails.test_average_prices_use_current_list_prices_in_the_company_currency`

---

<a id="e-stk-rpt-1-157"></a>

### E-STK-RPT-1-157 · Item Variant Details report currency

`defaulting` · trigger `called-by:get_price_map` · applies to Item Variant Details, Company · confidence high

The report currency is the default currency of the user's default company; when there is no default company or it has no currency, the system default `currency` is used.

**Evidence** [item_variant_details.py L324–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L324-L326) `get_report_currency`

**Tests cited** `TestItemVariantDetails.test_average_prices_carry_their_currency`

---

<a id="e-stk-rpt-1-158"></a>

### E-STK-RPT-1-158 · Variant attribute values

`report` · trigger `called-by:get_variant_rows` · applies to Item Variant Details, Item Variant Attribute · confidence high

For each variant, the report reads its Item Variant Attribute rows and places every `attribute_value` in the column of its attribute.

**Evidence** [item_variant_details.py L329–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L329-L344) `get_attribute_values_map`; [item_variant_details.py L97–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L97-L107) `<module>`

---

<a id="e-stk-rpt-1-159"></a>

### E-STK-RPT-1-159 · Item Where Used entry conditions

`permission` · trigger `report:Item Where Used` · applies to Item Where Used, Item · confidence high

Data is produced only when an item is given, and then only after the user passes a read permission check on that specific Item. Without an item the report has columns and no rows.

**Refused when**

- The user may not read the selected item.

**Evidence** [item_where_used.py L11–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L11-L19) `execute`

**Tests cited** `TestItemWhereUsed.test_restricted_item_is_refused`

---

<a id="e-stk-rpt-1-160"></a>

### E-STK-RPT-1-160 · Where Used and References sections and related item permission

`report` · trigger `called-by:execute` · applies to Item Where Used · confidence high

Unless the Section filter names one section, both are collected. Where Used gathers BOM component, Product Bundle component, BOM secondary item and Subcontracting BOM rows, in that order. References gathers BOM output, Product Bundle parent, variant and item alternative rows. Finally every row whose related item the user is not permitted to read is removed.

**Evidence** [item_where_used.py L125–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L125-L141) `get_data`; [item_where_used.py L144–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L144-L165) `get_where_used_data`; [item_where_used.py L156–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L156-L165) `get_reference_data`

---

<a id="e-stk-rpt-1-161"></a>

### E-STK-RPT-1-161 · Where used as a BOM component

`report` · trigger `called-by:get_where_used_data` · applies to Item Where Used, BOM · confidence high

BOM Item lines of submitted BOMs (`docstatus` 1) with this item are listed, ordered by BOM and line number, when the parent BOM is one the user may see. The related item is the BOM's produced item, with line quantity, UOM, stock quantity and stock UOM, the BOM's company, default and active flags, and the sub-BOM number as detail.

**Evidence** [item_where_used.py L168–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L168-L200) `get_bom_component_rows`

**Tests cited** `TestItemWhereUsed.test_item_used_in_bom_listed`, `TestItemWhereUsed.test_bom_rows_need_bom_read_permission`, `TestItemWhereUsed.test_bom_rows_respect_user_permissions`

---

<a id="e-stk-rpt-1-162"></a>

### E-STK-RPT-1-162 · Where used as a BOM secondary item

`report` · trigger `called-by:get_where_used_data` · applies to Item Where Used, BOM · confidence high

BOM Secondary Item lines of submitted BOMs with this item are listed, ordered by BOM and line number, for BOMs the user may see. The related item is the BOM's produced item; the detail is the line's `secondary_item_type`, alongside quantities, company and the BOM's default and active flags.

**Evidence** [item_where_used.py L203–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L203-L235) `get_bom_secondary_item_rows`

---

<a id="e-stk-rpt-1-163"></a>

### E-STK-RPT-1-163 · Parent BOM lookup for component rows

`permission` · trigger `called-by:get_bom_component_rows` · applies to BOM · confidence high

Parent BOMs are read once per distinct name, with the user's permissions, restricted to submitted BOMs and to the Company filter when given. A user without BOM read permission gets none, so no component rows are shown.

**Evidence** [item_where_used.py L445–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L445-L461) `get_bom_map`; [item_where_used.py L525–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L525-L529) `get_permitted_list`

---

<a id="e-stk-rpt-1-164"></a>

### E-STK-RPT-1-164 · BOMs that produce the item

`report` · trigger `called-by:get_reference_data` · applies to Item Where Used, BOM · confidence high

Submitted BOMs whose produced item is this item, filtered by company when given and read with the user's permissions, are listed as BOM Output with quantity, UOM, company and flags. Default BOMs come first, then by name.

**Evidence** [item_where_used.py L238–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L238-L265) `get_bom_output_rows`

---

<a id="e-stk-rpt-1-165"></a>

### E-STK-RPT-1-165 · Where used as a Product Bundle component

`report` · trigger `called-by:get_where_used_data` · applies to Item Where Used, Product Bundle · confidence high

Product Bundle Item lines with `docstatus` 0 for this item are listed by bundle and line, when the bundle is visible to the user. The related item is the bundle's `new_item_code`; stock quantity and stock UOM simply repeat the line quantity and UOM. Active is the inverse of the bundle's disabled flag.

**Edge cases**

- The company filter does not affect bundle rows.

**Porting notes**

- Only bundle records with document status 0 are considered.

**Evidence** [item_where_used.py L268–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L268-L298) `get_product_bundle_component_rows`

---

<a id="e-stk-rpt-1-166"></a>

### E-STK-RPT-1-166 · Visible Product Bundles for component rows

`permission` · trigger `called-by:get_product_bundle_component_rows` · applies to Product Bundle · confidence high

The parent bundles are read once per distinct name with the user's permissions, only those with `docstatus` 0.

**Evidence** [item_where_used.py L464–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L464-L476) `get_product_bundle_map`

---

<a id="e-stk-rpt-1-167"></a>

### E-STK-RPT-1-167 · Product Bundles defined for the item

`report` · trigger `called-by:get_reference_data` · applies to Item Where Used, Product Bundle · confidence high

Product Bundles with `docstatus` 0 whose `new_item_code` is this item are listed by name, read with the user's permissions, showing active and disabled state.

**Evidence** [item_where_used.py L301–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L301-L321) `get_product_bundle_parent_rows`

---

<a id="e-stk-rpt-1-168"></a>

### E-STK-RPT-1-168 · Use in Subcontracting BOMs

`report` · trigger `called-by:get_where_used_data` · applies to Item Where Used, Subcontracting BOM · confidence high

Subcontracting BOMs naming the item as `service_item` are listed first (ordered by finished good, then name) with the service quantity and UOM. Those naming it as `finished_good` follow (ordered by name) with the finished quantity and UOM. In both the related item is the finished good and the active flag is shown. Both are read with the user's permissions, with no company or status filter.

**Evidence** [item_where_used.py L324–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L324-L380) `get_subcontracting_bom_rows`

---

<a id="e-stk-rpt-1-169"></a>

### E-STK-RPT-1-169 · Variants of the item

`report` · trigger `called-by:get_reference_data` · applies to Item Where Used, Item · confidence high

Items whose `variant_of` is this item, read with the user's permissions and ordered by name, are listed as references with their disabled flag.

**Evidence** [item_where_used.py L383–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L383-L402) `get_variant_rows`

---

<a id="e-stk-rpt-1-170"></a>

### E-STK-RPT-1-170 · Item alternatives in both directions

`report` · trigger `called-by:get_reference_data` · applies to Item Where Used, Item Alternative · confidence high

Item Alternative records are listed twice over: those where this item is `item_code` show the `alternative_item_code` as an alternative (ordered by it), and those where this item is the alternative show the original item as Alternative For Item (ordered by item code).

**Evidence** [item_where_used.py L405–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L405-L442) `get_item_alternative_rows`

---

<a id="e-stk-rpt-1-171"></a>

### E-STK-RPT-1-171 · Permission-aware reads used by Item Where Used

`permission` · trigger `called-by:get_data` · applies to Item Where Used · confidence high

Permission-aware reads return nothing when the user lacks read permission on the document type, and otherwise return all records the user may see, without a page limit. Name lists passed to them have blanks and repeats removed while keeping first-seen order.

**Evidence** [item_where_used.py L525–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L525-L529) `get_permitted_list`; [item_where_used.py L511–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L511-L522) `get_unique_names`

---

<a id="e-stk-rpt-1-172"></a>

### E-STK-RPT-1-172 · Item Where Used columns and hiding of empty optional ones

`report` · trigger `called-by:get_columns` · applies to Item Where Used · confidence high

Columns cover section, reference type, document type and name, related item, row, quantities and units, company, default, active, disabled and details. The stock quantity, stock UOM, company, default and details columns are dropped when rows exist but none has a value for them; with no rows all columns stay.

**Evidence** [item_where_used.py L483–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L483-L496) `hide_empty_optional_columns`; [item_where_used.py L22–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L22-L122) `get_columns`

---

<a id="e-stk-rpt-1-173"></a>

### E-STK-RPT-1-173 · What counts as a value in an optional column

`report` · trigger `called-by:hide_empty_optional_columns` · applies to Item Where Used · confidence high

A check box column has a value only when some row's flag is true; other columns have a value when a row holds something other than missing or empty text, so a zero quantity counts.

**Evidence** [item_where_used.py L499–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L499-L508) `field_has_value`

---

<a id="e-stk-rpt-1-174"></a>

### E-STK-RPT-1-174 · Item Wise Consumption date check and row selection

`report` · trigger `report:Item Wise Consumption` · applies to Item Wise Consumption, Stock Ledger Entry · confidence high

The report refuses a From Date after the To Date. It produces one row per item that has qualifying ledger movements; when a supplier filter is set, items not associated with that supplier are skipped.

**Refused when**

- From Date after To Date: the user is told From Date must be before To Date.

**Evidence** [item_wise_consumption.py L16–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.py#L16-L30) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-stk-rpt-1-175"></a>

### E-STK-RPT-1-175 · Consumption ledger selection

`calculation` · trigger `called-by:execute` · applies to Item Wise Consumption, Stock Ledger Entry, Stock Entry · confidence high

Candidate movements are non-cancelled ledger entries that either reduce stock (`actual_qty` below 0) or come from a Delivery Note or Sales Invoice (so returns net off), excluding Stock Reconciliation. Posting date limits apply only when both From Date and To Date are given. Entries of Stock Entry lines that move stock between two warehouses are then removed. No company filter is applied.

**Evidence** [item_wise_consumption.py L82–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.py#L82-L122) `get_consumed_details`

**Tests cited** `TestItemWiseConsumption.test_stock_reconciliation_is_not_consumption`, `TestItemWiseConsumption.test_returns_are_netted`

---

<a id="e-stk-rpt-1-176"></a>

### E-STK-RPT-1-176 · Stock Entry transfer lines excluded from consumption

`calculation` · trigger `called-by:get_consumed_details` · applies to Item Wise Consumption, Stock Entry · confidence high

A Stock Entry line is a transfer, not consumption, when it has both a source warehouse (`s_warehouse`) and a target warehouse (`t_warehouse`).

**Evidence** [item_wise_consumption.py L125–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.py#L125-L140) `get_stock_entry_transfer_rows`

**Tests cited** `TestItemWiseConsumption.test_transfer_for_manufacture_is_not_consumption`

---

<a id="e-stk-rpt-1-177"></a>

### E-STK-RPT-1-177 · Consumed, delivered and total figures per item

`calculation` · trigger `called-by:execute` · applies to Item Wise Consumption · confidence high

Delivery Note and Sales Invoice entries add the negated quantity and value difference to delivered quantity and amount. Entries from Purchase Receipt and Purchase Invoice are ignored. All other entries add their negated figures to consumed quantity and amount. Totals are delivered plus consumed. An item with all four base figures zero is omitted. The supplier column lists the distinct supplier names joined with commas, in no fixed order.

**Evidence** [item_wise_consumption.py L33–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.py#L33-L59) `get_item_row`; [item_wise_consumption.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.py#L12-L13) `<module>`; [item_wise_consumption.py L62–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.py#L62-L79) `get_columns`

---

<a id="e-stk-rpt-1-178"></a>

### E-STK-RPT-1-178 · Suppliers associated with an item

`report` · trigger `called-by:execute` · applies to Item Wise Consumption, Purchase Receipt, Purchase Invoice · confidence high

For stock items, all suppliers of submitted Purchase Receipt lines are collected. Then, for an item that has none yet, the supplier of the first matching submitted Purchase Invoice line with `update_stock` is added, and no further invoice suppliers. No date limit applies and returns are not excluded. With a supplier filter, only items whose list contains that supplier are kept.

**Edge cases**

- An item bought only on invoices lists a single supplier, so the supplier filter can miss it for other suppliers.

**Evidence** [item_wise_consumption.py L143–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.py#L143-L207) `get_suppliers_details`

**Tests cited** `TestItemWiseConsumption.test_items_never_purchased_are_listed`

---

<a id="e-stk-rpt-1-179"></a>

### E-STK-RPT-1-179 · Items To Be Requested selection

`report` · trigger `report:Items To Be Requested` · applies to Items To Be Requested, Bin, Item · confidence high

The report lists Bins of enabled items (`disabled` 0) with `projected_qty` below 0, lowest first, showing item, warehouse, actual, requested (`indented_qty`), reserved, ordered and projected quantities. Company restrictions on the Item master apply when relevant to the user. It takes no filters.

**Evidence** [items_to_be_requested.py L32–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/items_to_be_requested/items_to_be_requested.py#L32-L55) `get_data`; [items_to_be_requested.py L10–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/items_to_be_requested/items_to_be_requested.py#L10-L29) `execute`

**Tests cited** `TestItemsToBeRequested.test_disabled_items_are_not_listed`

---

<a id="e-stk-rpt-1-180"></a>

### E-STK-RPT-1-180 · Recommended reorder level computation

`calculation` · trigger `report:Itemwise Recommended Reorder Level` · applies to Itemwise Recommended Reorder Level, Item · confidence high

The period length is the number of days from From Date to To Date, both inclusive. For each item, total outgoing is consumed plus delivered quantity. Average daily outgoing is total outgoing divided by the period length, rounded to the default `float_precision`. The recommended reorder level is the rounded average times `lead_time_days` plus `safety_stock`, not rounded again. From Date may not be after To Date.

**Settings**

- Default `float_precision` rounds the daily average.

**Refused when**

- From Date after To Date: the user is told From Date must be before To Date.

**Open questions**

- The dates are optional in the form; what happens to the day count when one is missing depends on the framework's date parsing.

**Formula**

reorder level = round(total outgoing / days) * lead time days + safety stock

**Evidence** [itemwise_recommended_reorder_level.py L13–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.py#L13-L51) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestItemwiseRecommendedReorderLevel.test_from_date_after_to_date_is_refused_with_the_right_message`

---

<a id="e-stk-rpt-1-181"></a>

### E-STK-RPT-1-181 · Items covered by the reorder level report

`report` · trigger `called-by:execute` · applies to Itemwise Recommended Reorder Level, Item · confidence high

Only enabled stock items are reported, optionally of one brand and of the chosen item group including its descendants, and limited by Item company restrictions. Columns show item details, safety stock, lead time, consumed, delivered, total, daily average and reorder level.

**Edge cases**

- An item group that cannot be found adds no restriction.

**Evidence** [itemwise_recommended_reorder_level.py L71–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.py#L71-L98) `get_item_info`; [stock_ledger.py L899–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L899-L912) `get_item_group_condition`; [itemwise_recommended_reorder_level.py L54–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.py#L54-L68) `get_columns`

---

<a id="e-stk-rpt-1-182"></a>

### E-STK-RPT-1-182 · Consumed quantity for reorder level

`calculation` · trigger `called-by:execute` · applies to Itemwise Recommended Reorder Level, Stock Ledger Entry, Stock Entry, Subcontracting Receipt · confidence high

Consumed quantity is the absolute sum of negative `actual_qty` of non-cancelled entries in the period, excluding Delivery Note, Sales Invoice, Purchase Receipt, Purchase Invoice and Stock Reconciliation vouchers. Stock Entries with purpose Material Transfer, Material Transfer for Manufacture or Send to Subcontractor are excluded, as are Subcontracting Receipt returns.

**Evidence** [itemwise_recommended_reorder_level.py L101–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.py#L101-L143) `get_consumed_items`

**Tests cited** `TestItemwiseRecommendedReorderLevel.test_purchase_returns_are_not_consumption`, `TestItemwiseRecommendedReorderLevel.test_stock_reconciliation_is_not_consumption`, `TestItemwiseRecommendedReorderLevel.test_subcontracting_receipt_consumption_counts_but_its_return_does_not`

---

<a id="e-stk-rpt-1-183"></a>

### E-STK-RPT-1-183 · Delivered quantity for reorder level

`calculation` · trigger `called-by:execute` · applies to Itemwise Recommended Reorder Level, Stock Ledger Entry · confidence high

Delivered quantity is the negated sum of `actual_qty` of all non-cancelled Delivery Note and Sales Invoice entries in the period, so returns reduce it.

**Formula**

delivered = -sum(actual_qty)

**Evidence** [itemwise_recommended_reorder_level.py L146–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.py#L146-L156) `get_delivered_items`

**Tests cited** `TestItemwiseRecommendedReorderLevel.test_bundle_deliveries_count_for_their_components`

---

<a id="e-stk-rpt-1-184"></a>

### E-STK-RPT-1-184 · Reorder level ledger queries require both dates

`validation` · trigger `called-by:get_consumed_items` · applies to Itemwise Recommended Reorder Level · confidence high

Both ledger queries of the report restrict `posting_date` to between From Date and To Date inclusive, and refuse to run when either date is missing.

**Refused when**

- A date is missing: the user is told both From and To dates are required.

**Evidence** [itemwise_recommended_reorder_level.py L159–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.py#L159-L165) `get_filtered_query`

---

<a id="e-stk-rpt-1-185"></a>

### E-STK-RPT-1-185 · Landed Cost Report vouchers and filters

`report` · trigger `report:Landed Cost Report` · applies to Landed Cost Report, Landed Cost Voucher · confidence high

The report refuses a From Date after the To Date and lists submitted Landed Cost Vouchers of the company with their receipt rows, ordered by voucher and row number. The posting date range applies only when both dates are given; receipt type and receipt number filters apply when given.

**Refused when**

- From Date after To Date: the user is told From Date must be before To Date.

**Evidence** [landed_cost_report.py L13–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.py#L13-L19) `execute`; [landed_cost_report.py L103–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.py#L103-L128) `get_landed_cost_vouchers`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-stk-rpt-1-186"></a>

### E-STK-RPT-1-186 · Landed cost allocated to each receipt

`calculation` · trigger `called-by:get_landed_cost_vouchers` · applies to Landed Cost Report, Landed Cost Item · confidence high

The landed cost shown for a receipt on a voucher is the sum of `applicable_charges` of that voucher's Landed Cost Item rows for the same receipt type and number, or 0 when there are none.

**Edge cases**

- A receipt listed twice on one voucher would show the whole sum on each row.

**Formula**

landed cost = sum(applicable_charges) per voucher and receipt

**Evidence** [landed_cost_report.py L130–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.py#L130-L152) `get_landed_cost_vouchers`; [landed_cost_report.py L140–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.py#L140-L152) `get_receipt_allocations`

**Tests cited** `TestLandedCostReport.test_receipt_rows_show_their_share_of_the_landed_cost`

---

<a id="e-stk-rpt-1-187"></a>

### E-STK-RPT-1-187 · Vendor invoices of a landed cost voucher

`report` · trigger `called-by:get_data` · applies to Landed Cost Report, Landed Cost Vendor Invoice · confidence high

Vendor invoices are read from the submitted vendor invoice rows of the listed vouchers, in row order, and grouped per voucher. They are not narrowed by the receipt filters.

**Evidence** [landed_cost_report.py L155–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.py#L155-L176) `get_vendor_invoices`

**Tests cited** `TestLandedCostReport.test_vendor_invoices_are_listed_on_their_own_rows`

---

<a id="e-stk-rpt-1-188"></a>

### E-STK-RPT-1-188 · Landed Cost Report row layout

`report` · trigger `called-by:execute` · applies to Landed Cost Report · confidence high

Each voucher's first receipt row carries the voucher name; its further rows leave the name blank. Each row shows the landed cost in company currency, receipt type and number. The voucher's vendor invoices follow on separate rows holding only the invoice.

**Evidence** [landed_cost_report.py L67–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.py#L67-L100) `get_data`; [landed_cost_report.py L22–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.py#L22-L64) `get_columns`

---

<a id="e-stk-rpt-1-189"></a>

### E-STK-RPT-1-189 · Negative batch detection across warehouses

`calculation` · trigger `report:Negative Batch Report` · applies to Negative Batch Report, Batch, Stock Ledger Entry · confidence high

For every combination of warehouse and batch in scope, the report runs the Stock Ledger report for that batch from 12 years before today to today, in the warehouse and its company, with serial and batch bundles segregated. Walking its rows, the first one whose balance, rounded to the default `float_precision` (2 if unset), is below 0 is reported once per warehouse and batch.

**Settings**

- Default `float_precision` sets the rounding before the negative test.

**Edge cases**

- History older than 12 years is not examined as individual rows.
- The opening row of the ledger report is examined like any other row.

**Porting notes**

- One full ledger report runs per warehouse and batch pair, which is very slow for large data.

**Evidence** [negative_batch_report.py L88–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L88-L137) `get_data`; [negative_batch_report.py L11–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L11-L21) `execute`

---

<a id="e-stk-rpt-1-190"></a>

### E-STK-RPT-1-190 · Running batch balance inside the ledger report

`calculation` · trigger `called-by:get_data` · applies to Negative Batch Report, Stock Ledger Entry · confidence high

In the ledger run used here, bundle entries are shown one per row and, since a batch filter is set, each row's balance quantity and value are the running totals for its batch, started from the opening balance of the batch.

**Evidence** [stock_ledger.py L73–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L73-L80) `<module>`; [stock_ledger.py L248–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L248-L260) `get_segregated_bundle_entries`; [negative_batch_report.py L111–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L111-L117) `get_data`

---

<a id="e-stk-rpt-1-191"></a>

### E-STK-RPT-1-191 · Negative batch row content

`report` · trigger `called-by:get_data` · applies to Negative Batch Report · confidence high

A reported row shows the posting date and time, batch, item, warehouse, the previous balance (the prior ledger row's balance, or 0 for the first), the transaction quantity, the resulting balance and the voucher.

**Evidence** [negative_batch_report.py L111–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L111-L135) `get_data`; [negative_batch_report.py L24–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L24-L85) `get_columns`

---

<a id="e-stk-rpt-1-192"></a>

### E-STK-RPT-1-192 · Warehouses scanned for negative batches

`report` · trigger `called-by:get_data` · applies to Negative Batch Report, Warehouse · confidence high

Only enabled, non-group warehouses are scanned, narrowed by the company and warehouse filters.

**Evidence** [negative_batch_report.py L140–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L140-L148) `get_warehouses`

---

<a id="e-stk-rpt-1-193"></a>

### E-STK-RPT-1-193 · Batches scanned for negative stock

`report` · trigger `called-by:get_data` · applies to Negative Batch Report, Batch · confidence high

All Batch records are scanned, including disabled or expired ones, or only those of the selected item.

**Evidence** [negative_batch_report.py L151–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L151-L156) `get_batches`

---

<a id="e-stk-rpt-1-194"></a>

### E-STK-RPT-1-194 · Product Bundle Balance assembly

`report` · trigger `report:Product Bundle Balance` · applies to Product Bundle Balance, Product Bundle · confidence high

For each selected bundle, the report determines its components, their latest balances, and the warehouses where at least one component has a positive balance. For each such warehouse it emits a bundle row followed by one indented row per component. The warehouse's company is taken from the ledger.

**Evidence** [product_bundle_balance.py L18–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L18-L55) `execute`; [product_bundle_balance.py L83–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L83-L89) `execute`; [product_bundle_balance.py L92–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L92-L135) `get_columns`

---

<a id="e-stk-rpt-1-195"></a>

### E-STK-RPT-1-195 · Buildable bundle quantity from component stock

`calculation` · trigger `called-by:execute` · applies to Product Bundle Balance, Product Bundle Item · confidence high

Each component's required quantity is converted to its stock unit and rounded to 9 decimals. For a warehouse, the bundles a component allows are its balance divided by the required quantity using decimal arithmetic, rounded down and never below 0. The bundle quantity is the smallest of these; a component with no balance there counts as 0.

**Edge cases**

- A component with a required quantity of zero would cause a division error.

**Formula**

bundle qty = min over components of max(0, floor(actual qty / required stock qty))

**Evidence** [product_bundle_balance.py L32–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L32-L40) `execute`; [product_bundle_balance.py L56–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L56-L87) `execute`

**Tests cited** `TestProductBundleBalanceQuantity.test_bundle_qty_from_component_stock`, `TestProductBundleBalance.test_bundle_qty_is_limited_by_scarcest_child`

---

<a id="e-stk-rpt-1-196"></a>

### E-STK-RPT-1-196 · Component unit conversion factor

`calculation` · trigger `called-by:execute` · applies to Product Bundle Item, Item · confidence high

The factor is 1 when the component line has no UOM or uses the stock UOM. Otherwise it is the item's conversion factor for the line UOM, or 1 when that is missing or zero.

**Evidence** [packed_item.py L429–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L429-L433) `get_component_conversion_factor`; [product_bundle_balance.py L34–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L34-L36) `execute`

**Tests cited** `TestProductBundleBalance.test_component_qty_is_converted_to_stock_uom`

---

<a id="e-stk-rpt-1-197"></a>

### E-STK-RPT-1-197 · Bundles and components selected for balance

`report` · trigger `called-by:execute` · applies to Product Bundle Balance, Product Bundle, Item · confidence high

Bundles are those whose bundle item and bundle record are both enabled. An item filter overrides the brand and item group filters. Components are the lines of the Product Bundles for those bundle items, excluding a component equal to its own parent item; the component query does not repeat the disabled check.

**Edge cases**

- Component details are stored in the same lookup as bundle details, so a bundle item that is also a component elsewhere shows the component line's details.
- A bundle left with no components has no entry in the component map, and processing it would fail.

**Evidence** [product_bundle_balance.py L138–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L138-L175) `get_items`; [product_bundle_balance.py L176–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L176-L210) `get_items`

---

<a id="e-stk-rpt-1-198"></a>

### E-STK-RPT-1-198 · Latest component balance per warehouse

`calculation` · trigger `called-by:execute` · applies to Product Bundle Balance, Stock Ledger Entry · confidence high

For each component and warehouse the balance is `qty_after_transaction` of the non-cancelled entry at the latest posting date-time on or before the report date, within the company and warehouse tree filters. When several entries share that date-time, the one created last wins.

**Evidence** [product_bundle_balance.py L221–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L221-L239) `get_stock_ledger_entries`; [product_bundle_balance.py L241–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L241-L262) `get_stock_ledger_entries`; [product_bundle_balance.py L213–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L213-L218) `get_stock_balance`

**Tests cited** `TestProductBundleBalance.test_balance_is_taken_on_the_report_date`, `TestProductBundleBalance.test_last_of_entries_at_the_same_time_gives_the_balance`

---

<a id="e-stk-rpt-1-199"></a>

### E-STK-RPT-1-199 · Latest posting time per item and warehouse

`calculation` · trigger `called-by:get_stock_ledger_entries` · applies to Product Bundle Balance, Stock Ledger Entry · confidence high

The latest posting date-time is found per item and warehouse over non-cancelled entries of the components, with the same warehouse tree, company and report date (inclusive) restrictions as the balance query.

**Evidence** [product_bundle_balance.py L265–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L265-L296) `get_item_wise_max_posting_datetime`

---

<a id="e-stk-rpt-1-200"></a>

### E-STK-RPT-1-200 · Purchase Receipt Trends filter validation

`validation` · trigger `report:Purchase Receipt Trends` · applies to Purchase Receipt Trends · confidence high

A missing fiscal year defaults to the one containing today and a missing company to the user's default. Fiscal Year, Based On, Period and Company are then required, the fiscal year must exist, Group By may not equal Based On, and `period_based_on` must be posting date or billing date if given.

**Refused when**

- A mandatory filter is missing.
- The fiscal year does not exist.
- Based On equals Group By.
- The period basis is invalid.

**Evidence** [purchase_receipt_trends.py L10–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/purchase_receipt_trends/purchase_receipt_trends.py#L10-L19) `execute`; [trends.py L62–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L62-L83) `validate_filters`

---

<a id="e-stk-rpt-1-201"></a>

### E-STK-RPT-1-201 · Purchase Receipt Trends record selection

`report` · trigger `report:Purchase Receipt Trends` · applies to Purchase Receipt Trends, Purchase Receipt · confidence high

Totals use submitted Purchase Receipts of the company with `posting_date` within the fiscal year, restricted by the user's record permissions and chosen items. Returns are not excluded. For Based On Project, the line's project is used and lines without one are excluded.

**Evidence** [trends.py L105–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L105-L126) `get_conditions`; [trends.py L129–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L129-L141) `get_base_query`; [trends.py L94–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L94-L102) `get_trans_date`; [trends.py L622–623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L622-L623) `based_wise_columns_query`; [purchase_receipt_trends.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/purchase_receipt_trends/purchase_receipt_trends.py#L14-L15) `execute`

**Tests cited** `TestPurchaseReceiptTrends.test_receipt_qty_in_trend`, `TestPurchaseReceiptTrends.test_item_filter_restricts_rows`

---

<a id="e-stk-rpt-1-202"></a>

### E-STK-RPT-1-202 · Purchase Receipt Trends measures, grouping and totals

`calculation` · trigger `report:Purchase Receipt Trends` · applies to Purchase Receipt Trends · confidence high

The fiscal year is cut into periods of 1, 3, 6 or 12 months. Each period and the overall total sum `stock_qty` and `base_net_amount`. Based On Supplier joins the Supplier master for name and group, and Supplier Group groups by the master's group. A Group By of Item or Supplier adds one detail row per distinct value under each Based On row. A total row sums the Based On rows.

**Evidence** [trends.py L348–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L348-L351) `get_period_date_ranges`; [trends.py L303–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L303-L306) `period_wise_columns_query`; [trends.py L579–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L579-L604) `based_wise_columns_query`; [trends.py L188–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L188-L229) `get_data`; [purchase_receipt_trends.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/purchase_receipt_trends/purchase_receipt_trends.py#L14-L15) `execute`

**Tests cited** `TestPurchaseReceiptTrends.test_monthly_period_buckets`, `TestPurchaseReceiptTrends.test_quarterly_period_buckets`, `TestPurchaseReceiptTrends.test_based_on_supplier`, `TestPurchaseReceiptTrends.test_group_by_item_under_supplier`

---

<a id="e-stk-rpt-1-203"></a>

### E-STK-RPT-1-203 · Purchase Receipt Trends chart

`report` · trigger `called-by:execute` · applies to Purchase Receipt Trends · confidence high

With no rows there is no chart. With Group By only rows with a first column value are used. Rows are sorted by total amount, highest first, cut to the first 10, and only then is the total row skipped. The bar chart shows total received amount in company currency.

**Edge cases**

- The total row usually occupies one of the 10 places, leaving at most nine bars.

**Evidence** [purchase_receipt_trends.py L22–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/purchase_receipt_trends/purchase_receipt_trends.py#L22-L58) `get_chart_data`

---

<a id="e-stk-rpt-1-204"></a>

### E-STK-RPT-1-204 · Reserved Stock report required filters

`validation` · trigger `report:Reserved Stock` · applies to Reserved Stock · confidence high

The report requires a filter set with company, `from_date` and `to_date`, and refuses a From Date after the To Date.

**Refused when**

- No filters at all.
- Company, From Date or To Date missing; the message names the missing field.
- From Date after To Date: the user is told From Date must be before To Date.

**Evidence** [reserved_stock.py L26–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.py#L26-L34) `validate_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-stk-rpt-1-205"></a>

### E-STK-RPT-1-205 · Reservation entries listed

`report` · trigger `called-by:execute` · applies to Reserved Stock, Stock Reservation Entry · confidence high

The report lists submitted Stock Reservation Entries of the company created between From Date and To Date inclusive (by creation date), with the user's permissions enforced. Item, warehouse, voucher type and number, source voucher type and number, reservation basis, status, project and entry name filters match exactly.

**Edge cases**

- A warehouse filter does not include child warehouses.

**Evidence** [reserved_stock.py L37–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.py#L37-L88) `get_data`; [reserved_stock.py L15–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.py#L15-L23) `execute`

**Tests cited** `TestReservedStock.test_report_applies_user_permissions`, `TestReservedStock.test_reserved_stock_report`, `TestReservedStock.test_transferred_and_consumed_qty_are_shown`

---

<a id="e-stk-rpt-1-206"></a>

### E-STK-RPT-1-206 · Available quantity to reserve

`calculation` · trigger `called-by:get_data` · applies to Reserved Stock, Bin · confidence high

Each row's available quantity is the Bin's `actual_qty` minus `reserved_stock` for the row's item and warehouse, both missing values as 0, and 0 when there is no Bin. It reflects current stock, not stock at the entry date.

**Formula**

available qty = actual qty - reserved stock

**Evidence** [reserved_stock.py L91–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.py#L91-L110) `set_available_qty`

**Tests cited** `TestReservedStock.test_available_qty_is_the_current_free_stock`

---

<a id="e-stk-rpt-1-207"></a>

### E-STK-RPT-1-207 · Documents that open the Reserved Stock report

`integration` · trigger `client` · applies to Reserved Stock, Sales Order, Pick List · confidence high

A Sales Order opens the report filtered to its company, itself as voucher, and a from date equal to its transaction date. A Pick List opens it with voucher type Sales Order and itself as source voucher, from its creation date.

**Evidence** [sales_order.js L609–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L609-L616) `<module>`; [pick_list.js L339–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L339-L347) `<module>`; [reserved_stock.py L37–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.py#L37-L52) `get_data`

---

<a id="e-stk-rpt-1-208"></a>

### E-STK-RPT-1-208 · Serial and Batch Summary entries shown

`report` · trigger `report:Serial and Batch Summary` · applies to Serial and Batch Summary, Serial and Batch Bundle · confidence high

The report refuses a From Date after the To Date. It lists one row per submitted, uncancelled Serial and Batch Entry with its bundle's voucher, company and item, ordered by posting date-time. Without a voucher type filter, bundles of Pick List and POS Invoice are hidden because they only reserve stock.

**Refused when**

- From Date after To Date: the user is told From Date must be before To Date.

**Evidence** [serial_and_batch_summary.py L11–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L11-L54) `execute`; [serial_batch_bundle.py L40–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L40-L40) `<module>`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestSerialAndBatchSummary.test_pick_list_bundle_moves_no_stock`, `TestSerialAndBatchSummary.test_unconsolidated_pos_invoice_bundle_moves_no_stock`

---

<a id="e-stk-rpt-1-209"></a>

### E-STK-RPT-1-209 · Serial and Batch Summary filter matching

`report` · trigger `called-by:get_data` · applies to Serial and Batch Summary · confidence high

Voucher type and company match the bundle, voucher numbers are matched as a list on the bundle, item code, serial number and batch match the entry, and a warehouse includes its descendants. The date range on the entry's `posting_datetime` applies only when both dates are given. The query adds no record permission filtering.

**Porting notes**

- The unpermissioned read should be reviewed when porting.

**Evidence** [serial_and_batch_summary.py L56–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L56-L82) `get_filter_conditions`; [serial_and_batch_summary.py L22–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L22-L23) `get_data`

**Tests cited** `TestSerialAndBatchSummary.test_group_warehouse_includes_its_warehouses`

---

<a id="e-stk-rpt-1-210"></a>

### E-STK-RPT-1-210 · Serial and Batch Summary column selection

`report` · trigger `called-by:execute` · applies to Serial and Batch Summary, Item · confidence high

Voucher columns are omitted when a voucher number filter is set, item columns when an item filter is set, and the warehouse column when the filtered warehouse is not a group. Item traits are known when an item filter is set, or a voucher type is filtered and all rows share one item; then the serial and batch columns appear only if the item uses them, otherwise both appear.

**Evidence** [serial_and_batch_summary.py L85–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L85-L190) `get_columns`

**Tests cited** `TestSerialAndBatchSummary.test_qty_column_is_shown_for_serial_items`

---

<a id="e-stk-rpt-1-211"></a>

### E-STK-RPT-1-211 · Voucher type choices for the summary

`report` · trigger `api:erpnext.stock.report.serial_and_batch_summary.serial_and_batch_summary.get_voucher_type` · applies to Serial and Batch Summary · confidence high

The voucher type picker offers the document types that contain a table of a child type which has a `serial_and_batch_bundle` field, filtered by the typed text.

**Edge cases**

- The cited method performs no permission check of its own.

**Evidence** [serial_and_batch_summary.py L193–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L193-L207) `get_voucher_type`

---

<a id="e-stk-rpt-1-212"></a>

### E-STK-RPT-1-212 · Scope and permission check for serial and batch pickers

`permission` · trigger `called-by:get_serial_nos` · applies to Serial and Batch Summary, Item · confidence high

The serial and batch pickers return nothing unless an item or voucher numbers are given, and voucher numbers require a voucher type. Read permission is required on each named voucher and on the named item.

**Refused when**

- The user may not read one of the named vouchers.
- The user may not read the named item.

**Evidence** [serial_and_batch_summary.py L291–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L291-L308) `has_filter_scope`

**Tests cited** `TestSerialAndBatchSummary.test_serial_filter_needs_voucher_and_item_read`

---

<a id="e-stk-rpt-1-213"></a>

### E-STK-RPT-1-213 · Serial number picker results

`report` · trigger `api:erpnext.stock.report.serial_and_batch_summary.serial_and_batch_summary.get_serial_nos` · applies to Serial and Batch Summary, Serial No · confidence high

Given scope and select permission on Serial No, with voucher numbers the picker finds one submitted, uncancelled bundle matching the voucher type and numbers and returns that bundle's entry serial numbers, filtered by the typed text. Without vouchers it returns the item's Serial No records permitted to the user.

**Edge cases**

- Only one bundle is used even when the vouchers have several, so serial numbers of the others are not offered.

**Evidence** [serial_and_batch_summary.py L212–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L212-L246) `get_serial_nos`

**Tests cited** `TestSerialAndBatchSummary.test_serial_filter_lists_serial_nos_of_permitted_company`

---

<a id="e-stk-rpt-1-214"></a>

### E-STK-RPT-1-214 · Batch picker results

`report` · trigger `api:erpnext.stock.report.serial_and_batch_summary.serial_and_batch_summary.get_batch_nos` · applies to Serial and Batch Summary, Batch · confidence high

Given scope and select permission on Batch, with voucher numbers the picker returns the batch numbers of one matching submitted, uncancelled bundle, filtered by the typed text. Without vouchers it lists the permitted Batch records of the item whose name matches the text.

**Edge cases**

- Only one bundle of the named vouchers is searched.

**Evidence** [serial_and_batch_summary.py L251–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L251-L288) `get_batch_nos`

**Tests cited** `TestSerialAndBatchSummary.test_batch_filter_lists_nothing_without_access_to_batches`

---

<a id="e-stk-rpt-1-215"></a>

### E-STK-RPT-1-215 · Traceability run and required filter

`validation` · trigger `report:Serial No and Batch Traceability` · applies to Serial No and Batch Traceability · confidence high

At least one of item code, batches or serial numbers must be given. The report then traces, determines whether any result row has a serial or batch number, and builds columns accordingly.

**Refused when**

- None of the three filters is filled: the user is asked to choose one.

**Evidence** [serial_no_and_batch_traceability.py L13–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L13-L36) `execute`; [serial_no_and_batch_traceability.py L47–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L47-L52) `ReportData.validate_filters`

---

<a id="e-stk-rpt-1-216"></a>

### E-STK-RPT-1-216 · Traceability working state

`data-model` · trigger `called-by:execute` · applies to Serial No and Batch Traceability · confidence high

A trace keeps the document type being traced, a cache of mapped finished good entries, and separate sets of nodes on the current forward and backward paths to stop cycles.

**Evidence** [serial_no_and_batch_traceability.py L40–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L40-L45) `ReportData.__init__`

---

<a id="e-stk-rpt-1-217"></a>

### E-STK-RPT-1-217 · Whether serial numbers or batches are traced

`defaulting` · trigger `called-by:ReportData.__init__` · applies to Serial No and Batch Traceability, Serial No, Batch · confidence high

With an item filter, a serial-tracked item is traced by Serial No, otherwise a batch-tracked item by Batch, and an item with neither by Batch. Without an item, a serial number filter selects Serial No and anything else Batch.

**Evidence** [serial_no_and_batch_traceability.py L356–373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L356-L373) `ReportData.get_doctype`

---

<a id="e-stk-rpt-1-218"></a>

### E-STK-RPT-1-218 · Trace direction orchestration

`report` · trigger `called-by:execute` · applies to Serial No and Batch Traceability · confidence high

Backward (also part of Both) takes the starting records, splits them by producing Stock Entry, and expands raw materials for those sourced from a Stock Entry. Forward (also part of Both) follows each starting serial or batch number onward. Backward rows are listed before forward rows.

**Evidence** [serial_no_and_batch_traceability.py L54–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L54-L81) `ReportData.get_data`

**Tests cited** `TestSerialNoAndBatchTraceability.test_forward_and_backward_directions`

---

<a id="e-stk-rpt-1-219"></a>

### E-STK-RPT-1-219 · Starting records of a trace

`report` · trigger `called-by:ReportData.get_data` · applies to Serial No and Batch Traceability, Serial No, Batch · confidence high

Starting records come from the Serial No or Batch master with their source document, item and expiry data (batch expiry, or warranty and maintenance expiry). Selected batches filter Batch names, or the serial numbers' `batch_no`; a serial number filter is used only when no batches are selected. The item filter and Item company restrictions also apply.

**Edge cases**

- When one named record is looked up during recursion, only the name is filtered; company restrictions are not applied.

**Evidence** [serial_no_and_batch_traceability.py L307–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L307-L331) `ReportData.get_serial_no_batches`; [serial_no_and_batch_traceability.py L337–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L337-L354) `ReportData.get_serial_no_batches`

---

<a id="e-stk-rpt-1-220"></a>

### E-STK-RPT-1-220 · Single record lookup during recursion

`report` · trigger `called-by:ReportData.get_component_sources` · applies to Serial No and Batch Traceability · confidence high

A lookup by name returns that master record of the traced document type, or nothing if it does not exist there.

**Evidence** [serial_no_and_batch_traceability.py L332–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L332-L335) `ReportData.get_serial_no_batches`

---

<a id="e-stk-rpt-1-221"></a>

### E-STK-RPT-1-221 · Every production entry of a traced value is a separate source

`calculation` · trigger `called-by:ReportData.get_data` · applies to Serial No and Batch Traceability, Stock Entry · confidence high

For each starting value, one copy is made per Stock Entry that produced it, with that entry as its source document. A value with no production entry keeps its master's source document.

**Evidence** [serial_no_and_batch_traceability.py L133–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L133-L146) `ReportData.split_by_production_entries`

**Tests cited** `TestSerialNoAndBatchTraceability.test_backward_trace_uses_the_entry_that_produced_the_batch`

---

<a id="e-stk-rpt-1-222"></a>

### E-STK-RPT-1-222 · Which Stock Entries count as production

`calculation` · trigger `called-by:split_by_production_entries` · applies to Serial No and Batch Traceability, Serial and Batch Bundle, Stock Entry · confidence high

Production entries are Stock Entries of purpose Manufacture or Repack that have an uncancelled Inward bundle with a submitted entry for the value, ordered by the bundle's posting date-time and listed once each.

**Evidence** [serial_no_and_batch_traceability.py L148–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L148-L180) `ReportData.get_production_entries`

---

<a id="e-stk-rpt-1-223"></a>

### E-STK-RPT-1-223 · One node per item, source document and value

`calculation` · trigger `called-by:ReportData.get_data` · applies to Serial No and Batch Traceability · confidence high

Each source is enriched with quantity, warehouse and posting time from its bundle. Sources are keyed by item, source document and serial or batch number; the first one per key is kept and given an empty raw material list.

**Evidence** [serial_no_and_batch_traceability.py L182–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L182-L198) `ReportData.prepare_source_data`

**Tests cited** `TestSerialNoAndBatchTraceability.test_backward_trace_sums_every_output_row_of_the_batch`

---

<a id="e-stk-rpt-1-224"></a>

### E-STK-RPT-1-224 · Quantity of a value on its source document

`calculation` · trigger `called-by:prepare_source_data` · applies to Serial No and Batch Traceability, Serial and Batch Bundle · confidence high

The quantity is the signed sum of all submitted entries of the value in uncancelled bundles of that document; warehouse and posting time come from the first entry. With no entry, nothing is added.

**Evidence** [serial_no_and_batch_traceability.py L200–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L200-L230) `ReportData.get_data_from_sabb`

---

<a id="e-stk-rpt-1-225"></a>

### E-STK-RPT-1-225 · Backward expansion of a production node

`calculation` · trigger `called-by:ReportData.get_data` · applies to Serial No and Batch Traceability, Stock Entry · confidence high

A node may be given the quantity attributed to it (a zero value leaves its own). Its Stock Entry is marked as on the current path, every consumed material of that entry is attached, and the mark is removed afterwards.

**Evidence** [serial_no_and_batch_traceability.py L232–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L232-L246) `ReportData.set_backward_data`

**Tests cited** `TestSerialNoAndBatchTraceability.test_backward_trace_reaches_materials_of_an_intermediate_batch`, `TestSerialNoAndBatchTraceability.test_backward_trace_of_a_batch_repacked_into_itself`

---

<a id="e-stk-rpt-1-226"></a>

### E-STK-RPT-1-226 · Raw material attachment and finished good mapping

`calculation` · trigger `called-by:set_backward_data` · applies to Serial No and Batch Traceability, Serial and Batch Entry · confidence high

A material mapped to a finished serial number (`fg_serial_no`) or batch (`fg_batch_no`) different from the node's is skipped. A material with its own serial or batch number is traced further. A plain material becomes a leaf, keyed by item and Stock Entry line, showing item, quantity and source warehouse.

**Evidence** [serial_no_and_batch_traceability.py L248–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L248-L270) `ReportData.add_backward_material`

**Tests cited** `TestSerialNoAndBatchTraceability.test_batch_raw_material_stays_with_every_finished_good`

---

<a id="e-stk-rpt-1-227"></a>

### E-STK-RPT-1-227 · Component quantity split across its sources

`calculation` · trigger `called-by:add_backward_material` · applies to Serial No and Batch Traceability · confidence high

A traced component's sources are built once per item, Stock Entry line and value. The consumed quantity is split among them in proportion to the absolute quantity each produced, or equally when the total is zero, and each source is expanded with its share.

**Formula**

source quantity = consumed quantity * |produced by source| / total produced

**Evidence** [serial_no_and_batch_traceability.py L272–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L272-L283) `ReportData.set_backward_data_for_component`

**Tests cited** `TestSerialNoAndBatchTraceability.test_backward_trace_splits_qty_across_entries_that_made_a_batch`, `TestSerialNoAndBatchTraceability.test_backward_trace_scales_raw_qty_of_a_partly_used_batch`

---

<a id="e-stk-rpt-1-228"></a>

### E-STK-RPT-1-228 · Finding the sources of a component

`calculation` · trigger `called-by:set_backward_data_for_component` · applies to Serial No and Batch Traceability, Serial and Batch Bundle · confidence high

The component's master record of the traced type is used, or failing that its latest inward bundle entry; if neither exists there are no sources. Production entries already on the current path are excluded; if that leaves none and the record's own document is not on the path, the record itself is used. Each source is then given its bundle quantity.

**Open questions**

- When tracing serial numbers, a batch component is looked up in the Serial No master and therefore falls back to its bundle history.

**Evidence** [serial_no_and_batch_traceability.py L285–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L285-L305) `ReportData.get_component_sources`

---

<a id="e-stk-rpt-1-229"></a>

### E-STK-RPT-1-229 · Materials consumed by a production entry

`report` · trigger `called-by:set_backward_data` · applies to Serial No and Batch Traceability, Stock Entry · confidence high

Materials are the lines with a source warehouse of the submitted Manufacture or Repack entry, expanded by their submitted bundle entries (lines without a bundle appear once).

**Evidence** [serial_no_and_batch_traceability.py L375–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L375-L416) `ReportData.get_materials`

---

<a id="e-stk-rpt-1-230"></a>

### E-STK-RPT-1-230 · Quantity of material attributed to the traced output

`calculation` · trigger `called-by:get_materials` · applies to Serial No and Batch Traceability, Stock Entry · confidence high

A material with a serial number or mapped to a serial number counts its full absolute bundle quantity. A batch-mapped material is scaled by traced quantity over the mapped finished batch quantity when both are non-zero. Otherwise the ratio is traced quantity over `fg_completed_qty` (1 when either is missing), applied to the bundle quantity for batched materials and to the line quantity for others.

**Formula**

qty = consumed qty * traced qty / completed finished qty

**Evidence** [serial_no_and_batch_traceability.py L757–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L757-L771) `get_material_qty`

---

<a id="e-stk-rpt-1-231"></a>

### E-STK-RPT-1-231 · Mapped finished batch quantity for a material

`calculation` · trigger `called-by:get_materials` · applies to Serial No and Batch Traceability · confidence high

For a material mapped to a finished batch but not a serial number, the denominator is the absolute quantity of that batch's mapped finished entries without serial numbers; otherwise 0.

**Evidence** [serial_no_and_batch_traceability.py L418–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L418-L426) `ReportData.get_mapped_fg_batch_qty`

---

<a id="e-stk-rpt-1-232"></a>

### E-STK-RPT-1-232 · Forward walk with cycle guard

`calculation` · trigger `called-by:ReportData.get_data` · applies to Serial No and Batch Traceability · confidence high

A value already on the current forward path is not walked again. Each of its outward movements is handled as a production use when it is on a Stock Entry, and as a direct use otherwise.

**Evidence** [serial_no_and_batch_traceability.py L428–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L428-L440) `ReportData.set_forward_data`

**Tests cited** `TestSerialNoAndBatchTraceability.test_forward_trace_follows_the_finished_good_to_the_customer`

---

<a id="e-stk-rpt-1-233"></a>

### E-STK-RPT-1-233 · Direct outward use node

`report` · trigger `called-by:set_forward_data` · applies to Serial No and Batch Traceability · confidence high

A non-Stock Entry movement becomes one node per item, document, serial and batch number; later duplicates are ignored.

**Evidence** [serial_no_and_batch_traceability.py L442–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L442-L446) `ReportData.add_direct_outward_entry`

---

<a id="e-stk-rpt-1-234"></a>

### E-STK-RPT-1-234 · Movements of a serial or batch number

`report` · trigger `called-by:set_forward_data` · applies to Serial No and Batch Traceability, Serial and Batch Bundle · confidence high

Movements are submitted entries of uncancelled bundles whose serial number or batch equals the value, of one transaction type (Outward unless Inward is asked), ordered by posting date-time.

**Evidence** [serial_no_and_batch_traceability.py L448–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L448-L482) `ReportData.get_sabb_entries`

**Tests cited** `TestSerialNoAndBatchTraceability.test_serial_movements_traced`

---

<a id="e-stk-rpt-1-235"></a>

### E-STK-RPT-1-235 · Forward step through manufacture or repack

`calculation` · trigger `called-by:set_forward_data` · applies to Serial No and Batch Traceability, Stock Entry · confidence high

Only Manufacture and Repack entries lead onward; other Stock Entries add nothing. The entry's finished item is taken, or the finished line that produced the serial or batch the material was mapped to. One node per finished item, entry and mapped value is created, with the consuming movement as its raw material; later consumptions are added to that node.

**Edge cases**

- An entry without a finished item line is ignored.

**Evidence** [serial_no_and_batch_traceability.py L484–509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L484-L509) `ReportData.process_manufacture_or_repack_entry`; [serial_no_and_batch_traceability.py L529–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L529-L540) `ReportData.process_manufacture_or_repack_entry`

**Tests cited** `TestSerialNoAndBatchTraceability.test_forward_trace_gives_customers_to_every_entry_making_the_batch`

---

<a id="e-stk-rpt-1-236"></a>

### E-STK-RPT-1-236 · Identity and quantity of the finished output node

`calculation` · trigger `called-by:process_manufacture_or_repack_entry` · applies to Serial No and Batch Traceability · confidence high

The node takes the finished bundle's serial and batch number only when each is unique. A mapped material uses the mapped serial and batch and the summed mapped finished quantity (line quantity if zero). An unmapped material of a partly mapped entry gets no number and the line quantity minus the mapped quantity. A node with a number is traced further forward.

**Evidence** [serial_no_and_batch_traceability.py L509–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L509-L536) `ReportData.process_manufacture_or_repack_entry`

---

<a id="e-stk-rpt-1-237"></a>

### E-STK-RPT-1-237 · Finished item line lookup

`report` · trigger `called-by:process_manufacture_or_repack_entry` · applies to Stock Entry · confidence high

The finished item is a Stock Entry line flagged `is_finished_item` (a specific line if named), with its item, bundle, quantity and target warehouse.

**Evidence** [serial_no_and_batch_traceability.py L542–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L542-L561) `ReportData.get_finished_item_from_stock_entry`

---

<a id="e-stk-rpt-1-238"></a>

### E-STK-RPT-1-238 · Finished entries a material is mapped to

`report` · trigger `called-by:ReportData.process_manufacture_or_repack_entry` · applies to Serial No and Batch Traceability, Serial and Batch Entry · confidence high

For a Stock Entry and material item, the mapped serial and batch numbers on its non-finished bundle entries select the finished entries with a matching serial number, or a matching batch for entries without serial numbers. The result is cached for the run.

**Evidence** [serial_no_and_batch_traceability.py L563–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L563-L606) `ReportData.get_mapped_fg_entries`

---

<a id="e-stk-rpt-1-239"></a>

### E-STK-RPT-1-239 · Single serial or batch of a finished bundle

`report` · trigger `called-by:process_manufacture_or_repack_entry` · applies to Serial and Batch Bundle · confidence high

A bundle's serial number is returned only if all its entries share one, and likewise its batch; otherwise it is left empty.

**Evidence** [serial_no_and_batch_traceability.py L608–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L608-L621) `ReportData.get_serial_batch_no`

---

<a id="e-stk-rpt-1-240"></a>

### E-STK-RPT-1-240 · Traceability result rows and columns

`report` · trigger `called-by:ReportData.get_data` · applies to Serial No and Batch Traceability, Purchase Receipt, Delivery Note · confidence high

Nodes are flattened depth first with an indent per level and a blank row between top-level trees. Each row shows item, numbers, warehouse, quantity, document, posting time and expiry dates, plus the supplier for a Purchase Receipt, the work order for a Stock Entry or the customer for a Delivery Note.

**Evidence** [serial_no_and_batch_traceability.py L83–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L83-L131) `ReportData.parse_batch_details`

---
