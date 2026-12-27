---
title: "E-STK-RPT-1: rules 122 to 249"
description: "Rule catalogue for Stock reports (part 1), part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Stock reports (part 1)](/kb/inventory/e-stk-rpt-1/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rpt-1-122"></a>

### E-STK-RPT-1-122 · Incorrect Stock Value Report preconditions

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

<a id="e-stk-rpt-1-123"></a>

### E-STK-RPT-1-123 · Starting date found from the first account and stock mismatch

`calculation` · trigger `called-by:get_data` · applies to Incorrect Stock Value Report, GL Entry, Stock Ledger Entry · confidence high

A given From Date is used as is. Without one, the search starts at the earliest posting date of any Stock Ledger Entry, of any company and whether cancelled or not, and steps one day at a time up to today, returning the first date on which the account balance and stock value differ by more than 0.1. If none is found, or the ledger is empty, the report is empty.

**Edge cases**

- The mismatch search is run only when no From Date is supplied.
- Dates later than today are not searched.

**Porting notes**

- The search runs balance queries for each day and can be slow on long histories.

**Evidence** [incorrect_stock_value_report.py L31–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L31-L48) `get_unsync_date`; [incorrect_stock_value_report.py L51–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L51-L54) `get_data`

**Tests cited** `TestIncorrectStockValueReport.test_differences_dated_today_are_checked`

---

<a id="e-stk-rpt-1-124"></a>

### E-STK-RPT-1-124 · Account balance and stock value compared on a date

`calculation` · trigger `called-by:get_unsync_date` · applies to Account, Warehouse, Stock Ledger Entry · confidence high

The account side is the account balance on the date in company currency. The stock side is the sum of `stock_value_difference` of non-cancelled ledger rows of the company up to that date. When the company has more than one non-group Stock account, only non-group warehouses mapped to this account are summed. Both sides are rounded to the precision of the Journal Entry Account debit in account currency.

**Edge cases**

- With several stock accounts but no warehouse mapped to this one, the warehouse restriction is empty and the whole company's stock value is summed.

**Evidence** [utils.py L2045–2079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2045-L2079) `get_stock_and_account_balance`; [utils.py L72–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L72-L96) `get_stock_value_on`; [incorrect_stock_value_report.py L41–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L41-L43) `get_unsync_date`

---

<a id="e-stk-rpt-1-125"></a>

### E-STK-RPT-1-125 · Warehouses belonging to the selected stock account

`report` · trigger `called-by:get_data` · applies to Incorrect Stock Value Report, Warehouse, Account · confidence high

If the company has at most one non-group account of type Stock, no warehouse restriction is used. Otherwise only non-group warehouses whose resolved inventory account is the selected account are used, and if there are none the report is empty.

**Evidence** [incorrect_stock_value_report.py L77–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L77-L95) `get_account_warehouses`; [incorrect_stock_value_report.py L56–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L56-L58) `get_data`

**Tests cited** `TestIncorrectStockValueReport.test_rows_of_warehouses_under_another_account_are_left_out`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-126"></a>

### E-STK-RPT-1-126 · Inventory account resolved per warehouse

`defaulting` · trigger `called-by:get_account_warehouses` · applies to Warehouse, Account, Company · confidence high

Warehouses are processed in tree order. A warehouse's inventory account is its own `account`. When that is empty, the account of its `parent_warehouse` is taken: once at least one warehouse has been resolved, only the direct parent's resolved account is looked at, and before that the nearest ancestor in the same company with an account is searched. Next comes the company's `default_inventory_account`, and after that the company's non-group Stock account when it has exactly one. No error is raised, and warehouses that still have no account are left out.

**Steps**

1. Use the warehouse's own `account`.
2. Otherwise use the parent warehouse account.
3. Otherwise use `default_inventory_account` of the company.
4. Otherwise use the only non-group Stock account of the company, if there is exactly one.

**Evidence** [__init__.py L19–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L19-L69) `get_warehouse_account_map`; [__init__.py L67–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L110) `get_warehouse_account`; [__init__.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L107-L108) `get_company_default_inventory_account`; [__init__.py L111–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L111-L114) `get_company_stock_accounts`; [incorrect_stock_value_report.py L91–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L91-L95) `get_account_warehouses`

---

<a id="e-stk-rpt-1-127"></a>

### E-STK-RPT-1-127 · Stock value breaks against the running ledger value

`calculation` · trigger `called-by:execute` · applies to Incorrect Stock Value Report, Stock Ledger Entry · confidence high

Entries of the company from the starting date onward, with no upper date limit, non-cancelled, in the relevant warehouses and ordered by posting date-time and creation, are checked per item and warehouse. The expected stock value is the running value plus the entry's `stock_value_difference`. An entry is listed when its stored `stock_value` differs from it by more than 0.1, showing the expected value and absolute difference. The running value then continues from the expected value, not the stored one.

**Formula**

expected value = previous expected value + stock value difference

**Evidence** [incorrect_stock_value_report.py L60–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L60-L74) `get_data`; [incorrect_stock_value_report.py L98–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L98-L119) `get_entries_from`

**Tests cited** `TestIncorrectStockValueReport.test_later_entries_of_the_same_day_follow_the_running_value`, `TestIncorrectStockValueReport.test_wrong_stock_value_is_found_when_the_ledger_matches_the_accounts`

---

<a id="e-stk-rpt-1-128"></a>

### E-STK-RPT-1-128 · Running stock value before the starting date

`calculation` · trigger `called-by:get_data` · applies to Incorrect Stock Value Report, Stock Ledger Entry · confidence high

The starting running value per item and warehouse is the sum of `stock_value_difference` of the company's non-cancelled entries dated before the starting date, for the items and warehouses that occur in the checked entries; a pair with none starts at 0. Columns show the entry, posting date and time, voucher, item, warehouse, expected value, stored value and difference.

**Evidence** [incorrect_stock_value_report.py L122–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L122-L140) `get_stock_values_before`; [incorrect_stock_value_report.py L143–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L143-L195) `get_columns`

---

<a id="e-stk-rpt-1-129"></a>

### E-STK-RPT-1-129 · Item Balance (Simple) lists every item with its bin quantities

`report` · trigger `report:Item Balance (Simple)` · applies to Item Balance (Simple), Item, Bin · confidence high

The report left-joins every Item to its Bin records and shows item code, name, group, brand, description, warehouse and balance quantity (`actual_qty`). Items without a Bin appear once with blank warehouse and quantity. It reads no filters, so disabled items and zero quantities are included. Company restrictions on the Item master limit the items when they apply to the user.

**Evidence** [item_balance_(simple).py L10–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_balance_(simple)/item_balance_(simple).py#L10-L11) `execute`; [item_balance_(simple).py L14–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_balance_(simple)/item_balance_(simple).py#L14-L35) `get_columns`; [item_balance_(simple).py L38–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_balance_(simple)/item_balance_(simple).py#L38-L59) `get_data`

---

<a id="e-stk-rpt-1-130"></a>

### E-STK-RPT-1-130 · Item Price Stock requires price read permission

`permission` · trigger `report:Item Price Stock` · applies to Item Price Stock, Item Price · confidence high

The report refuses to run unless the user has read permission on Item Price.

**Refused when**

- The user lacks read permission on Item Price.

**Evidence** [item_price_stock.py L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_price_stock/item_price_stock.py#L11-L17) `execute`

**Tests cited** `TestItemPriceStock.test_users_who_cannot_read_item_prices_cannot_run_it`

---

<a id="e-stk-rpt-1-131"></a>

### E-STK-RPT-1-131 · Current item prices combined with bin stock

`report` · trigger `called-by:execute` · applies to Item Price Stock, Item Price, Bin · confidence high

Each Item Price valid today (no `valid_from` or one not after today, and no `valid_upto` or one not before today) is joined to its item and left-joined to the item's Bins, giving one row per price and warehouse. An item filter and Item company restrictions narrow the rows. Price list status and whether the item is disabled are not checked.

**Evidence** [item_price_stock.py L104–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_price_stock/item_price_stock.py#L104-L146) `get_data`

**Tests cited** `TestItemPriceStock.test_only_current_prices_are_listed_with_their_uom_and_party`

---

<a id="e-stk-rpt-1-132"></a>

### E-STK-RPT-1-132 · Item Price Stock row values

`report` · trigger `called-by:get_data` · applies to Item Price Stock · confidence high

A row shows item code and name, the price's brand, warehouse, available stock (`actual_qty`, 0 when missing), stock UOM, price UOM, currency, customer and supplier. A price flagged for buying fills the buying price list and rate, one flagged for selling fills the selling pair, and a price flagged both fills both. Unfilled price lists are blank and rates 0.

**Evidence** [item_price_stock.py L148–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_price_stock/item_price_stock.py#L148-L183) `get_item_price_qty_data`; [item_price_stock.py L20–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_price_stock/item_price_stock.py#L20-L101) `get_columns`

**Tests cited** `TestItemPriceStock.test_price_uom_and_stock_uom_are_shown_apart`

---

<a id="e-stk-rpt-1-133"></a>

### E-STK-RPT-1-133 · Buying and selling rate lookup per price record

`report` · trigger `called-by:get_item_price_qty_data` · applies to Item Price · confidence high

Given the Item Price records found, the buying lookup returns price list and `price_list_rate` for those with `buying` set, and the selling lookup for those with `selling` set. With no records it returns an empty map.

**Evidence** [item_price_stock.py L186–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_price_stock/item_price_stock.py#L186-L209) `get_price_map`

---

<a id="e-stk-rpt-1-134"></a>

### E-STK-RPT-1-134 · Item Prices report row assembly

`calculation` · trigger `report:Item Prices` · applies to Item Prices · confidence high

The report has one row per selected item in item code order with name, group, brand, description, stock UOM, last purchase rate, valuation rate, selling prices, buying prices and BOM rate. The three rates default to 0 and are rounded to the currency precision, or 2 when that precision is zero or unset.

**Evidence** [item_prices.py L13–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L13-L45) `execute`; [item_prices.py L48–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L48-L65) `get_columns`

---

<a id="e-stk-rpt-1-135"></a>

### E-STK-RPT-1-135 · Currency precision source

`calculation` · trigger `called-by:execute` · applies to Item Prices · confidence high

Currency precision is the default `currency_precision`, converted to an integer, when it is not empty, and otherwise the number of decimals implied by the default `number_format` (falling back to the pattern #,###.##). The Item Prices report then uses 2 whenever this result is 0.

**Edge cases**

- A configured precision of 0, or a number format without decimals, is replaced by 2 in Item Prices.

**Evidence** [utils.py L1328–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1328-L1334) `get_currency_precision`; [item_prices.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L26-L26) `execute`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-stk-rpt-1-136"></a>

### E-STK-RPT-1-136 · Items included in the Item Prices report

`report` · trigger `called-by:execute` · applies to Item Prices, Item · confidence high

The `items` filter keeps only enabled items for Enabled Items only and only disabled items for Disabled Items only; any other value includes all. Company restrictions on the Item master apply.

**Evidence** [item_prices.py L68–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L68-L91) `get_item_details`

---

<a id="e-stk-rpt-1-137"></a>

### E-STK-RPT-1-137 · Current price list text per item

`report` · trigger `called-by:execute` · applies to Item Prices, Item Price, Price List · confidence high

Prices from enabled price lists that are valid today are grouped per item into buying (when `buying` is set) and otherwise selling. Several prices of one group are joined with a comma. A price flagged both buying and selling appears only under buying. The currency symbol of the price list currency is used, or the price's currency code when there is no symbol.

**Evidence** [item_prices.py L97–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L97-L144) `get_price_list`

**Tests cited** `TestItemPrices.test_price_list_shows_current_prices_with_uom_and_party`

---

<a id="e-stk-rpt-1-138"></a>

### E-STK-RPT-1-138 · Price label format

`report` · trigger `called-by:get_price_list` · applies to Item Prices · confidence high

A price is written as currency, rate rounded to 2 decimals, a dash and the price list name, then a slash and UOM when the price has one, then in parentheses the customer, supplier and batch that are set, comma separated.

**Evidence** [item_prices.py L147–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L147-L155) `get_price_label`

---

<a id="e-stk-rpt-1-141"></a>

### E-STK-RPT-1-141 · Last purchase rate per stock unit

`calculation` · trigger `called-by:execute` · applies to Item Prices, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

The last purchase rate of each item is taken from three kinds of purchase lines taken together: lines of submitted Purchase Orders (dated by `transaction_date`), of submitted Purchase Receipts that are not returns, and of submitted Purchase Invoices that are not returns and have `update_stock` set (both dated by `posting_date`). The rate of a line is `base_rate` divided by `conversion_factor`, so it is in company currency per stock unit. The lines are sorted by item code, then date, then line creation time, all ascending, and the rate of the last line for an item is the one kept.

**Conditions**

- `docstatus` is 1 on the order, receipt or invoice.
- `is_return` is 0 on receipts and invoices.
- `update_stock` is 1 on invoices.

**Steps**

1. Collect the three sets of lines and combine them into one result.
2. Sort by item code, date and line creation time.
3. For each item keep the rate of the last line in that order.

**Edge cases**

- The query has no filter on company, supplier, item, date or order status, so a later line of a closed or future-dated order still wins.
- A later return never changes the rate.
- No guard is applied against a `conversion_factor` of zero or a missing `base_rate`.

**Formula**

rate = base_rate / conversion_factor

**Evidence** [item_prices.py L158–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L158-L216) `get_last_purchase_rate`

**Tests cited** `TestItemPrices.test_last_purchase_rate_is_per_stock_uom`, `TestItemPrices.test_later_purchase_on_the_same_day_sets_the_last_purchase_rate`, `TestItemPrices.test_later_purchase_return_does_not_set_the_last_purchase_rate`

---

<a id="e-stk-rpt-1-142"></a>

### E-STK-RPT-1-142 · BOM rate per unit

`calculation` · trigger `called-by:execute` · applies to Item Prices, BOM · confidence high

For every BOM whose `is_active` and `is_default` flags are both 1, the BOM rate of the produced item is `base_total_cost` divided by the BOM `quantity`, which gives a company-currency cost per unit of the BOM quantity. A missing result is turned into 0. When the query returns several such BOMs for one item (for example one per company), only the first one returned is used; the query has no ordering and no company or document status filter.

**Conditions**

- `is_active` is 1 and `is_default` is 1.

**Edge cases**

- An item with no such BOM gets no entry in the map.
- Which BOM wins among several for the same item is not determined by the code.

**Formula**

bom_rate = base_total_cost / quantity

**Evidence** [item_prices.py L219–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L219-L234) `get_item_bom_rate`

**Tests cited** `TestItemPrices.test_bom_rate_of_a_foreign_currency_bom_is_in_company_currency`

---

<a id="e-stk-rpt-1-143"></a>

### E-STK-RPT-1-143 · Item valuation rate across warehouses

`calculation` · trigger `called-by:execute` · applies to Item Prices, Bin · confidence high

The valuation rate of an item is the quantity-weighted average of `valuation_rate` over its Bins whose `actual_qty` is above 0: the sum of `actual_qty` times `valuation_rate` divided by the sum of `actual_qty`. All warehouses of all companies are pooled, and no conversion between company currencies is made. Bins with zero or negative stock are left out, and an item with no Bin holding positive stock gets no entry.

**Conditions**

- Only Bins with `actual_qty` greater than 0 take part.

**Formula**

val_rate = sum(actual_qty * valuation_rate) / sum(actual_qty)

**Evidence** [item_prices.py L237–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_prices/item_prices.py#L237-L255) `get_valuation_rate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-144"></a>

### E-STK-RPT-1-144 · Items with negative projected quantity

`report` · trigger `report:Item Shortage Report` · applies to Item Shortage Report, Bin, Item, Warehouse · confidence high

The Item Shortage Report lists every Bin whose `projected_qty` is below 0 and whose item is not disabled (`disabled` is 0), sorted by projected quantity ascending so the deepest shortage comes first. Each row carries the Bin warehouse, item, actual, ordered, requested, planned, reserved, production-reserved, subcontracting-reserved, production-plan-reserved and projected quantities, the company of the warehouse, and the item name and description. A company filter, when given, keeps only Bins whose warehouse belongs to that company.

**Conditions**

- `projected_qty` is strictly below 0.
- `disabled` is 0 on the item.
- The company and warehouse filters apply only when filled.

**Edge cases**

- The query applies no user-permission or Company Restriction condition of its own.
- The browser requires the Company filter and prefills the default company; the server does not require it.
- The Item Shortage Summary dashboard chart runs this report with the current user default company and no warehouse.

**Evidence** [item_shortage_report.py L22–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_shortage_report/item_shortage_report.py#L22-L62) `get_data`; [item_shortage_report.js L4–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_shortage_report/item_shortage_report.js#L4-L14) `<module>`; [item_shortage_summary.json L1–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard_chart/item_shortage_summary/item_shortage_summary.json#L1-L9) `<module>`

**Tests cited** `TestItemShortageReport.test_item_shortage_report`, `TestItemShortageReport.test_quantity_columns_add_up_to_the_projected_qty`

---

<a id="e-stk-rpt-1-145"></a>

### E-STK-RPT-1-145 · Selected warehouses include their descendants

`report` · trigger `called-by:get_data` · applies to Item Shortage Report, Warehouse · confidence high

When warehouses are selected in the Item Shortage Report, each selected warehouse is replaced by itself plus every warehouse below it in the warehouse tree, without duplicates, and only Bins in that set are listed. A warehouse with no children contributes only itself. The descendants are read with the current user's permissions, so a child warehouse the user may not see is left out, while the selected warehouses themselves are always kept.

**Conditions**

- The `warehouse` filter is not empty.

**Evidence** [item_shortage_report.py L65–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_shortage_report/item_shortage_report.py#L65-L70) `get_warehouses_with_descendants`; [item_shortage_report.py L56–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_shortage_report/item_shortage_report.py#L56-L57) `get_data`; [nestedset.py L455–470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L455-L470) `get_descendants_of`

**Tests cited** `TestItemShortageReport.test_group_warehouse_includes_its_warehouses`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-146"></a>

### E-STK-RPT-1-146 · Item Shortage Report output and columns

`report` · trigger `report:Item Shortage Report` · applies to Item Shortage Report · confidence high

When the Item Shortage Report finds no rows, it returns no columns, no rows, no message and an empty list in place of the chart. Otherwise it returns the columns warehouse, item, actual, ordered, requested (`indented_qty`), planned, reserved (`reserved_qty`), reserved for production, reserved for subcontracting, reserved for production plan and projected quantity, company, item name and description, together with the rows and the chart. The quantity columns are marked as convertible quantities.

**Evidence** [item_shortage_report.py L10–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_shortage_report/item_shortage_report.py#L10-L19) `execute`; [item_shortage_report.py L90–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_shortage_report/item_shortage_report.py#L90-L180) `get_columns`

**Tests cited** `TestItemShortageReport.test_quantity_columns_add_up_to_the_projected_qty`

---

<a id="e-stk-rpt-1-147"></a>

### E-STK-RPT-1-147 · Item shortage chart

`report` · trigger `called-by:execute` · applies to Item Shortage Report · confidence high

The Item Shortage Report builds a bar chart with one bar per report row, labelled by item code, whose value is the projected quantity (series name Projected Qty in substance). Only the first 10 rows are plotted when there are more than 10; because rows are sorted ascending these are the 10 deepest shortages. Rows of the same item in different warehouses appear as separate bars and are not added together.

**Evidence** [item_shortage_report.py L73–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_shortage_report/item_shortage_report.py#L73-L87) `get_chart_data`

---

<a id="e-stk-rpt-1-148"></a>

### E-STK-RPT-1-148 · Item Variant Details template selection

`validation` · trigger `report:Item Variant Details` · applies to Item Variant Details, Item · confidence high

The Item Variant Details report chooses templates by the Items filter or by the Item Groups filter; filling both is refused, and filling neither gives no templates and therefore an empty report. Each filter accepts a single name or a list. Templates are Items with `has_variants` 1, read with the user's permissions and ordered by name, and each is kept with its item group. Items chosen explicitly are included even when disabled, whereas an item group choice takes only enabled templates (`disabled` 0) whose group is one of the chosen groups or a descendant of one.

**Refused when**

- Both the Items and the Item Groups filters are filled: the user is told to select either one, not both.

**Edge cases**

- The View button on the Item form opens this report with that item preselected.

**Evidence** [item_variant_details.py L24–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L24-L43) `get_templates`; [item_variant_details.py L46–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L46-L50) `get_item_groups_with_descendants`; [item_variant_details.py L53–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L53-L55) `get_filter_values`; [item.js L243–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L243-L243) `<module>`

**Tests cited** `TestItemVariantDetails.test_items_and_item_groups_filters_are_exclusive`, `TestItemVariantDetails.test_item_group_filter_includes_templates_of_descendant_groups`

---

<a id="e-stk-rpt-1-149"></a>

### E-STK-RPT-1-149 · Item Variant Details variant grouping

`report` · trigger `report:Item Variant Details` · applies to Item Variant Details, Item · confidence high

The variants shown are the enabled Items (`disabled` 0) whose `variant_of` is one of the chosen templates, read with the user's permissions; the item group of a variant does not have to match the Item Groups filter. With no templates the report is empty. With templates but no visible variant, a message is shown and the report is empty. Otherwise, templates are taken in template order, and each one that has variants gives one subtotal row followed by its variant rows; a template without variants is omitted.

**Refused when**

- No visible enabled variant exists for the chosen templates: a message says there are no item variants for the selected filters and no rows are returned (this is a notice, not an error).

**Evidence** [item_variant_details.py L17–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L17-L21) `execute`; [item_variant_details.py L58–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L58-L87) `get_data`

**Tests cited** `TestItemVariantDetails.test_variants_grouped_under_their_templates`

---

<a id="e-stk-rpt-1-150"></a>

### E-STK-RPT-1-150 · Item Variant Details variant row figures

`calculation` · trigger `called-by:get_data` · applies to Item Variant Details · confidence high

Each variant row is indented one level under its template and records the template it belongs to. It carries the variant name, its own item group and stock UOM, one value per attribute, current stock (summed `actual_qty`), in-production quantity (summed `planned_qty`), the number of distinct open sales orders, the average buying and average selling price list rate, and the report currency. A missing stock figure or price average is shown as 0, and a variant with no open order shows 0.

**Edge cases**

- An attribute whose column key equals one of the fixed row keys is overwritten by the fixed value, because the fixed keys are set after the attribute values.

**Evidence** [item_variant_details.py L90–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L90-L122) `get_variant_rows`; [item_variant_details.py L283–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L283-L287) `get_stock_details_map`

---

<a id="e-stk-rpt-1-151"></a>

### E-STK-RPT-1-151 · Item Variant Details template subtotal

`calculation` · trigger `called-by:get_data` · applies to Item Variant Details · confidence high

The template subtotal row is not indented. Its open sales order count is the number of distinct orders across all shown variants of the template, so an order containing several variants counts once. Stock UOM, current stock and in-production quantity are filled only when all shown variants have the same stock UOM, the last two as sums of the variant figures; otherwise the three cells are blank. The template row has no price averages, attribute values or currency.

**Conditions**

- Only variants actually shown to the user contribute to the totals.

**Evidence** [item_variant_details.py L125–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L125-L147) `get_template_row`

**Tests cited** `TestItemVariantDetails.test_template_stock_left_blank_when_variant_uoms_differ`, `TestItemVariantDetails.test_template_totals_leave_out_variants_hidden_by_user_permissions`

---

<a id="e-stk-rpt-1-152"></a>

### E-STK-RPT-1-152 · Item Variant Details columns

`report` · trigger `report:Item Variant Details` · applies to Item Variant Details, Item Variant Attribute · confidence high

The Item Variant Details columns are item and item group, then one text column for each distinct attribute found on the chosen templates, then average buying price list rate, average selling price list rate, stock UOM, current stock, in production and open sales orders. Attributes are read from the Item Variant Attribute rows of all chosen templates sorted by row number `idx`, and each attribute is added at its first appearance. The two rate columns take their currency from the `currency` value of the row. With no templates only the fixed columns remain.

**Edge cases**

- The attribute query ignores user permissions.

**Evidence** [item_variant_details.py L150–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L150-L218) `get_columns`

---

<a id="e-stk-rpt-1-153"></a>

### E-STK-RPT-1-153 · Item Variant Details warehouse filter expansion

`report` · trigger `called-by:get_data` · applies to Item Variant Details, Warehouse · confidence high

The warehouse filter of the Item Variant Details report accepts one name or a list. Each selected warehouse is expanded to itself and all its descendants, read without permission checks, and duplicates are removed. The same set restricts both the stock figures and the open sales order lines. With no warehouse selected neither is restricted by this filter.

**Evidence** [item_variant_details.py L221–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L221-L229) `get_selected_warehouses`; [item_variant_details.py L53–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L53-L55) `get_filter_values`; [item_variant_details.py L73–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L73-L75) `get_data`; [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`

**Tests cited** `TestItemVariantDetails.test_warehouse_filter_includes_descendants_of_group_warehouses`, `TestItemVariantDetails.test_warehouse_filter_accepts_a_single_warehouse_string`

---

<a id="e-stk-rpt-1-154"></a>

### E-STK-RPT-1-154 · Open sales orders counted per variant

`calculation` · trigger `called-by:get_data` · applies to Item Variant Details, Sales Order · confidence high

A sales order counts as open for a variant when it is submitted (`docstatus` 1), its status is neither Closed nor Completed, and at least one of its lines for that variant has `delivered_qty` strictly below `qty`, both read as numbers with missing values as 0. When warehouses are selected, only order lines in those warehouses are considered. Orders are read with the user's permissions, with no company or date filter, and each order counts once per variant however many lines qualify.

**Evidence** [item_variant_details.py L232–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L232-L257) `get_open_sales_orders`

**Tests cited** `TestItemVariantDetails.test_open_orders_leave_out_delivered_and_closed_orders`

---

<a id="e-stk-rpt-1-155"></a>

### E-STK-RPT-1-155 · Variant current stock and planned quantity

`calculation` · trigger `called-by:get_variant_rows` · applies to Item Variant Details, Bin · confidence high

Current stock of a variant is the sum of Bin `actual_qty` and in production is the sum of Bin `planned_qty`, grouped by item. The Bins are limited to the selected warehouses, if any. In addition, if the user has Warehouse user permissions that either name no applicable document type or are applicable to Item, the Bins are limited to those permitted warehouses; both limits apply together. A permission that applies only to another document type does not limit the figures.

**Edge cases**

- The Bin query itself performs no document permission check.
- A summed `projected_qty` is queried but not used in any row.

**Evidence** [item_variant_details.py L260–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L260-L289) `get_stock_details_map`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`

**Tests cited** `TestItemVariantDetails.test_current_stock_counts_only_permitted_warehouses`, `TestItemVariantDetails.test_permission_for_another_doctype_does_not_limit_current_stock`

---

<a id="e-stk-rpt-1-156"></a>

### E-STK-RPT-1-156 · Average variant list prices

`calculation` · trigger `called-by:get_variant_rows` · applies to Item Variant Details, Item Price · confidence high

The average buying rate and the average selling rate of a variant are each the plain arithmetic mean of `price_list_rate` over its Item Price records that are flagged for that side (`buying` or `selling`), are in the report currency, have neither `customer` nor `supplier`, have a blank UOM or the item's stock UOM, and are valid today: `valid_from` is empty or not after today, and `valid_upto` is empty or not before today. No quantity or price list weighting is used.

**Edge cases**

- The query does not check that the price list is enabled and does not filter on batch number, so prices of disabled lists and batch-specific prices enter the average.
- A variant with no qualifying price has no average and is shown as 0 by the row builder.

**Formula**

average rate = mean of qualifying price_list_rate values

**Evidence** [item_variant_details.py L300–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L300-L321) `get_price_map`; [item_variant_details.py L292–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L292-L293) `get_buying_price_map`; [item_variant_details.py L296–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L296-L297) `get_selling_price_map`

**Tests cited** `TestItemVariantDetails.test_average_prices_use_current_list_prices_in_the_company_currency`

---

<a id="e-stk-rpt-1-157"></a>

### E-STK-RPT-1-157 · Item Variant Details report currency

`defaulting` · trigger `called-by:get_price_map` · applies to Item Variant Details, Company · confidence high

The report currency is the `default_currency` of the current user's default company. The default company is the first company default of the user, or else `default_company` in Global Defaults. When there is no default company, or it has no currency, the system default `currency` is used. The currency selects which Item Prices are averaged and is shown with the rates; no exchange conversion takes place.

**Settings**

- Global Defaults `default_company` is the fallback company.

**Evidence** [item_variant_details.py L324–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L324-L326) `get_report_currency`; [__init__.py L13–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L13-L26) `get_default_company`; [__init__.py L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L48-L56) `get_company_currency`; [item_variant_details.py L311–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L311-L311) `get_price_map`

**Tests cited** `TestItemVariantDetails.test_average_prices_carry_their_currency`

---

<a id="e-stk-rpt-1-158"></a>

### E-STK-RPT-1-158 · Variant attribute values

`report` · trigger `called-by:get_variant_rows` · applies to Item Variant Details, Item Variant Attribute · confidence high

For each variant the report reads its Item Variant Attribute rows and places each `attribute_value` in the column of its `attribute` (the column key is the attribute name in scrubbed form). The rows are read without permission checks or ordering, so if an attribute occurs twice on a variant the last row read wins. A variant lacking an attribute leaves that column empty.

**Evidence** [item_variant_details.py L329–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L329-L344) `get_attribute_values_map`; [item_variant_details.py L104–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L104-L107) `get_variant_rows`

---

<a id="e-stk-rpt-1-159"></a>

### E-STK-RPT-1-159 · Item Where Used entry conditions

`permission` · trigger `report:Item Where Used` · applies to Item Where Used, Item · confidence high

The Item Where Used report produces data only when an `item` filter is given. The user must first have read permission on that specific Item, otherwise the report is refused. Without an item the report returns the full set of columns and no rows. The browser marks the item filter as mandatory and offers Section and Company as optional filters.

**Refused when**

- The user may not read the selected Item: a permission error is raised.

**Evidence** [item_where_used.py L11–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L11-L19) `execute`; [item_where_used.js L4–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.js#L4-L25) `<module>`

**Tests cited** `TestItemWhereUsed.test_restricted_item_is_refused`

---

<a id="e-stk-rpt-1-160"></a>

### E-STK-RPT-1-160 · Where Used and References sections and related item permission

`report` · trigger `called-by:execute` · applies to Item Where Used · confidence high

With no `section` filter both sections are collected, Where Used first; with the filter set to Where Used or References only that section is collected, and any other non-empty value collects nothing. Where Used gathers BOM component, Product Bundle component, BOM secondary item and Subcontracting BOM rows, in that order. References gathers BOM output, Product Bundle parent, item variant and item alternative rows, in that order. The `company` filter is passed only to the three BOM collectors.

**Evidence** [item_where_used.py L125–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L125-L132) `get_data`; [item_where_used.py L144–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L144-L153) `get_where_used_data`; [item_where_used.py L156–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L156-L165) `get_reference_data`; [item_where_used.py L7–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L7-L8) `<module>`; [item_where_used.py L125–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L125-L132) `get_data`

---

<a id="e-stk-rpt-1-161"></a>

### E-STK-RPT-1-161 · Where used as a BOM component

`report` · trigger `called-by:get_where_used_data` · applies to Item Where Used, BOM · confidence high

BOM component rows come from BOM Item lines with this `item_code` that belong to submitted BOMs (`docstatus` 1), ordered by BOM name and line number; a line is shown only when its BOM is among those the user may see (and matches the Company filter). The related item is the item the BOM produces. The row shows document BOM, line number, quantity, UOM, stock quantity, stock UOM, the BOM company, its default and active flags and, as detail, the sub-BOM number `bom_no`. Inactive and non-default BOMs are included, and each qualifying line gives its own row.

**Evidence** [item_where_used.py L168–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L168-L200) `get_bom_component_rows`

**Tests cited** `TestItemWhereUsed.test_item_used_in_bom_listed`, `TestItemWhereUsed.test_bom_rows_respect_user_permissions`

---

<a id="e-stk-rpt-1-162"></a>

### E-STK-RPT-1-162 · Where used as a BOM secondary item

`report` · trigger `called-by:get_where_used_data` · applies to Item Where Used, BOM · confidence high

BOM secondary item rows come from BOM Secondary Item lines with this `item_code` on submitted BOMs, ordered by BOM name and line number, and only for BOMs the user may see (and matching the Company filter). The related item is the item the BOM produces. The row shows line number, quantity, UOM, stock quantity, stock UOM, the BOM company, default and active flags and, as detail, the line's `secondary_item_type`.

**Evidence** [item_where_used.py L203–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L203-L235) `get_bom_secondary_item_rows`

---

<a id="e-stk-rpt-1-163"></a>

### E-STK-RPT-1-163 · Parent BOM lookup for component rows

`permission` · trigger `called-by:get_bom_component_rows` · applies to BOM · confidence high

For BOM component and secondary item rows the parent BOMs are looked up once per distinct non-blank name, with the user's permissions, restricted to submitted BOMs (`docstatus` 1) and to the Company filter when given. If there are no names, nothing is queried. A user without BOM read permission gets an empty lookup, so none of those rows are shown.

**Evidence** [item_where_used.py L445–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L445-L461) `get_bom_map`; [item_where_used.py L525–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L525-L529) `get_permitted_list`

**Tests cited** `TestItemWhereUsed.test_bom_rows_need_bom_read_permission`

---

<a id="e-stk-rpt-1-164"></a>

### E-STK-RPT-1-164 · BOMs that produce the item

`report` · trigger `called-by:get_reference_data` · applies to Item Where Used, BOM · confidence high

BOM Output rows list the submitted BOMs whose produced `item` is this item, filtered by company when given and read with the user's permissions, default BOMs first and then by name ascending. Each row shows the BOM, the related item (this item), the BOM `quantity` and `uom`, company, default flag and active flag. Inactive BOMs are included.

**Evidence** [item_where_used.py L238–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L238-L265) `get_bom_output_rows`

---

<a id="e-stk-rpt-1-165"></a>

### E-STK-RPT-1-165 · Where used as a Product Bundle component

`report` · trigger `called-by:get_where_used_data` · applies to Item Where Used, Product Bundle · confidence high

Product Bundle component rows come from Product Bundle Item lines with this `item_code` and `docstatus` 0, ordered by bundle name and line number, shown only when the parent bundle is visible to the user. The related item is the bundle's `new_item_code`. Stock quantity and stock UOM repeat the line quantity and UOM, without any conversion. The disabled flag of the bundle is shown and Active is 0 when it is disabled, 1 otherwise. The Company filter does not apply to these rows.

**Edge cases**

- Disabled bundles are listed too.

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

Product Bundle Parent rows list the Product Bundles with `docstatus` 0 whose `new_item_code` is this item, ordered by name and read with the user's permissions. Each row shows the bundle, the related item (this item), its disabled flag and Active as the inverse of that flag. Disabled bundles are included.

**Evidence** [item_where_used.py L301–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L301-L321) `get_product_bundle_parent_rows`

---

<a id="e-stk-rpt-1-168"></a>

### E-STK-RPT-1-168 · Use in Subcontracting BOMs

`report` · trigger `called-by:get_where_used_data` · applies to Item Where Used, Subcontracting BOM · confidence high

Subcontracting rows come from two readings of Subcontracting BOM, both with the user's permissions and with no company, document status or active filter. First, those naming this item as `service_item`, ordered by finished good and then name, with the service quantity and service UOM. Second, those naming it as `finished_good`, ordered by name, with the finished good quantity and UOM. In both cases the related item is the finished good and the `is_active` flag is shown, and both kinds belong to the Where Used section.

**Evidence** [item_where_used.py L324–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L324-L380) `get_subcontracting_bom_rows`

---

<a id="e-stk-rpt-1-169"></a>

### E-STK-RPT-1-169 · Variants of the item

`report` · trigger `called-by:get_reference_data` · applies to Item Where Used, Item · confidence high

Item Variant rows list the Items whose `variant_of` is this item, read with the user's permissions and ordered by name. Each row has document type Item, the variant as both document and related item, and its disabled flag. Disabled variants are included.

**Evidence** [item_where_used.py L383–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L383-L402) `get_variant_rows`

---

<a id="e-stk-rpt-1-170"></a>

### E-STK-RPT-1-170 · Item alternatives in both directions

`report` · trigger `called-by:get_reference_data` · applies to Item Where Used, Item Alternative · confidence high

Item Alternative rows are collected twice, both with the user's permissions. Records whose `item_code` is this item give an Item Alternative row with `alternative_item_code` as the related item, ordered by it. Records whose `alternative_item_code` is this item give an Alternative For Item row with `item_code` as the related item, ordered by item code. Both directions are listed for every record; the query has no other condition that would limit a record to one direction.

**Evidence** [item_where_used.py L405–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L405-L442) `get_item_alternative_rows`

---

<a id="e-stk-rpt-1-171"></a>

### E-STK-RPT-1-171 · Permission-aware reads used by Item Where Used

`permission` · trigger `called-by:get_data` · applies to Item Where Used · confidence high

The permission-aware read used by the Item Where Used report returns an empty list when the user lacks read permission on the document type; otherwise it returns all matching records the user may see, with no page limit. Name lists handed to such reads are first cleared of blank and repeated values, keeping first-seen order.

**Evidence** [item_where_used.py L525–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L525-L529) `get_permitted_list`; [item_where_used.py L511–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L511-L522) `get_unique_names`

---

<a id="e-stk-rpt-1-172"></a>

### E-STK-RPT-1-172 · Item Where Used columns and hiding of empty optional ones

`report` · trigger `called-by:get_columns` · applies to Item Where Used · confidence high

The Item Where Used report has the columns section, reference type, document type, document, related item, row, quantity, UOM, stock quantity, stock UOM, company, default, active, disabled and details. When there are rows, each of the five optional columns (`stock_quantity`, `stock_uom`, `company`, `is_default`, `details`) is removed if no row has a value for it. With no rows all columns are kept, and the other columns are never removed.

**Evidence** [item_where_used.py L483–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L483-L496) `hide_empty_optional_columns`; [item_where_used.py L22–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L22-L122) `get_columns`

---

<a id="e-stk-rpt-1-173"></a>

### E-STK-RPT-1-173 · What counts as a value in an optional column

`report` · trigger `called-by:hide_empty_optional_columns` · applies to Item Where Used · confidence high

A row has a value for an optional column only if the row contains that field. For a check box column the value counts only when it is true. For other columns any value other than missing or empty text counts, so a quantity of zero counts as a value.

**Evidence** [item_where_used.py L499–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L499-L508) `field_has_value`

---

<a id="e-stk-rpt-1-174"></a>

### E-STK-RPT-1-174 · Item Wise Consumption date check and row selection

`report` · trigger `report:Item Wise Consumption` · applies to Item Wise Consumption, Stock Ledger Entry · confidence high

The Item Wise Consumption report refuses a From Date later than the To Date; equal dates and a missing date are accepted by this check. It then makes at most one row for each item that has selected ledger entries. When a supplier filter is set, items that have no supplier list containing that supplier are skipped.

**Refused when**

- Both dates are given and From Date is after To Date: the user is told From Date must be before To Date.

**Edge cases**

- The browser prefills From Date with the start and To Date with the end of the current month.

**Evidence** [item_wise_consumption.py L16–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.py#L16-L30) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [item_wise_consumption.js L4–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.js#L4-L27) `<module>`

---

<a id="e-stk-rpt-1-175"></a>

### E-STK-RPT-1-175 · Consumption ledger selection

`calculation` · trigger `called-by:execute` · applies to Item Wise Consumption, Stock Ledger Entry, Stock Entry · confidence high

Consumption candidates are non-cancelled Stock Ledger Entries (`is_cancelled` 0), joined to their Item, that either reduce stock (`actual_qty` below 0) or have voucher type Delivery Note or Sales Invoice (so sales returns net off), and whose voucher type is not Stock Reconciliation. The posting date limits, inclusive at both ends, apply only when both From Date and To Date are given. Entries whose `voucher_detail_no` is a Stock Entry transfer line are then removed, and the rest are grouped by item. The query has no company, warehouse, stock item or permission condition.

**Evidence** [item_wise_consumption.py L82–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.py#L82-L122) `get_consumed_details`; [item_wise_consumption.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.py#L12-L12) `<module>`

**Tests cited** `TestItemWiseConsumption.test_returns_are_netted`, `TestItemWiseConsumption.test_stock_reconciliation_is_not_consumption`

---

<a id="e-stk-rpt-1-176"></a>

### E-STK-RPT-1-176 · Stock Entry transfer lines excluded from consumption

`calculation` · trigger `called-by:get_consumed_details` · applies to Item Wise Consumption, Stock Entry · confidence high

Among the selected entries of voucher type Stock Entry that have a line reference, a Stock Entry Detail line counts as a transfer, not consumption, when both its source warehouse (`s_warehouse`) and its target warehouse (`t_warehouse`) are non-blank. All ledger entries pointing at such a line are excluded from the report. If there are no Stock Entry references, no lookup is made and nothing is excluded.

**Evidence** [item_wise_consumption.py L125–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.py#L125-L140) `get_stock_entry_transfer_rows`

**Tests cited** `TestItemWiseConsumption.test_transfer_for_manufacture_is_not_consumption`

---

<a id="e-stk-rpt-1-177"></a>

### E-STK-RPT-1-177 · Consumed, delivered and total figures per item

`calculation` · trigger `called-by:execute` · applies to Item Wise Consumption · confidence high

For each item, Delivery Note and Sales Invoice entries subtract their `actual_qty` and `stock_value_difference` from delivered quantity and delivered amount, so outward movements add and returns deduct. Entries of Purchase Receipt and Purchase Invoice are ignored. All other entries subtract theirs from consumed quantity and consumed amount. Total quantity and total amount are delivered plus consumed. An item whose consumed quantity, consumed amount, delivered quantity and delivered amount are all zero gets no row. No rounding is applied.

**Edge cases**

- Amounts of different companies are added as they are, without currency conversion.

**Formula**

consumed = -sum(other actual_qty); delivered = -sum(sales actual_qty); total = delivered + consumed (amounts likewise from stock_value_difference)

**Evidence** [item_wise_consumption.py L33–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.py#L33-L59) `get_item_row`; [item_wise_consumption.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.py#L12-L13) `<module>`; [item_wise_consumption.py L33–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.py#L33-L44) `get_item_row`

**Tests cited** `TestItemWiseConsumption.test_returns_are_netted`

---

<a id="e-stk-rpt-1-178"></a>

### E-STK-RPT-1-178 · Suppliers associated with an item

`report` · trigger `called-by:execute` · applies to Item Wise Consumption, Purchase Receipt, Purchase Invoice · confidence high

The supplier list of an item is built from purchase documents for stock items (`is_stock_item` 1) only. Every line of every submitted Purchase Receipt adds its supplier. Then submitted Purchase Invoices with `update_stock` are read, and a supplier is added only for an item that has none yet, so an item without receipts gets just the supplier of the first invoice line returned. When a supplier filter is set, items whose list lacks that supplier are removed from the result; kept items retain all their suppliers. There is no date, company or return filter.

**Conditions**

- `docstatus` is 1 on the receipt or invoice.
- `update_stock` is 1 on the invoice.

**Edge cases**

- An item bought only on invoices from several suppliers lists only one, in an order the query does not define, so the supplier filter can miss it.
- Return documents also contribute suppliers.

**Evidence** [item_wise_consumption.py L143–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.py#L143-L207) `get_suppliers_details`

**Tests cited** `TestItemWiseConsumption.test_items_never_purchased_are_listed`

---

<a id="e-stk-rpt-1-179"></a>

### E-STK-RPT-1-179 · Items To Be Requested selection

`report` · trigger `report:Items To Be Requested` · applies to Items To Be Requested, Bin, Item · confidence high

The Items To Be Requested report lists Bins whose `projected_qty` is below 0 for items that are not disabled (`disabled` 0), sorted by projected quantity ascending, showing item, warehouse, actual, requested (`indented_qty`), reserved, ordered and projected quantities. It takes no filters, and it returns its columns even when there are no rows.

**Evidence** [items_to_be_requested.py L32–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/items_to_be_requested/items_to_be_requested.py#L32-L55) `get_data`; [items_to_be_requested.py L10–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/items_to_be_requested/items_to_be_requested.py#L10-L11) `execute`; [items_to_be_requested.py L14–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/items_to_be_requested/items_to_be_requested.py#L14-L29) `get_columns`

**Tests cited** `TestItemsToBeRequested.test_disabled_items_are_not_listed`

---

<a id="e-stk-rpt-1-180"></a>

### E-STK-RPT-1-180 · Recommended reorder level computation

`calculation` · trigger `report:Itemwise Recommended Reorder Level` · applies to Itemwise Recommended Reorder Level, Item · confidence high

The Itemwise Recommended Reorder Level report makes one row per item returned by its item query (see the item selection rule of this report). The period length is the number of days from From Date to To Date counting both ends. Total outgoing is the item's consumed quantity plus its delivered quantity, each 0 when missing. Average daily outgoing is total outgoing divided by the period length, rounded to the default `float_precision`. The recommended reorder level is that rounded average times `lead_time_days` plus `safety_stock`, with missing values as 0 and no further rounding.

**Settings**

- Default `float_precision` sets the decimals of the daily average; the system rounding method decides how ties round.

**Refused when**

- Both dates are given and From Date is after To Date: the user is told From Date must be before To Date.

**Edge cases**

- Items with no movement are still listed, with a reorder level equal to `safety_stock`.
- Returns larger than deliveries can make delivered quantity, the average and the level negative; no floor is applied.
- A missing From Date or To Date is read as the current date when the period length is computed; the movement queries then refuse to run without both dates (see [E-STK-RPT-1-185](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-185)).

**Formula**

days = (to_date - from_date) + 1; avg = round((consumed + delivered) / days, float_precision); reorder level = avg * lead_time_days + safety_stock

**Evidence** [itemwise_recommended_reorder_level.py L13–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.py#L13-L51) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [data.py L1242–1255](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1255) `rounded`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Tests cited** `TestItemwiseRecommendedReorderLevel.test_from_date_after_to_date_is_refused_with_the_right_message`, `TestItemwiseRecommendedReorderLevel.test_bundle_deliveries_count_for_their_components`

---

<a id="e-stk-rpt-1-181"></a>

### E-STK-RPT-1-181 · Order of variant rows within a template

`report` · trigger `called-by:get_data` · applies to Item Variant Details, Item · confidence medium

The Item Variant Details report asks for variants without stating an order, so the rows under each template follow the default list order of the Item document type, which is its `sort_field` creation with descending order (newest variant first). Template rows themselves are ordered by name.

**Open questions**

- That an unordered permission-aware list uses the document type sort settings is framework behaviour not cited here.

**Evidence** [item_variant_details.py L62–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L62-L66) `get_data`; [item_variant_details.py L39–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_variant_details/item_variant_details.py#L39-L42) `get_templates`; [item.json L1219–1220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1219-L1220) `<module>`

---

<a id="e-stk-rpt-1-182"></a>

### E-STK-RPT-1-182 · Where Used rows are kept only for readable related items

`permission` · trigger `called-by:execute` · applies to Item Where Used, Item · confidence high

After all rows are collected, the report reads the list of Items among the distinct related items that the user is permitted to see, and drops every row whose related item is not in that list, including rows with no related item. A user without read permission on the Item document type gets no rows at all.

**Evidence** [item_where_used.py L134–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L134-L141) `get_data`; [item_where_used.py L525–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L525-L529) `get_permitted_list`; [item_where_used.py L511–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_where_used/item_where_used.py#L511-L522) `get_unique_names`

---

<a id="e-stk-rpt-1-183"></a>

### E-STK-RPT-1-183 · Item Wise Consumption columns and supplier text

`report` · trigger `report:Item Wise Consumption` · applies to Item Wise Consumption · confidence high

The report columns are item, item name, description, stock UOM, consumed quantity, consumed amount, delivered quantity, delivered amount, total quantity, total amount and suppliers. Item name, description and UOM come from the first selected entry of the item. The supplier cell is the distinct supplier names joined by commas in no defined order, and is empty when none is known. The report definition also turns on a total row (`add_total_row`).

**Evidence** [item_wise_consumption.py L62–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.py#L62-L79) `get_columns`; [item_wise_consumption.py L46–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.py#L46-L59) `get_item_row`; [item_wise_consumption.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/item_wise_consumption/item_wise_consumption.json#L2-L2) `<module>`

---

<a id="e-stk-rpt-1-184"></a>

### E-STK-RPT-1-184 · Company Restriction on Items To Be Requested

`permission` · trigger `report:Items To Be Requested` · applies to Items To Be Requested, Item · confidence high

The Items To Be Requested report adds a Company Restriction condition on the item when the user has Company user permissions that apply to Item and at least one Item has a Company Restriction row. An item then stays only if its `restrict_to_companies` is 0 or its `allowed_companies` include one of the permitted companies. Without such permissions or rows, no restriction is applied.

**Conditions**

- The user has Company user permissions applicable to Item.
- Company Restriction rows exist for Item.

**Evidence** [items_to_be_requested.py L52–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/items_to_be_requested/items_to_be_requested.py#L52-L53) `get_data`; [company_restriction.py L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L69) `get_allowed_companies`; [company_restriction.py L83–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L83-L97) `get_allowed_masters_condition`; [company_restriction.py L110–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L110-L123) `get_restriction_criterion`; [company_restriction.py L155–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L155-L161) `get_restricted_master_doctypes`

---

<a id="e-stk-rpt-1-185"></a>

### E-STK-RPT-1-185 · Reorder level report row contents and required dates

`report` · trigger `report:Itemwise Recommended Reorder Level` · applies to Itemwise Recommended Reorder Level · confidence high

Each row shows item, item name, item group, brand, description, safety stock, lead time days, consumed, delivered, total outgoing, average daily outgoing and reorder level. The browser prefills From Date with a fiscal year date and To Date with today, and requires an item group. On the server a missing date is first read as today for the period length, but the movement queries then refuse to run without both `from_date` and `to_date` filters.

**Refused when**

- From Date or To Date is missing when movement quantities are read: the user is told both dates are required.

**Evidence** [itemwise_recommended_reorder_level.py L19–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.py#L19-L51) `execute`; [itemwise_recommended_reorder_level.py L54–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.py#L54-L68) `get_columns`; [itemwise_recommended_reorder_level.py L159–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.py#L159-L165) `get_filtered_query`; [itemwise_recommended_reorder_level.js L4–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.js#L4-L31) `<module>`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

---

<a id="e-stk-rpt-1-186"></a>

### E-STK-RPT-1-186 · Reserved Stock available quantity column

`calculation` · trigger `report:Reserved Stock` · applies to Reserved Stock, Bin · confidence high

The Reserved Stock report overwrites the column at position `AVAILABLE_QTY_INDEX` (9, counting from zero) of every row with the free quantity of the row's item and warehouse. Bins are read once for all items and warehouses present in the rows. Free quantity is the Bin's `actual_qty` minus its `reserved_stock`, with missing values treated as zero, and is 0 when no Bin exists for the pair; no floor is applied, so it can be negative. It reflects current stock, not stock at the entry date. When there are no rows nothing is read or changed.

**Formula**

available_qty = actual_qty - reserved_stock

**Evidence** [reserved_stock.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.py#L12-L12) `<module>`; [reserved_stock.py L91–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.py#L91-L110) `set_available_qty`

**Tests cited** `TestReservedStock.test_available_qty_is_the_current_free_stock`

---

<a id="e-stk-rpt-1-187"></a>

### E-STK-RPT-1-187 · Items covered by the reorder level report

`report` · trigger `called-by:execute` · applies to Itemwise Recommended Reorder Level, Item · confidence high

The Itemwise Recommended Reorder Level report covers only stock items that are not disabled (`is_stock_item` 1 and `disabled` 0). A Brand filter keeps one brand, and an Item Group filter keeps the chosen group and all groups below it. An Item Company Restriction condition is added when it applies to the user. The items are returned with name, description, brand, group, safety stock and lead time days, in no stated order.

**Edge cases**

- An Item Group filter that is empty or names no existing group adds no restriction.

**Evidence** [itemwise_recommended_reorder_level.py L71–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.py#L71-L98) `get_item_info`; [stock_ledger.py L899–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L899-L912) `get_item_group_condition`; [company_restriction.py L83–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L83-L97) `get_allowed_masters_condition`

---

<a id="e-stk-rpt-1-188"></a>

### E-STK-RPT-1-188 · Consumed quantity for reorder level

`calculation` · trigger `called-by:execute` · applies to Itemwise Recommended Reorder Level, Stock Ledger Entry, Stock Entry, Subcontracting Receipt · confidence high

Consumed quantity per item is the absolute value of the summed `actual_qty` of non-cancelled stock ledger entries with negative quantity and posting date in the period. Entries of Delivery Note, Sales Invoice, Purchase Receipt, Purchase Invoice and Stock Reconciliation vouchers are left out. So are entries of Stock Entries whose `purpose` is Material Transfer for Manufacture, Material Transfer or Send to Subcontractor, and entries of Subcontracting Receipts that are returns (`is_return`). No company or warehouse filter applies.

**Evidence** [itemwise_recommended_reorder_level.py L101–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.py#L101-L143) `get_consumed_items`

**Tests cited** `TestItemwiseRecommendedReorderLevel.test_purchase_returns_are_not_consumption`, `TestItemwiseRecommendedReorderLevel.test_stock_reconciliation_is_not_consumption`, `TestItemwiseRecommendedReorderLevel.test_subcontracting_receipt_consumption_counts_but_its_return_does_not`

---

<a id="e-stk-rpt-1-189"></a>

### E-STK-RPT-1-189 · Delivered quantity for reorder level

`calculation` · trigger `called-by:execute` · applies to Itemwise Recommended Reorder Level, Stock Ledger Entry · confidence high

Delivered quantity per item is the negated sum of `actual_qty` of all non-cancelled Delivery Note and Sales Invoice stock ledger entries with posting date in the period. Returns are included, so they reduce it and can make it negative. A missing sum counts as 0. No company or warehouse filter applies.

**Formula**

delivered = -sum(actual_qty)

**Evidence** [itemwise_recommended_reorder_level.py L146–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.py#L146-L156) `get_delivered_items`

**Tests cited** `TestItemwiseRecommendedReorderLevel.test_bundle_deliveries_count_for_their_components`

---

<a id="e-stk-rpt-1-190"></a>

### E-STK-RPT-1-190 · Reorder level ledger queries require both dates

`validation` · trigger `called-by:get_consumed_items` · applies to Itemwise Recommended Reorder Level · confidence high

Both ledger queries of the report restrict `posting_date` to between From Date and To Date inclusive, and refuse to run when either date is missing.

**Refused when**

- A date is missing: the user is told both From and To dates are required.

**Evidence** [itemwise_recommended_reorder_level.py L159–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/itemwise_recommended_reorder_level/itemwise_recommended_reorder_level.py#L159-L165) `get_filtered_query`

---

<a id="e-stk-rpt-1-191"></a>

### E-STK-RPT-1-191 · Landed Cost Report vouchers and filters

`report` · trigger `report:Landed Cost Report` · applies to Landed Cost Report, Landed Cost Voucher · confidence high

The Landed Cost Report refuses a From Date after the To Date and lists the receipt rows of submitted Landed Cost Vouchers (`docstatus` 1) of the filtered `company`, ordered by voucher name and then row number. The `posting_date` range, inclusive, applies only when both dates are given; the receipt type and receipt number filters apply when given. A voucher with no receipt row left after filtering does not appear.

**Refused when**

- From Date after To Date: the user is told From Date must be before To Date.

**Edge cases**

- The queries apply no user-permission condition.

**Evidence** [landed_cost_report.py L13–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.py#L13-L19) `execute`; [landed_cost_report.py L103–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.py#L103-L137) `get_landed_cost_vouchers`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-stk-rpt-1-192"></a>

### E-STK-RPT-1-192 · Landed cost allocated to each receipt

`calculation` · trigger `called-by:get_landed_cost_vouchers` · applies to Landed Cost Report, Landed Cost Item · confidence high

The landed cost shown for a receipt row is the sum of `applicable_charges` of the Landed Cost Item rows of the same voucher with the same receipt document type and receipt document, or 0 when there are none. The sum is converted to a number with no explicit rounding.

**Edge cases**

- A receipt listed twice on one voucher would show the whole sum on each row.

**Formula**

landed cost = sum(applicable_charges) per voucher and receipt

**Evidence** [landed_cost_report.py L140–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.py#L140-L152) `get_receipt_allocations`; [landed_cost_report.py L130–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.py#L130-L135) `get_landed_cost_vouchers`

**Tests cited** `TestLandedCostReport.test_receipt_rows_show_their_share_of_the_landed_cost`

---

<a id="e-stk-rpt-1-193"></a>

### E-STK-RPT-1-193 · Vendor invoices of a landed cost voucher

`report` · trigger `called-by:get_data` · applies to Landed Cost Report, Landed Cost Vendor Invoice · confidence high

Vendor invoices are read from the Landed Cost Vendor Invoice rows with `docstatus` 1 whose parent is one of the listed vouchers, ordered by row number, and grouped per voucher. They are not narrowed by the receipt filters. When no voucher is listed, they are not queried.

**Evidence** [landed_cost_report.py L155–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.py#L155-L176) `get_vendor_invoices`; [landed_cost_report.py L71–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.py#L71-L73) `get_data`

**Tests cited** `TestLandedCostReport.test_vendor_invoices_are_listed_on_their_own_rows`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-194"></a>

### E-STK-RPT-1-194 · Landed Cost Report row layout

`report` · trigger `called-by:execute` · applies to Landed Cost Report · confidence high

Each voucher's first receipt row carries the voucher name; its further rows omit it. Each receipt row shows the landed cost, the default currency of the filtered company, and the receipt type and number. After a voucher's receipt rows, each of its vendor invoices is a separate row holding only the invoice. The columns are voucher, landed cost, hidden currency, receipt type, receipt number and vendor invoice.

**Evidence** [landed_cost_report.py L67–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.py#L67-L100) `get_data`; [landed_cost_report.py L22–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/landed_cost_report/landed_cost_report.py#L22-L64) `get_columns`

---

<a id="e-stk-rpt-1-195"></a>

### E-STK-RPT-1-195 · Negative batch detection across warehouses

`calculation` · trigger `report:Negative Batch Report` · applies to Negative Batch Report, Batch, Stock Ledger Entry · confidence high

For every combination of scanned warehouse and scanned batch, the Negative Batch Report runs the Stock Ledger report for that batch from 12 years before today to today, with the warehouse, its company and serial and batch bundles segregated. It walks the returned rows and reports the first one whose `qty_after_transaction`, rounded to the default `float_precision` (2 if unset), is below 0; once a warehouse and batch pair is reported, later rows of that pair are skipped. No filter is mandatory on the server.

**Settings**

- Default `float_precision` sets the rounding before the negative test.

**Edge cases**

- Rows dated before the 12-year window are only represented by the opening row.
- The opening row is examined like any other row; see the opening row rule.

**Porting notes**

- One full ledger report runs per warehouse and batch pair, which is very slow for large data.

**Evidence** [negative_batch_report.py L88–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L88-L137) `get_data`; [negative_batch_report.py L11–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L11-L21) `execute`

---

<a id="e-stk-rpt-1-196"></a>

### E-STK-RPT-1-196 · Running batch balance inside the ledger report

`calculation` · trigger `called-by:get_data` · applies to Negative Batch Report, Stock Ledger Entry · confidence high

In the ledger run used here, bundle entries are shown one per row and, since a batch filter is set, each row's balance quantity and value are the running totals for its batch, started from the opening balance of the batch.

**Evidence** [stock_ledger.py L73–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L73-L80) `<module>`; [stock_ledger.py L248–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L248-L260) `get_segregated_bundle_entries`; [negative_batch_report.py L111–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L111-L117) `get_data`

---

<a id="e-stk-rpt-1-197"></a>

### E-STK-RPT-1-197 · Negative batch row content

`report` · trigger `called-by:get_data` · applies to Negative Batch Report · confidence high

A reported Negative Batch row shows the posting date and time (the ledger row's `date`), batch, item, warehouse, previous quantity, transaction quantity `actual_qty`, resulting quantity, voucher type and voucher number. Previous quantity is the balance of the preceding ledger row in the same run, or 0 for the first row. The quantities are shown unrounded. The row also carries an item name, for which there is no column.

**Evidence** [negative_batch_report.py L111–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L111-L135) `get_data`; [negative_batch_report.py L24–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L24-L85) `get_columns`

---

<a id="e-stk-rpt-1-198"></a>

### E-STK-RPT-1-198 · Warehouses scanned for negative batches

`report` · trigger `called-by:get_data` · applies to Negative Batch Report, Warehouse · confidence high

Only warehouses that are enabled and are not groups (`disabled` 0, `is_group` 0) are scanned, narrowed to the `company` filter and to the single `warehouse` filter when given. They are read without user-permission filtering at this step.

**Evidence** [negative_batch_report.py L140–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L140-L148) `get_warehouses`

---

<a id="e-stk-rpt-1-199"></a>

### E-STK-RPT-1-199 · Batches scanned for negative stock

`report` · trigger `called-by:get_data` · applies to Negative Batch Report, Batch · confidence high

All Batch records are scanned, including disabled and expired ones, or only those whose `item` is the selected item. They are read without user-permission filtering. The work therefore grows with the number of batches times the number of warehouses.

**Evidence** [negative_batch_report.py L151–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L151-L156) `get_batches`; [negative_batch_report.py L95–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L95-L96) `get_data`

---

<a id="e-stk-rpt-1-200"></a>

### E-STK-RPT-1-200 · Product Bundle Balance assembly

`report` · trigger `report:Product Bundle Balance` · applies to Product Bundle Balance, Product Bundle · confidence high

For each selected bundle, the Product Bundle Balance report takes its components and their latest balances, and collects every warehouse in which at least one component has a balance above 0, with the company of that ledger entry. For each such warehouse it emits a bundle row, followed by one indented row per component line showing that component's balance (0 when none) and required quantity. A bundle with no such warehouse produces no rows.

**Evidence** [product_bundle_balance.py L18–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L18-L89) `execute`; [product_bundle_balance.py L92–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L92-L135) `get_columns`

---

<a id="e-stk-rpt-1-201"></a>

### E-STK-RPT-1-201 · Buildable bundle quantity from component stock

`calculation` · trigger `called-by:execute` · applies to Product Bundle Balance, Product Bundle Item · confidence high

Each component line's required quantity is its `qty` times its unit conversion factor, rounded to 9 decimals. For a warehouse, the number of bundles a line allows is the component balance divided by the required quantity, computed in decimal arithmetic, rounded down, and never below 0. The bundle quantity is the smallest of these over all lines; a component with no balance there counts as 0.

**Edge cases**

- A required quantity of zero causes a division error.
- The same component on two lines is evaluated line by line against the full balance; the lines are not added together.

**Formula**

bundle qty = min over components of max(0, floor(actual qty / required stock qty))

**Evidence** [product_bundle_balance.py L32–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L32-L40) `execute`; [product_bundle_balance.py L56–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L56-L87) `execute`

**Tests cited** `TestProductBundleBalance.test_bundle_qty_is_limited_by_scarcest_child`, `TestProductBundleBalance.test_component_qty_is_converted_to_stock_uom`, `TestProductBundleBalanceQuantity.test_bundle_qty_from_component_stock`

---

<a id="e-stk-rpt-1-202"></a>

### E-STK-RPT-1-202 · Component unit conversion factor

`calculation` · trigger `called-by:execute` · applies to Product Bundle Item, Item · confidence high

The conversion factor of a component line is 1 when the line has no `uom` or uses the stock UOM. Otherwise it is the factor for that UOM from the UOM Conversion Detail of the item or, for a variant, of its template, the item's own row being preferred. If neither has one, the general UOM conversion factor between the two units is used, and 1 when the result is missing or zero.

**Evidence** [packed_item.py L429–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L429-L433) `get_component_conversion_factor`; [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`; [product_bundle_balance.py L34–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L34-L36) `execute`

**Tests cited** `TestProductBundleBalance.test_component_qty_is_converted_to_stock_uom`

---

<a id="e-stk-rpt-1-203"></a>

### E-STK-RPT-1-203 · Bundles and components selected for balance

`report` · trigger `called-by:execute` · applies to Product Bundle Balance, Product Bundle, Item · confidence high

Selected bundles are Items joined to a Product Bundle by `new_item_code`, with both the item and the bundle enabled. An item filter selects that item only and overrides the brand and item group filters; otherwise brand and item group (including descendant groups) apply together. Components are all lines of every Product Bundle whose `new_item_code` is a selected item, excluding a line whose item equals the bundle item; this component query does not repeat the disabled check.

**Edge cases**

- Lines of a disabled Product Bundle of a selected item are mixed with those of its enabled one.
- Component details share one lookup with bundle details, so a bundle item that is also a component elsewhere is shown with the component line's details.
- A selected bundle with no remaining component lines has no entry in the component map, and processing it fails.

**Evidence** [product_bundle_balance.py L138–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L138-L210) `get_items`

---

<a id="e-stk-rpt-1-204"></a>

### E-STK-RPT-1-204 · Latest component balance per warehouse

`calculation` · trigger `called-by:execute` · applies to Product Bundle Balance, Stock Ledger Entry · confidence high

For each component and warehouse the balance is `qty_after_transaction` of the non-cancelled stock ledger entry at the latest posting date-time, restricted by the `company` filter, by the warehouse filter including its child warehouses, and to posting dates on or before the `date` filter. Entries are read in creation order and the last one stored for a component and warehouse wins, so among several at the same date-time the one created last gives the balance. With no components nothing is queried.

**Edge cases**

- A warehouse filter naming no existing warehouse is ignored.
- No user-permission condition is applied to these entries.

**Evidence** [product_bundle_balance.py L221–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L221-L262) `get_stock_ledger_entries`; [product_bundle_balance.py L213–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L213-L218) `get_stock_balance`

**Tests cited** `TestProductBundleBalance.test_balance_is_taken_on_the_report_date`, `TestProductBundleBalance.test_last_of_entries_at_the_same_time_gives_the_balance`

---

<a id="e-stk-rpt-1-205"></a>

### E-STK-RPT-1-205 · Latest posting time per item and warehouse

`calculation` · trigger `called-by:get_stock_ledger_entries` · applies to Product Bundle Balance, Stock Ledger Entry · confidence high

The latest posting date-time is found per item and warehouse over non-cancelled entries of the components, with the same warehouse tree, company and report date (inclusive) restrictions as the balance query.

**Evidence** [product_bundle_balance.py L265–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L265-L296) `get_item_wise_max_posting_datetime`

---

<a id="e-stk-rpt-1-206"></a>

### E-STK-RPT-1-206 · Purchase Receipt Trends filter validation

`validation` · trigger `report:Purchase Receipt Trends` · applies to Purchase Receipt Trends · confidence high

Purchase Receipt Trends first fills a missing fiscal year with the one containing today and a missing company with the user default. It then requires Fiscal Year, Based On, Period and Company, requires the fiscal year to exist, refuses Group By equal to Based On, and refuses a `period_based_on` value other than posting date or billing date when one is given.

**Refused when**

- Fiscal Year, Based On, Period or Company is still empty after defaulting: the user is told that field is mandatory.
- The fiscal year does not exist: the user is told so.
- Based On equals Group By: the user is told they cannot be the same.
- `period_based_on` is given and is neither posting date nor billing date: the user is told which two values are allowed.

**Evidence** [purchase_receipt_trends.py L10–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/purchase_receipt_trends/purchase_receipt_trends.py#L10-L19) `execute`; [trends.py L62–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L62-L83) `validate_filters`

---

<a id="e-stk-rpt-1-207"></a>

### E-STK-RPT-1-207 · Purchase Receipt Trends record selection

`report` · trigger `report:Purchase Receipt Trends` · applies to Purchase Receipt Trends, Purchase Receipt · confidence high

Totals use submitted Purchase Receipts of the company with `posting_date` within the fiscal year, restricted by the user's record permissions and chosen items. Returns are not excluded. For Based On Project, the line's project is used and lines without one are excluded.

**Evidence** [trends.py L105–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L105-L126) `get_conditions`; [trends.py L129–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L129-L141) `get_base_query`; [trends.py L94–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L94-L102) `get_trans_date`; [trends.py L622–623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L622-L623) `based_wise_columns_query`; [purchase_receipt_trends.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/purchase_receipt_trends/purchase_receipt_trends.py#L14-L15) `execute`

**Tests cited** `TestPurchaseReceiptTrends.test_receipt_qty_in_trend`, `TestPurchaseReceiptTrends.test_item_filter_restricts_rows`

---

<a id="e-stk-rpt-1-208"></a>

### E-STK-RPT-1-208 · Purchase Receipt Trends measures, grouping and totals

`calculation` · trigger `report:Purchase Receipt Trends` · applies to Purchase Receipt Trends · confidence high

The fiscal year is cut into periods of 1, 3, 6 or 12 months. Each period and the overall total sum `stock_qty` and `base_net_amount`. Based On Supplier joins the Supplier master for name and group, and Supplier Group groups by the master's group. A Group By of Item or Supplier adds one detail row per distinct value under each Based On row. A total row sums the Based On rows.

**Evidence** [trends.py L348–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L348-L351) `get_period_date_ranges`; [trends.py L303–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L303-L306) `period_wise_columns_query`; [trends.py L579–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L579-L604) `based_wise_columns_query`; [trends.py L188–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L188-L229) `get_data`; [purchase_receipt_trends.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/purchase_receipt_trends/purchase_receipt_trends.py#L14-L15) `execute`

**Tests cited** `TestPurchaseReceiptTrends.test_monthly_period_buckets`, `TestPurchaseReceiptTrends.test_quarterly_period_buckets`, `TestPurchaseReceiptTrends.test_based_on_supplier`, `TestPurchaseReceiptTrends.test_group_by_item_under_supplier`

---

<a id="e-stk-rpt-1-209"></a>

### E-STK-RPT-1-209 · Purchase Receipt Trends chart

`report` · trigger `called-by:execute` · applies to Purchase Receipt Trends · confidence high

The Purchase Receipt Trends chart is omitted (an empty list) only when the data list is empty; the data builder always appends a total row, so a period with no receipts still gives a chart definition with no bars. With Group By, rows whose first column is blank (the detail rows) are removed. The rows are sorted by their last column, the total amount, highest first, cut to the first 10, and the total row is then skipped. Each bar is labelled by the first column and valued by the total amount in company currency.

**Edge cases**

- When the total row ranks among the first 10, which is usual, at most nine bars are drawn even if more rows exist.

**Evidence** [purchase_receipt_trends.py L22–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/purchase_receipt_trends/purchase_receipt_trends.py#L22-L58) `get_chart_data`; [trends.py L228–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L228-L229) `get_data`; [trends.py L242–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L242-L243) `get_data`

---

<a id="e-stk-rpt-1-210"></a>

### E-STK-RPT-1-210 · Reserved Stock report required filters

`validation` · trigger `report:Reserved Stock` · applies to Reserved Stock · confidence high

The Reserved Stock report requires a non-empty filter set containing `company`, `from_date` and `to_date`, checked in that order, and refuses a From Date after the To Date.

**Refused when**

- No filters at all: the user is asked to set filters.
- Company, From Date or To Date is empty: the user is asked to set that field.
- From Date after To Date: the user is told From Date must be before To Date.

**Evidence** [reserved_stock.py L26–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.py#L26-L34) `validate_filters`; [reserved_stock.py L15–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.py#L15-L23) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-stk-rpt-1-211"></a>

### E-STK-RPT-1-211 · Reservation entries listed

`report` · trigger `called-by:execute` · applies to Reserved Stock, Stock Reservation Entry · confidence high

The Reserved Stock report lists submitted Stock Reservation Entries (`docstatus` 1) of the company whose creation date lies between From Date and To Date inclusive, with the user's permissions enforced. Item, warehouse, voucher type and number, source voucher type and number, reservation basis, status, project and entry name filters are optional exact matches. Each row shows creation time, warehouse, item, stock UOM, voucher, reserved, delivered, transferred and consumed quantities, available quantity, voucher and source references, entry, status, project and company. The query states no ordering.

**Edge cases**

- A warehouse filter does not include child warehouses.

**Evidence** [reserved_stock.py L37–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.py#L37-L88) `get_data`; [reserved_stock.py L113–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.py#L113-L241) `get_columns`

**Tests cited** `TestReservedStock.test_reserved_stock_report`, `TestReservedStock.test_report_applies_user_permissions`, `TestReservedStock.test_transferred_and_consumed_qty_are_shown`

---

<a id="e-stk-rpt-1-212"></a>

### E-STK-RPT-1-212 · Documents that open the Reserved Stock report

`integration` · trigger `client` · applies to Reserved Stock, Sales Order, Pick List · confidence high

A Sales Order, a Subcontracting Order and other documents using the shared stock reservation script open the Reserved Stock report filtered to their company and to themselves as voucher. The From Date is the transaction date (the shared script falls back to the creation date) and the To Date is the latest modification date among the item rows. A Pick List opens it with voucher type Sales Order, itself as source voucher and From Date equal to its creation date.

**Evidence** [sales_order.js L609–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L609-L616) `<module>`; [subcontracting_order.js L447–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L447-L458) `<module>`; [stock_reservation.js L373–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L373-L386) `<module>`; [pick_list.js L339–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L339-L347) `<module>`; [reserved_stock.py L68–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/reserved_stock/reserved_stock.py#L68-L83) `get_data`

---

<a id="e-stk-rpt-1-213"></a>

### E-STK-RPT-1-213 · Serial and Batch Summary entries shown

`report` · trigger `report:Serial and Batch Summary` · applies to Serial and Batch Summary, Serial and Batch Bundle · confidence high

The Serial and Batch Summary report refuses a From Date after the To Date. It lists one row per submitted, uncancelled Serial and Batch Entry with the voucher, company and item of its bundle, ordered by posting date-time. When no voucher type is filtered, bundles of Pick List and POS Invoice are hidden because they only reserve stock.

**Refused when**

- From Date after To Date: the user is told From Date must be before To Date.

**Evidence** [serial_and_batch_summary.py L11–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L11-L16) `execute`; [serial_and_batch_summary.py L19–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L19-L41) `get_data`; [serial_and_batch_summary.py L45–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L45-L54) `get_filter_conditions`; [serial_batch_bundle.py L40–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L40-L40) `<module>`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestSerialAndBatchSummary.test_pick_list_bundle_moves_no_stock`, `TestSerialAndBatchSummary.test_unconsolidated_pos_invoice_bundle_moves_no_stock`

---

<a id="e-stk-rpt-1-214"></a>

### E-STK-RPT-1-214 · Serial and Batch Summary filter matching

`report` · trigger `called-by:get_data` · applies to Serial and Batch Summary · confidence high

Voucher type and company match the bundle, voucher numbers are matched as a list on the bundle, item code, serial number and batch match the entry, and a warehouse includes its descendants. The date range on the entry's `posting_datetime` applies only when both dates are given. The query adds no record permission filtering.

**Porting notes**

- The unpermissioned read should be reviewed when porting.

**Evidence** [serial_and_batch_summary.py L56–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L56-L82) `get_filter_conditions`; [serial_and_batch_summary.py L22–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L22-L23) `get_data`

**Tests cited** `TestSerialAndBatchSummary.test_group_warehouse_includes_its_warehouses`

---

<a id="e-stk-rpt-1-215"></a>

### E-STK-RPT-1-215 · Serial and Batch Summary column selection

`report` · trigger `called-by:execute` · applies to Serial and Batch Summary, Item · confidence high

The Serial and Batch Summary report always shows company, bundle, posting date, quantity, incoming rate and change in stock value. Voucher type and number are omitted when a voucher number filter is set, item code and name when an item filter is set, and warehouse when the filtered warehouse is not a group. Item traits are looked up for the filtered item, or, when a voucher type is filtered, for the single item all rows share. Then Serial No appears only if the item has `has_serial_no` and Batch No only if it has `has_batch_no`; without a looked-up item both appear.

**Evidence** [serial_and_batch_summary.py L85–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L85-L190) `get_columns`

**Tests cited** `TestSerialAndBatchSummary.test_qty_column_is_shown_for_serial_items`

---

<a id="e-stk-rpt-1-216"></a>

### E-STK-RPT-1-216 · Scope and permission check for serial and batch pickers

`permission` · trigger `called-by:get_serial_nos, get_batch_nos` · applies to Serial and Batch Summary, Item · confidence high

The serial number and batch pickers of the Serial and Batch Summary report return nothing unless an item or voucher numbers are given, or when voucher numbers are given without a voucher type. Read permission is then required on each named voucher (a single name or a list) and on the named item.

**Refused when**

- The user may not read one of the named vouchers.
- The user may not read the named item.

**Evidence** [serial_and_batch_summary.py L291–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L291-L308) `has_filter_scope`; [serial_and_batch_summary.py L213–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L213-L214) `get_serial_nos`; [serial_and_batch_summary.py L252–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L252-L253) `get_batch_nos`

**Tests cited** `TestSerialAndBatchSummary.test_serial_filter_needs_voucher_and_item_read`

---

<a id="e-stk-rpt-1-217"></a>

### E-STK-RPT-1-217 · Serial number picker results

`report` · trigger `api:erpnext.stock.report.serial_and_batch_summary.serial_and_batch_summary.get_serial_nos` · applies to Serial and Batch Summary, Serial No · confidence high

If the scope check passes and the user has select permission on Serial No, the serial picker works in one of two ways. With voucher numbers it takes one submitted, uncancelled bundle matching the voucher type and numbers and returns the serial numbers of that bundle's entries; typed text filters by substring, and without text only entries with a serial number are returned. The item filter is not applied in this case. Without voucher numbers it returns the Serial No records of the item that the user may see, filtered by the typed text. The paging arguments are ignored.

**Edge cases**

- Only one bundle is used even when the vouchers have several, so serial numbers of the others are not offered.

**Evidence** [serial_and_batch_summary.py L212–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L212-L246) `get_serial_nos`

**Tests cited** `TestSerialAndBatchSummary.test_serial_filter_lists_serial_nos_of_permitted_company`

---

<a id="e-stk-rpt-1-218"></a>

### E-STK-RPT-1-218 · Batch picker results

`report` · trigger `api:erpnext.stock.report.serial_and_batch_summary.serial_and_batch_summary.get_batch_nos` · applies to Serial and Batch Summary, Batch · confidence high

If the scope check passes and the user has select permission on Batch, the batch picker works in one of two ways. With voucher numbers it takes one submitted, uncancelled bundle matching the voucher type and numbers and returns the batch numbers of its entries, filtered by typed text on the batch number, or else only entries that have one; the item filter is not applied. Without voucher numbers it lists the Batch records of the item that the user may see whose name contains the typed text. The paging arguments are ignored.

**Edge cases**

- Only one bundle of the named vouchers is searched.

**Evidence** [serial_and_batch_summary.py L251–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L251-L288) `get_batch_nos`

**Tests cited** `TestSerialAndBatchSummary.test_batch_filter_lists_nothing_without_access_to_batches`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-219"></a>

### E-STK-RPT-1-219 · Traceability run and required filter

`validation` · trigger `report:Serial No and Batch Traceability` · applies to Serial No and Batch Traceability · confidence high

The Serial No and Batch Traceability report requires at least one of item code, batches or serial numbers. It then traces, sets one flag if any result row has a serial number and another if any has a batch number, and builds the columns from those two flags.

**Refused when**

- None of the three filters is filled: the user is asked to choose one.

**Evidence** [serial_no_and_batch_traceability.py L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L13-L20) `execute`; [serial_no_and_batch_traceability.py L23–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L23-L36) `check_has_serial_no_in_data`; [serial_no_and_batch_traceability.py L47–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L47-L52) `ReportData.validate_filters`

---

<a id="e-stk-rpt-1-220"></a>

### E-STK-RPT-1-220 · Traceability working state

`data-model` · trigger `called-by:execute` · applies to Serial No and Batch Traceability · confidence high

At the start of a trace the report fixes which master is traced and creates an empty cache of finished good entries and two empty sets that record the nodes on the current forward and backward paths, used to stop cycles. With an item filter, the master is Serial No if the item has serial numbers, else Batch. Without an item filter it is Serial No when serial numbers are given, and Batch otherwise. An item with neither serial numbers nor batches is also traced by Batch, and with an item filter the serial number filter does not affect this choice.

**Evidence** [serial_no_and_batch_traceability.py L40–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L40-L45) `ReportData.__init__`; [serial_no_and_batch_traceability.py L356–373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L356-L373) `ReportData.get_doctype`; [serial_no_and_batch_traceability.py L356–373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L356-L373) `ReportData.get_doctype`

---

<a id="e-stk-rpt-1-221"></a>

### E-STK-RPT-1-221 · Trace direction orchestration

`report` · trigger `called-by:execute` · applies to Serial No and Batch Traceability · confidence high

With direction Backward or Both, the report takes the starting serial or batch records, replaces each that has producing Stock Entries by one row per such entry, groups them as source data, and expands raw materials only for groups whose reference document type is Stock Entry. With Forward or Both, it follows each starting serial number, or else batch, onward, collecting into one shared result. Backward rows are listed before forward rows. With no direction or any other value the result is empty.

**Evidence** [serial_no_and_batch_traceability.py L54–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L54-L81) `ReportData.get_data`; [serial_no_and_batch_traceability.py L133–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L133-L146) `ReportData.split_by_production_entries`; [serial_no_and_batch_traceability.js L51–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.js#L51-L57) `<module>`

**Tests cited** `TestSerialNoAndBatchTraceability.test_forward_and_backward_directions`

---

<a id="e-stk-rpt-1-223"></a>

### E-STK-RPT-1-223 · Negative opening balance in the Negative Batch Report

`report` · trigger `called-by:get_data` · applies to Negative Batch Report, Batch · confidence medium

The ledger run for one batch starts with an opening row that sums the movements dated before `from_date`. That row has a balance but no warehouse, date, batch or voucher. If its balance is negative, the Negative Batch Report records it with those cells blank; because the duplicate check uses the row warehouse (empty here) and the batch, one such blank row can appear per batch, in addition to a later row for the same batch and warehouse.

**Evidence** [negative_batch_report.py L112–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L112-L133) `get_data`; [stock_ledger.py L726–731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L726-L731) `get_opening_balance_from_batch`; [stock_ledger.py L655–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L655-L661) `get_opening_balance_from_batch`

---

<a id="e-stk-rpt-1-224"></a>

### E-STK-RPT-1-224 · Warehouse permissions in the Negative Batch ledger runs

`permission` · trigger `called-by:get_data` · applies to Negative Batch Report, Warehouse · confidence high

Each ledger run applies the user's Warehouse user permissions for Stock Ledger Entry. When the user has such permissions, the warehouse of the run is kept only if it is among the permitted leaf warehouses (`is_group` 0); otherwise the run returns no rows, so nothing is reported for that warehouse.

**Evidence** [stock_ledger.py L825–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L825-L839) `apply_permitted_warehouses`; [stock_ledger.py L31–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L31-L33) `execute`; [negative_batch_report.py L97–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/negative_batch_report/negative_batch_report.py#L97-L109) `get_data`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-225"></a>

### E-STK-RPT-1-225 · Product Bundle Balance browser filters

`defaulting` · trigger `client` · applies to Product Bundle Balance · confidence high

The browser requires Company (user default) and Date (today) for the Product Bundle Balance report and offers item, item group, brand and warehouse filters. The item picker is limited to non-stock items (`is_stock_item` 0). Rows without a `parent_item`, that is the bundle rows, are shown in bold. The server itself requires none of these filters.

**Evidence** [product_bundle_balance.js L4–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.js#L4-L66) `<module>`; [product_bundle_balance.py L19–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/product_bundle_balance/product_bundle_balance.py#L19-L20) `execute`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-229"></a>

### E-STK-RPT-1-229 · Serial and Batch Summary browser filters and document button

`defaulting` · trigger `client` · applies to Serial and Batch Summary · confidence high

The browser prefills the Serial and Batch Summary with the user default company, a From Date one month before today and a To Date of today, and offers voucher numbers only after a voucher type is chosen. A submitted document whose items carry bundles gets a button that opens the report for that voucher, with both dates set to its posting date or else its transaction date.

**Evidence** [serial_and_batch_summary.js L6–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.js#L6-L62) `<module>`; [utils.js L216–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L216-L240) `<module>`

---

<a id="e-stk-rpt-1-232"></a>

### E-STK-RPT-1-232 · Starting records of a trace

`report` · trigger `called-by:ReportData.get_data` · applies to Serial No and Batch Traceability, Serial No, Batch · confidence high

Starting records of a trace are read from the Serial No or Batch master, with the source document (`reference_doctype`, `reference_name`), item, and expiry data (batch expiry, or warranty and maintenance expiry). When batches are selected they filter the Batch names, or the serial numbers' `batch_no`; serial numbers filter only when no batches are selected. The item filter applies to both masters, and an Item Company Restriction condition is added when it applies. No permission, disabled or ordering condition is stated, so an item filter alone selects every record of the item.

**Edge cases**

- When the traced master is Batch and only serial numbers are selected (a batch-tracked item filter), the serial numbers are compared with batch names.
- A lookup of one named record during recursion filters by name only.

**Evidence** [serial_no_and_batch_traceability.py L307–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L307-L331) `ReportData.get_serial_no_batches`; [serial_no_and_batch_traceability.py L337–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L337-L354) `ReportData.get_serial_no_batches`

**Tests cited** `TestSerialNoAndBatchTraceability.test_batch_filter_lists_serial_nos_of_a_serial_and_batch_item`

---

<a id="e-stk-rpt-1-233"></a>

### E-STK-RPT-1-233 · Single record lookup during recursion

`report` · trigger `called-by:ReportData.get_component_sources` · applies to Serial No and Batch Traceability · confidence high

A lookup by name returns that master record of the traced document type, or nothing if it does not exist there.

**Evidence** [serial_no_and_batch_traceability.py L332–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L332-L335) `ReportData.get_serial_no_batches`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-234"></a>

### E-STK-RPT-1-234 · Every production entry of a traced value is a separate source

`calculation` · trigger `called-by:ReportData.get_data` · applies to Serial No and Batch Traceability, Stock Entry · confidence high

For each starting record, one copy is made for every Stock Entry that produced its serial or batch number, with `reference_doctype` set to Stock Entry and `reference_name` to that entry, replacing the source document held on the master. A record whose value has no production entry is kept unchanged.

**Evidence** [serial_no_and_batch_traceability.py L133–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L133-L146) `ReportData.split_by_production_entries`

**Tests cited** `TestSerialNoAndBatchTraceability.test_backward_trace_splits_qty_across_entries_that_made_a_batch`

---

<a id="e-stk-rpt-1-235"></a>

### E-STK-RPT-1-235 · Which Stock Entries count as production

`calculation` · trigger `called-by:split_by_production_entries` · applies to Serial No and Batch Traceability, Serial and Batch Bundle, Stock Entry · confidence high

Production entries of a value are Stock Entries of purpose Manufacture or Repack that have an uncancelled Inward Serial and Batch Bundle holding a submitted entry for that serial number (when Serial No is traced) or batch (otherwise). Each entry is listed once per value, ordered by the bundle posting date-time. With no values nothing is queried.

**Evidence** [serial_no_and_batch_traceability.py L148–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L148-L180) `ReportData.get_production_entries`

**Tests cited** `TestSerialNoAndBatchTraceability.test_backward_trace_uses_the_entry_that_produced_the_batch`

---

<a id="e-stk-rpt-1-236"></a>

### E-STK-RPT-1-236 · One node per item, source document and value

`calculation` · trigger `called-by:ReportData.get_data` · applies to Serial No and Batch Traceability · confidence high

Each source is enriched with quantity, warehouse and posting time from its bundle. Sources are keyed by item, source document and serial or batch number; the first one per key is kept and given an empty raw material list.

**Evidence** [serial_no_and_batch_traceability.py L182–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L182-L198) `ReportData.prepare_source_data`

**Tests cited** `TestSerialNoAndBatchTraceability.test_backward_trace_sums_every_output_row_of_the_batch`

---

<a id="e-stk-rpt-1-237"></a>

### E-STK-RPT-1-237 · Quantity of a value on its source document

`calculation` · trigger `called-by:prepare_source_data` · applies to Serial No and Batch Traceability, Serial and Batch Bundle · confidence high

A node takes its quantity, warehouse and posting date-time from the submitted entries of its batch number, or else its serial number, in uncancelled bundles of its source document. The quantity is the signed sum of all those entries; warehouse and posting time come from the first one returned, with no stated order. With no matching entry the node keeps what it had.

**Evidence** [serial_no_and_batch_traceability.py L200–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L200-L230) `ReportData.get_data_from_sabb`

**Tests cited** `TestSerialNoAndBatchTraceability.test_backward_trace_sums_every_output_row_of_the_batch`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-238"></a>

### E-STK-RPT-1-238 · Backward expansion of a production node

`calculation` · trigger `called-by:ReportData.get_data` · applies to Serial No and Batch Traceability, Stock Entry · confidence high

Expanding a production node, the report first replaces the node quantity with the quantity attributed to it by the caller, unless that is zero or not given. It gives the node an empty raw material list if it has none, marks its source document as being on the current backward path, attaches each material of that Stock Entry, and removes the mark afterwards, even if an error occurs.

**Evidence** [serial_no_and_batch_traceability.py L232–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L232-L246) `ReportData.set_backward_data`

**Tests cited** `TestSerialNoAndBatchTraceability.test_backward_trace_reaches_materials_of_an_intermediate_batch`, `TestSerialNoAndBatchTraceability.test_backward_trace_of_a_batch_repacked_into_itself`

---

<a id="e-stk-rpt-1-239"></a>

### E-STK-RPT-1-239 · Raw material attachment and finished good mapping

`calculation` · trigger `called-by:set_backward_data` · applies to Serial No and Batch Traceability, Serial and Batch Entry · confidence high

A consumed material mapped to a finished serial number (`fg_serial_no`) or finished batch (`fg_batch_no`) that differs from the node's own is skipped. A material that has a serial or batch number is traced further. Any other material becomes a leaf keyed by item and Stock Entry line, showing item code, item name, source warehouse and the attributed quantity (the bundle quantity if that is zero); the first leaf per key is kept.

**Evidence** [serial_no_and_batch_traceability.py L248–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L248-L270) `ReportData.add_backward_material`

**Tests cited** `TestSerialNoAndBatchTraceability.test_batch_raw_material_stays_with_every_finished_good`, `TestSerialNoAndBatchTraceability.test_raw_batches_show_their_own_consumed_qty`

---

<a id="e-stk-rpt-1-240"></a>

### E-STK-RPT-1-240 · Component quantity split across its sources

`calculation` · trigger `called-by:add_backward_material` · applies to Serial No and Batch Traceability · confidence high

A traced component's sources are built once per combination of item, consuming Stock Entry, line and serial or batch number. The consumed quantity is then split among them in proportion to the absolute quantity of each source, or equally when the total is 0, and each source is expanded with its share. No rounding is applied. If the same combination is met again, the existing sources are reused and the later share replaces the earlier quantity.

**Formula**

source quantity = consumed quantity * |produced by source| / total produced

**Evidence** [serial_no_and_batch_traceability.py L272–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L272-L283) `ReportData.set_backward_data_for_component`

**Tests cited** `TestSerialNoAndBatchTraceability.test_backward_trace_splits_qty_across_entries_that_made_a_batch`, `TestSerialNoAndBatchTraceability.test_backward_trace_reaches_materials_of_an_intermediate_batch`

---

<a id="e-stk-rpt-1-241"></a>

### E-STK-RPT-1-241 · Finding the sources of a component

`calculation` · trigger `called-by:set_backward_data_for_component` · applies to Serial No and Batch Traceability, Serial and Batch Bundle · confidence high

To find the sources of a component, the report looks up its number in the traced master; if it is not there, it takes the latest submitted Inward bundle entry of the number; if neither exists there is no source. The record is split into one source per production entry, excluding entries already on the current backward path. If nothing is left and the record's own source document is not on that path, the record itself is the source. Each source then takes quantity, warehouse and time from its bundle.

**Open questions**

- When tracing serial numbers, a batch component is looked up in the Serial No master and therefore falls back to its bundle history.

**Evidence** [serial_no_and_batch_traceability.py L285–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L285-L305) `ReportData.get_component_sources`

**Tests cited** `TestSerialNoAndBatchTraceability.test_backward_trace_of_a_batch_repacked_into_itself`

---

<a id="e-stk-rpt-1-242"></a>

### E-STK-RPT-1-242 · Materials consumed by a production entry

`report` · trigger `called-by:set_backward_data` · applies to Serial No and Batch Traceability, Stock Entry · confidence high

The materials of a node are the lines with a source warehouse (`s_warehouse` not null) of its Stock Entry, provided that entry is submitted and of purpose Manufacture or Repack. Each line is repeated once per submitted entry of its bundle, carrying that entry's batch, serial number, quantity and finished good mapping; a line without such entries appears once. Each result then gets its attributed quantity. A node whose source document is not such an entry has no materials.

**Evidence** [serial_no_and_batch_traceability.py L375–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L375-L416) `ReportData.get_materials`

---

<a id="e-stk-rpt-1-243"></a>

### E-STK-RPT-1-243 · Quantity of material attributed to the traced output

`calculation` · trigger `called-by:get_materials` · applies to Serial No and Batch Traceability, Stock Entry · confidence high

The quantity of a material attributed to a traced output is computed without rounding. A material with a serial number, or mapped to a finished serial number, counts its full absolute bundle quantity. A material mapped to a finished batch counts that quantity times traced quantity over the mapped finished batch quantity, or unscaled if either is 0. Otherwise the ratio is traced quantity over `fg_completed_qty` (1 when either is 0 or missing), applied to the absolute bundle quantity for a batched material and to the line quantity (`row_qty`) for others.

**Formula**

qty = consumed qty * traced qty / completed finished qty

**Evidence** [serial_no_and_batch_traceability.py L757–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L757-L771) `get_material_qty`

**Tests cited** `TestSerialNoAndBatchTraceability.test_backward_trace_scales_raw_qty_of_a_partly_used_batch`

---

<a id="e-stk-rpt-1-244"></a>

### E-STK-RPT-1-244 · Mapped finished batch quantity for a material

`calculation` · trigger `called-by:get_materials` · applies to Serial No and Batch Traceability · confidence high

For a material mapped to a finished batch but not a serial number, the denominator is the absolute quantity of that batch's mapped finished entries without serial numbers; otherwise 0.

**Evidence** [serial_no_and_batch_traceability.py L418–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L418-L426) `ReportData.get_mapped_fg_batch_qty`

---

<a id="e-stk-rpt-1-245"></a>

### E-STK-RPT-1-245 · Forward walk with cycle guard

`calculation` · trigger `called-by:ReportData.get_data` · applies to Serial No and Batch Traceability · confidence high

Walking forward from a serial or batch number, a number already on the current path is not walked again. The number is marked, each of its Outward movements is handled as a production use when its document is a Stock Entry and as a direct use otherwise, and the mark is removed afterwards.

**Evidence** [serial_no_and_batch_traceability.py L428–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L428-L440) `ReportData.set_forward_data`

**Tests cited** `TestSerialNoAndBatchTraceability.test_forward_trace_follows_the_finished_good_to_the_customer`

---

<a id="e-stk-rpt-1-246"></a>

### E-STK-RPT-1-246 · Direct outward use node

`report` · trigger `called-by:set_forward_data` · applies to Serial No and Batch Traceability · confidence high

A movement that is not on a Stock Entry becomes one unindented node keyed by item, document, serial number and batch. A later movement with the same key is ignored, so its quantity is not added.

**Evidence** [serial_no_and_batch_traceability.py L442–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L442-L446) `ReportData.add_direct_outward_entry`

---

<a id="e-stk-rpt-1-247"></a>

### E-STK-RPT-1-247 · Movements of a serial or batch number

`report` · trigger `called-by:set_forward_data` · applies to Serial No and Batch Traceability, Serial and Batch Bundle · confidence high

The movements of a serial or batch number are the submitted bundle entries, in uncancelled bundles of the requested transaction type (Outward when none is asked), whose serial number or batch equals the value, ordered by bundle posting date-time. Each carries document, item, warehouse, signed quantity and finished good mapping. No company or permission filter applies.

**Evidence** [serial_no_and_batch_traceability.py L448–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L448-L482) `ReportData.get_sabb_entries`

---

<a id="e-stk-rpt-1-248"></a>

### E-STK-RPT-1-248 · Forward step through manufacture or repack

`calculation` · trigger `called-by:set_forward_data` · applies to Serial No and Batch Traceability, Stock Entry · confidence high

Going forward, only Stock Entries of purpose Manufacture or Repack lead onward; other Stock Entries add nothing. The finished item line of the entry is taken, or, when the consumed movement is mapped to a finished serial number or batch and a matching finished entry exists, the line of that entry. One node is kept per finished item, entry and mapped value, with the consuming movement as its child; later consumptions reaching the same node are added as further children. If the node has a number, its onward movements are also traced as children of the node.

**Edge cases**

- An entry without a finished item line is ignored.

**Evidence** [serial_no_and_batch_traceability.py L484–509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L484-L509) `ReportData.process_manufacture_or_repack_entry`; [serial_no_and_batch_traceability.py L529–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L529-L540) `ReportData.process_manufacture_or_repack_entry`

**Tests cited** `TestSerialNoAndBatchTraceability.test_forward_trace_gives_customers_to_every_entry_making_the_batch`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-1-249"></a>

### E-STK-RPT-1-249 · Identity and quantity of the finished output node

`calculation` · trigger `called-by:process_manufacture_or_repack_entry` · applies to Serial No and Batch Traceability · confidence high

A new finished output node takes the serial number and batch of the finished bundle, each only when unique, the work order of the entry, the posting time of the consuming movement and the finished warehouse. For a mapped material it uses the mapped serial number and batch instead, and the sum of the absolute mapped finished quantities (the line quantity if that is 0). For an unmapped material of an entry where the same item has other mapped rows, the node gets no number and the line quantity less the mapped quantity on that line.

**Evidence** [serial_no_and_batch_traceability.py L509–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_and_batch_traceability/serial_no_and_batch_traceability.py#L509-L536) `ReportData.process_manufacture_or_repack_entry`

---
