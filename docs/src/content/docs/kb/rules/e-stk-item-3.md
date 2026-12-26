---
title: "E-STK-ITEM: rules 241 to 360"
description: "Rule catalogue for Items, item details lookup, prices, warehouses and stock settings, part 3 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 5 for [Items, item details lookup, prices, warehouses and stock settings](/kb/inventory/e-stk-item/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-item-241"></a>

### E-STK-ITEM-241 · Row tax-rate map by account head

`calculation` · trigger `api:erpnext.stock.get_item_details.get_item_tax_map` · applies to all transactions · confidence high

The map starts with account head to rate for every document tax row that was not itself added by an item tax template. If a template is given, each of its rows whose tax account belongs to the document company sets or overrides that account: the text N/A when the row is marked not applicable, else the template rate. The result is JSON text unless a mapping is requested. The public endpoint requires select permission on a supplied template; the internal function does not. The item-details call builds it from the document, or the context when there is no document, using the selected template or else the context template.

**Conditions**

- skip document tax rows flagged set_by_item_tax_template
- template rows only for accounts of the document company

**Refused when**

- No select permission on the requested template: permission refusal.

**Edge cases**

- Template rows of other companies are ignored without warning.

**Porting notes**

- N/A is a sentinel stored in a numeric map; a port should model not-applicable explicitly.

**Evidence** [get_item_details.py L1107–1111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1107-L1111) `get_item_tax_map`; [get_item_details.py L1114–1129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1114-L1129) `_get_item_tax_map`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`; [get_item_details.py L156–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L156-L160) `_get_item_details`

---

<a id="e-stk-item-242"></a>

### E-STK-ITEM-242 · Deferred revenue or expense service period

`calculation` · trigger `api:erpnext.stock.get_item_details.calculate_service_end_date` · applies to all transactions · confidence high

The context is pre-processed and the item code must be text. A Sales Invoice (parent type, else doctype) uses the revenue flag, month count and account; every other document uses the expense ones. The service start is the given start date or else the transaction date; the end is start plus the item's month count, less one day when the count is positive so that the end is inclusive. The result carries both dates, the chosen side's flag and its deferral account. The account is looked up only when the item has either deferral flag, taking item default, group default, brand default, context and then the company field named default_ plus the account field name. The client calls this when a row's service start date changes and takes only the end date. The call itself checks no permission.

**Conditions**

- parent type or doctype equals Sales Invoice for the revenue side
- account only if enable_deferred_revenue or enable_deferred_expense

**Refused when**

- Non-text item code: refused as an invalid item code.

**Edge cases**

- With zero months the end date equals the start date.
- With neither a start date nor a transaction date the date arithmetic starts from the current time.
- Because either flag enables the account lookup, a chosen side whose flag is off can still receive an account.

**Formula**

service_end_date = start + months, minus 1 day if months &gt; 0

**Evidence** [get_item_details.py L1134–1161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1134-L1161) `calculate_service_end_date`; [get_item_details.py L1225–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1225-L1235) `get_default_deferred_account`; [transaction.js L1968–1981](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1968-L1981) `TransactionController.service_start_date`; [data.py L297–298](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L297-L298) `add_to_date`

---

<a id="e-stk-item-243"></a>

### E-STK-ITEM-243 · Income, provisional and discount account chains

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

Each account is the first non-empty value of the item default, item group default, brand default and then the context. Income uses income_account throughout. The provisional expense account uses default_provisional_account on all four. The discount account uses default_discount_account on the three masters and discount_account on the context.

**Conditions**

- first truthy value wins

**Edge cases**

- A context value supplied by the client is used only when no master sets one.

**Evidence** [get_item_details.py L1164–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1164-L1170) `get_default_income_account`; [get_item_details.py L1207–1213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1207-L1213) `get_provisional_account`; [get_item_details.py L1216–1222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1216-L1222) `get_default_discount_account`

---

<a id="e-stk-item-244"></a>

### E-STK-ITEM-244 · Item-wise inventory account

`defaulting` · trigger `called-by:get_default_inventory_account` · applies to all transactions · confidence high

No inventory account is returned unless Company enable_item_wise_inventory_account is on. When on, the order is the context inventory account, then default_inventory_account of item, item group and brand.

**Conditions**

- the company switch is on

**Settings**

- Company enable_item_wise_inventory_account

**Edge cases**

- No caller of this helper was found in the searched applications; row defaulting does not use it.

**Evidence** [get_item_details.py L1173–1182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1173-L1182) `get_default_inventory_account`

---

<a id="e-stk-item-245"></a>

### E-STK-ITEM-245 · Expense account chain and cost of goods on sales

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

On Sales Invoice and Delivery Note the default_cogs_account of item, item group and brand is tried, then the company default_expense_account, and a value found there is final. Otherwise, or if those are all empty, expense_account of item, item group, brand and then the context is used. Subcontracting receipt supplied items use the same chain, passing the company default expense account as the context value.

**Conditions**

- the cost of goods branch applies to Sales Invoice and Delivery Note only

**Settings**

- Company default_expense_account

**Edge cases**

- On those two documents the company default outranks an item-level expense_account when no cost of goods account is set on the masters.

**Evidence** [get_item_details.py L1185–1204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1185-L1204) `get_default_expense_account`; [subcontracting_receipt.py L500–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L500-L513) `SubcontractingReceipt.set_supplied_items_expense_account`

---

<a id="e-stk-item-246"></a>

### E-STK-ITEM-246 · Cost center priority

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

The company is the explicit argument or the context's. The project's cost center comes first. Otherwise, if item, group and brand default maps are all non-empty, the selling cost center (context with a customer) or buying cost center (without) is taken from item, group, brand in that order. If any of the three maps is empty or missing and there is an item code and company, the three are read afresh in turn and the first that has a selling or buying cost center is returned at once: selling for a customer, else buying for a supplier, else selling then buying. If still empty the context cost_center is used; a cost center of another company yields nothing; an empty result falls back to the company cost_center. Subcontracting, stock entry and asset capitalization call the same function.

**Conditions**

- project cost center first
- all-three branch versus reread branch depends on whether each map is non-empty

**Steps**

1. project
2. item, group, brand
3. context
4. company check
5. company default

**Settings**

- Company cost_center
- Project cost_center

**Edge cases**

- The reread branch returns immediately and skips the check that the cost center belongs to the company.
- In the all-maps branch a company mismatch returns no cost center, without falling back to the company default.
- The brand or group map is often empty, so the reread branch is common.

**Evidence** [get_item_details.py L1239–1285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1239-L1285) `get_default_cost_center`; [subcontracting_receipt.py L473–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L473-L481) `SubcontractingReceipt.set_supplied_items_cost_center`

---

<a id="e-stk-item-247"></a>

### E-STK-ITEM-247 · Price list lookup sequence on a row

`defaulting` · trigger `called-by:get_price_list_rate` · applies to all transactions · confidence high

Pricing runs when the parent doctype has a currency field or the context has a currency; otherwise nothing is priced. If the context lacks the price list currency, the list currency and exchange rate are fetched. The transaction exchange rate is validated when the doctype has the field. An unset price_list_uom_dependant is filled from the Price List's price_not_uom_dependent flag (the name is inverted in meaning). The item's price is looked up, then the template's for a variant with none. The automatic price writer runs when no price was found, or whenever Stock Settings update_existing_price_list_rate is on. With no price the result is returned without price fields.

**Conditions**

- currency field on the doctype or currency in the context
- template price only when the item price is empty and the item has variant_of

**Steps**

1. fetch list currency
2. validate exchange rate
3. look up item then template price
4. maintain Item Price ([E-STK-ITEM-249](/kb/rules/e-stk-item-3/#e-stk-item-249))
5. stop if no price

**Settings**

- Stock Settings update_existing_price_list_rate
- Price List price_not_uom_dependent

**Edge cases**

- A found price of zero counts as found.
- The writer is given the row's item code even when the price came from the template.
- Also called by pricing rules, packed items, Sales Order to purchase mapping and BOM costing.

**Evidence** [get_item_details.py L1292–1321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1292-L1321) `get_price_list_rate`; [get_item_details.py L1347–1352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1347-L1352) `get_item_or_template_rate`; [packed_item.py L759–759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L759-L759) `update_packed_item_price_data`

---

<a id="e-stk-item-248"></a>

### E-STK-ITEM-248 · Converting a list price and last-purchase fallback

`calculation` · trigger `called-by:get_price_list_rate` · applies to all transactions · confidence high

For a found price, the list exchange rate is fetched if still missing and not already looked up, and validated when the doctype has a currency field. The row price list rate is the found price times the list exchange rate divided by the transaction exchange rate, without rounding here. If Buying Settings disable_last_purchase_rate is on, processing stops. Otherwise, for a buying transaction from a non-internal supplier where the converted price is zero, the latest purchase details of the item (excluding this document, in this currency and unit factor) overwrite the row's price fields, and has_last_purchase_discount records whether a discount came with them.

**Conditions**

- last purchase fallback: not is_internal_supplier, converted price is zero, transaction type buying, setting off

**Settings**

- Buying Settings disable_last_purchase_rate

**Edge cases**

- An item with no purchase history leaves the zero price.
- The fallback applies only when a list price row was found and is zero, not when none was found.
- A zero transaction exchange rate on a doctype without a currency field is not guarded and would divide by zero.

**Formula**

price_list_rate = found price x plc_conversion_rate / conversion_rate

**Evidence** [get_item_details.py L1323–1344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1323-L1344) `get_price_list_rate`

---

<a id="e-stk-item-249"></a>

### E-STK-ITEM-249 · When an Item Price may be written from a transaction

`state` · trigger `called-by:insert_item_price` · applies to all transactions · confidence high

Nothing is written without a price list and a non-zero transaction rate, or for an internal supplier or internal customer. The price list currency must equal the transaction currency, Stock Settings auto_insert_price_list_rate_if_missing must be on, and the user must have write permission on Item Price; otherwise it silently does nothing. Candidates match item, price list, currency and stock unit, with customer, supplier and batch each blank or equal to the context; they are ordered by customer, supplier and batch descending, blank start dates last, then start date and creation descending. The candidate is the first valid on the transaction date (posting date, else transaction date, else posting time, else today), or the first of all if none is valid.

**Conditions**

- price_list and rate present
- not internal party
- currency match
- auto insert setting on
- Item Price write permission

**Steps**

1. find candidates
2. choose the first one valid on the date, else the first

**Settings**

- Stock Settings auto_insert_price_list_rate_if_missing

**Edge cases**

- The auto-insert setting also gates updates of existing prices.

**Evidence** [get_item_details.py L1355–1376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1355-L1376) `get_item_prices_to_auto_update`; [get_item_details.py L1379–1407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1379-L1407) `insert_item_price`

**Tests cited** `TestStockSettings.test_auto_price_update_keeps_other_customer_price`

---

<a id="e-stk-item-250"></a>

### E-STK-ITEM-250 · Updating or superseding an existing Item Price

`state` · trigger `called-by:get_price_list_rate` · applies to all transactions · confidence high

With a candidate found, nothing happens unless Stock Settings update_existing_price_list_rate is on. The new value is the row price list rate when update_price_list_based_on is Price List Rate, else the row rate, divided by the conversion factor when there is one. A zero or unchanged value is ignored. If the candidate is valid on the transaction date, only its price_list_rate is written directly to the database, bypassing Item Price validation. Otherwise a new Item Price is inserted for the item, price list, currency and stock unit, valid from the transaction date, with no customer, supplier or batch. The user is notified in both cases.

**Conditions**

- update_existing_price_list_rate on
- new value non-zero and different
- candidate valid on the date: update, else insert

**Settings**

- Stock Settings update_existing_price_list_rate
- Stock Settings update_price_list_based_on

**Edge cases**

- A candidate specific to a party or batch that has expired is replaced by a general price.
- Comparison is exact, without rounding.
- A validation failure of the inserted price (for example a duplicate) surfaces from the item-details call.

**Porting notes**

- Writing a master record while merely fetching row defaults is a side effect a port may want to defer to submit.

**Formula**

stored value = selected row value / conversion_factor

**Evidence** [get_item_details.py L1409–1448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1409-L1448) `insert_item_price`; [get_item_details.py L1475–1476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1475-L1476) `_get_stock_uom_rate`

**Tests cited** `TestStockSettings.test_auto_price_update_keeps_other_customer_price`

---

<a id="e-stk-item-251"></a>

### E-STK-ITEM-251 · Creating a missing Item Price

`state` · trigger `called-by:get_price_list_rate` · applies to all transactions · confidence high

When no candidate exists, a new Item Price is inserted for the row's item, price list, currency and stock unit, valid from the transaction date, without party or batch, and the user is notified. The value is the row price list rate if non-zero and update_price_list_based_on is Price List Rate, else the row rate, divided by the conversion factor when there is one. Unlike updates there is no zero check and update_existing_price_list_rate is not required.

**Conditions**

- no candidate
- all write conditions of [E-STK-ITEM-249](/kb/rules/e-stk-item-3/#e-stk-item-249)

**Settings**

- Stock Settings update_price_list_based_on

**Edge cases**

- Even for a buying transaction with a supplier the new price is general.

**Formula**

stored value = selected row value / conversion_factor

**Evidence** [get_item_details.py L1449–1472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1449-L1472) `insert_item_price`; [get_item_details.py L1409–1409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1409-L1409) `insert_item_price`; [get_item_details.py L1475–1476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1475-L1476) `_get_stock_uom_rate`; [get_item_details.py L1411–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1411-L1413) `insert_item_price`

---

<a id="e-stk-item-252"></a>

### E-STK-ITEM-252 · Eligibility and order of Item Price rows

`calculation` · trigger `called-by:_get_item_price_query` · applies to all transactions · confidence high

Candidate prices match the item codes and price list. With unit matching, the price unit is blank or the requested unit. When a batch is forced the price batch must equal it, otherwise it is blank or the requested one. Unless parties are ignored: with a customer, rows of that customer or with no party; else with a supplier, rows of that supplier or with no party; else only rows with no party. With a transaction date the row's validity must include it, open ends counting as 2000-01-01 and 2500-12-31. Priority is: the party's own price first, then batch, then latest valid_from, then unit, all descending.

**Conditions**

- date filter only when a transaction date is given
- customer takes precedence over supplier for filtering and ordering

**Steps**

1. filter by item and list
2. unit, batch, party and date filters
3. order by party, batch, valid_from, uom

**Edge cases**

- Without a transaction date expired and future prices are eligible.
- A party-specific price beats a newer general one.
- Currency is not filtered by this query.

**Porting notes**

- valid_from is ordered descending without null handling; databases differ on where blank dates sort, so a port should put blank dates last explicitly.

**Evidence** [get_item_details.py L1535–1572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1535-L1572) `_get_item_price_query`; [get_item_details.py L1575–1585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1575-L1585) `_order_item_prices`

**Tests cited** `TestItemPrice.test_prices_at_date`, `TestItemPrice.test_prices_at_invalid_date`, `TestItemPrice.test_prices_outside_of_date`, `TestItemPrice.test_customer_price_wins_over_newer_general_price`, `TestItemPrice.test_supplier_price_wins_over_newer_general_price`, `TestItemPrice.test_batch_price_wins_over_newer_general_price`

---

<a id="e-stk-item-253"></a>

### E-STK-ITEM-253 · Single and bulk price lookups

`calculation` · trigger `called-by:get_item_price` · applies to all transactions · confidence high

The single lookup returns name, price, unit, packing unit, customer and supplier of the matching rows in priority order, one row by default and all when the limit is empty. The bulk lookup returns an empty map for no item codes; otherwise it ignores the requested unit, keeps only prices with a blank unit or the item's stock unit, ranks them per item by the same priority and returns for each item the top row's name, price and packing unit. Party, batch and date filters still apply. The customer-wise item price report uses the single lookup and blanket order pricing the bulk one.

**Conditions**

- bulk: item_codes non-empty
- bulk: price unit blank or equal to the item stock_uom

**Edge cases**

- Items without an eligible price are absent from the bulk map.
- Neither lookup checks permissions.

**Evidence** [get_item_details.py L1479–1496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1479-L1496) `get_item_price`; [get_item_details.py L1499–1532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1499-L1532) `get_item_prices_for_stock_uom`; [blanket_order_pricing.py L145–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L145-L145) `get_price_list_rates`

---

<a id="e-stk-item-254"></a>

### E-STK-ITEM-254 · Batch-specific price

`calculation` · trigger `api:erpnext.stock.get_item_details.get_batch_based_item_price` · applies to all transactions · confidence high

The public call parses the pricing context, validates it (transaction doctype, permission, parties and price lists) and looks for a price whose batch equals the context batch, with the normal party filter and then, if nothing matched, ignoring parties. The first match's price is returned only when its unit equals the requested unit exactly and the first item in the context is not a free item; otherwise 0.0. The price is returned as stored, with no exchange or unit conversion.

**Conditions**

- price unit equals the requested uom
- first context item not is_free_item

**Edge cases**

- A blank-unit price is never returned because its unit differs from the requested one.
- Omitted items are treated as one non-free item; an empty list would fail.

**Evidence** [get_item_details.py L1589–1592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1589-L1592) `get_batch_based_item_price`; [get_item_details.py L1595–1607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1595-L1607) `_get_batch_based_item_price`; [transaction.js L2196–2196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2196-L2196) `TransactionController.batch_no`

**Tests cited** `TestItemPrice.test_batch_price_wins_over_newer_general_price`

---

<a id="e-stk-item-255"></a>

### E-STK-ITEM-255 · Price selection with packing units and party priority

`calculation` · trigger `called-by:get_item_or_template_rate` · applies to all transactions · confidence high

All eligible prices for the item, price list, parties, unit, date and batch are fetched in priority order. If there are any and the requested quantity is non-zero, the first price with no packing unit, or whose packing unit divides the quantity exactly, is taken. If that choice is not party-specific (or nothing fits), and there is a party and the row unit differs from the stock unit, the stock-unit prices are fetched and tried against the rounded stock quantity; a fitting party-specific one replaces the choice. Candidates with a zero or missing quantity select nothing. When candidates exist but none is selected, no price is returned and no further fallback is tried.

**Conditions**

- rows found and quantity non-zero
- stock-unit override needs customer or supplier and uom different from stock_uom
- the override applies only if the fitted price carries a party

**Steps**

1. query prices
2. fit packing unit
3. try the party's stock-unit price
4. convert to the row unit ([E-STK-ITEM-257](/kb/rules/e-stk-item-3/#e-stk-item-257))

**Edge cases**

- A price list price can be ignored entirely because the quantity is not a multiple of its packing unit.
- Material Request calls this when its buying price list changes.

**Formula**

stock_qty = round(qty x conversion_factor, stock quantity precision)

**Evidence** [get_item_details.py L1620–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1620-L1638) `get_price_list_rate_for`; [get_item_details.py L1661–1669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1661-L1669) `get_party_price_in_stock_uom`; [get_item_details.py L1687–1688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1687-L1688) `is_party_price`; [get_item_details.py L1691–1699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1691-L1699) `get_prices_fitting_packing_unit`; [material_request.py L255–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L255-L274) `MaterialRequest.update_item_rates`

**Tests cited** `TestItemPrice.test_price_in_a_qty`, `TestItemPrice.test_price_with_no_qty`, `TestItemPrice.test_price_falls_back_when_packing_unit_does_not_fit`

---

<a id="e-stk-item-256"></a>

### E-STK-ITEM-256 · Precision used to round stock quantity for packing

`calculation` · trigger `called-by:get_party_price_in_stock_uom` · applies to all transactions · confidence high

The context doctype is taken as is when it is a child table, else with Item appended. If that doctype exists and has a stock_qty field, its precision is used; otherwise (or without a doctype) the precision of Item Price packing_unit is used.

**Conditions**

- doctype set, existing and having stock_qty

**Edge cases**

- Price list re-application passes the row doctype, item details the parent doctype; both resolve to the child table.

**Evidence** [get_item_details.py L1672–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1672-L1684) `get_stock_qty_precision`

---

<a id="e-stk-item-257"></a>

### E-STK-ITEM-257 · Price fallbacks and unit conversion

`calculation` · trigger `called-by:get_item_or_template_rate` · applies to all transactions · confidence high

Only when the first query returns no rows: if the context asks to ignore parties the query is repeated ignoring them; if still empty and the row unit differs from the stock unit, the stock unit is queried with the same party choice. These fallbacks take the first row without a packing or quantity check. A selected price whose unit equals the row unit is returned as stored. Otherwise, when price_list_uom_dependant (which holds price_not_uom_dependent) is off, it is multiplied by the row conversion factor, defaulting to 1 only when the factor key is absent; when on, it is returned unchanged.

**Conditions**

- fallbacks only when no rows at all
- multiply only if the unit differs and price_list_uom_dependant is falsy

**Edge cases**

- A price with a blank unit is treated as per stock unit and multiplied.
- A conversion factor present but empty gives a price of zero.

**Formula**

rate = selected price x conversion_factor

**Evidence** [get_item_details.py L1632–1658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1632-L1658) `get_price_list_rate_for`; [get_item_details.py L1306–1310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1306-L1310) `get_price_list_rate`

---

<a id="e-stk-item-258"></a>

### E-STK-ITEM-258 · Stand-alone packing multiple check

`validation` · trigger `called-by:check_packing_list` · applies to all transactions · confidence high

The packing unit of the named Item Price is read (cached). The check fails only when there is a packing unit and the desired quantity is not an exact multiple of it; zero quantity passes. It returns a flag and raises nothing; the item code argument is not used.

**Conditions**

- packing_unit is set

**Edge cases**

- No caller was found in the searched applications; price selection uses its own fitting logic.

**Formula**

ok = desired_qty modulo packing_unit == 0

**Evidence** [get_item_details.py L1702–1718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1702-L1718) `check_packing_list`

---

<a id="e-stk-item-259"></a>

### E-STK-ITEM-259 · Transaction exchange rate on a priced row

`calculation` · trigger `called-by:get_price_list_rate` · applies to all transactions · confidence high

A missing conversion rate becomes 1.0 when the document currency is the company currency. Unless ignore_conversion_rate is set, a rate exactly equal to 1 with a foreign currency is replaced by the dated exchange rate to company currency, using the selling side for sales document types (parent type first, else doctype) and the buying side otherwise, and remaining 1.0 when no rate is found. A still empty or zero rate is refused. The rate is then rounded to the conversion_rate field precision.

**Conditions**

- lookup only if not ignore_conversion_rate, rate == 1 and currency differs from company currency

**Settings**

- ignore_conversion_rate on the context

**Refused when**

- Zero or missing conversion rate: the user is told the field is mandatory and that a Currency Exchange record may be missing for that currency pair.

**Edge cases**

- A foreign-currency rate of 1 with no exchange record passes silently.
- A missing rate for a foreign currency is not looked up (it is not equal to 1) and is refused.

**Evidence** [get_item_details.py L1721–1744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1721-L1744) `validate_conversion_rate`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`; [accounts_controller.py L3962–3972](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3962-L3972) `validate_conversion_rate`

---

<a id="e-stk-item-260"></a>

### E-STK-ITEM-260 · Price list currency and exchange rate required

`validation` · trigger `called-by:get_price_list_rate` · applies to all transactions · confidence high

A missing price list currency is refused. The price list exchange rate must be non-zero for the company, else the request is refused; it is rounded to the field precision only when the doctype has plc_conversion_rate.

**Conditions**

- only for doctypes with a currency field, after a price was found

**Refused when**

- Missing price list currency: the user is told it is not selected.
- Zero or missing price list exchange rate: the user is told it is mandatory and a Currency Exchange record may be missing.

**Evidence** [get_item_details.py L1747–1764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1747-L1764) `validate_price_list_conversion_rate`; [get_item_details.py L1327–1328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1327-L1328) `get_price_list_rate`; [accounts_controller.py L3962–3972](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3962-L3972) `validate_conversion_rate`

---

<a id="e-stk-item-261"></a>

### E-STK-ITEM-261 · Customer and supplier item references

`defaulting` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

On a selling transaction with a customer, the customer item code is first cleared; a quotation addressed to something other than a Customer stops there. Otherwise the first item customer row for that customer gives the code; failing that, the first row for the customer's group is used only if it names no customer. On a buying transaction with a supplier, the supplier part number is that of the first matching item supplier row, else empty.

**Conditions**

- transaction_type selling with customer, or buying with supplier
- quotation_to empty or Customer

**Edge cases**

- If the first customer-group row also names a customer, later group rows are not considered.

**Evidence** [get_item_details.py L1767–1786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1767-L1786) `get_party_item_code`; [get_item_details.py L162–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L162-L162) `_get_item_details`

---

<a id="e-stk-item-262"></a>

### E-STK-ITEM-262 · Tax withholding category on invoice rows

`defaulting` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

Only on Sales Invoice and Purchase Invoice. The item's sales_tax_withholding_category (selling) or purchase_tax_withholding_category (otherwise) wins; else the supplier's tax_withholding_category when buying, or the customer's when selling. The row field is written even when nothing is found.

**Conditions**

- doctype is Sales Invoice or Purchase Invoice

**Evidence** [get_item_details.py L1789–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1789-L1812) `get_tax_withholding_category`; [get_item_details.py L164–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L164-L165) `_get_item_details`

---

<a id="e-stk-item-263"></a>

### E-STK-ITEM-263 · Point of sale profile overrides on rows

`defaulting` · trigger `called-by:_get_item_details` · applies to all transactions, POS Invoice, Sales Invoice · confidence high

The item-details call applies these when there is a customer and is_pos is set, forcing overrides. A profile is fetched only when neither the request-wide cached profile nor a passed one exists; it is then cached for the request. From the local profile, income account, cost center, warehouse and expense account are copied when set and either the row value is empty or overrides are forced; with a warehouse the actual quantity over it and its child warehouses is returned too. If a cached profile exists but none was passed, nothing is returned. The invoice POS setup passes its profile explicitly and, when validating, fills only empty row fields.

**Conditions**

- customer set and is_pos truthy
- profile value non-empty
- row value empty or update_data

**Edge cases**

- A second row in the same request that passes no profile gets no overrides.
- The forced expense account replaces a fixed asset account chosen earlier.

**Evidence** [get_item_details.py L1819–1835](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1819-L1835) `get_pos_profile_item_details_`; [get_item_details.py L195–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L195-L196) `_get_item_details`; [sales_invoice.py L1188–1195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1188-L1195) `SalesInvoice.set_pos_fields`

---

<a id="e-stk-item-264"></a>

### E-STK-ITEM-264 · Finding the POS profile

`permission` · trigger `api:erpnext.stock.get_item_details.get_pos_profile` · applies to POS Invoice, Sales Invoice · confidence high

A named profile requires read permission on it and is returned from cache. Otherwise only profiles the session user may list are considered, and none means no result. The first profile marking the given (or session) user as default is returned, limited to the company if given; disabled profiles are not excluded here. If there is none and a company is given, the first enabled permitted profile of that company is returned, whoever it is assigned to. POS Invoice setup refuses to continue without a profile; Sales Invoice setup just stops.

**Conditions**

- fallback only when a company is given

**Refused when**

- No read permission on the named profile: permission refusal.
- POS Invoice with no profile: the user is told none was found and to create one.

**Edge cases**

- No ordering is specified, so the choice among several matches is undefined.

**Evidence** [get_item_details.py L1839–1879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1839-L1879) `get_pos_profile`; [pos_invoice.py L700–704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L700-L704) `POSInvoice.set_pos_fields`; [sales_invoice.py L1126–1130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1126-L1130) `SalesInvoice.set_pos_fields`

---

<a id="e-stk-item-265"></a>

### E-STK-ITEM-265 · Unit conversion factor of an item

`calculation` · trigger `api:erpnext.stock.get_item_details.get_conversion_factor` · applies to all transactions · confidence high

Without an item code or item, or when the unit is the stock unit, the factor is 1.0. Otherwise the item's and (for a variant) the template's unit rows are searched for the unit, only on records with the same stock unit, the item's own row first. If none, the global unit conversion is used ([E-STK-ITEM-103](/kb/rules/e-stk-item-1/#e-stk-item-103) and [E-STK-ITEM-104](/kb/rules/e-stk-item-1/#e-stk-item-104)). In strict mode a missing factor is refused for a stock item; in every other missing case 1.0 is returned. No permission is checked.

**Conditions**

- strict mode: throw_if_missing and is_stock_item

**Steps**

1. item and template rows
2. global conversion
3. strict check

**Refused when**

- Strict mode, stock item without a factor: the user is told the unit has no conversion factor in the item.

**Edge cases**

- A template with a different stock unit is skipped.

**Evidence** [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`

**Tests cited** `TestItem.test_item_uom_conversion_factor_overrides_global_factor`, `TestItem.test_variant_default_uom_can_use_template_conversion`

---

<a id="e-stk-item-266"></a>

### E-STK-ITEM-266 · Projected quantity of one bin

`permission` · trigger `api:erpnext.stock.get_item_details.get_projected_qty` · applies to all transactions · confidence high

Requires read permission on the item record and user permission for the warehouse, then returns the projected_qty of the Bin for that item and warehouse; with no Bin the value is empty, not zero.

**Refused when**

- No item read permission: permission refusal.
- Warehouse outside the user's permissions (or empty or unknown): refusal.

**Evidence** [get_item_details.py L1919–1929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1919-L1929) `get_projected_qty`

---

<a id="e-stk-item-267"></a>

### E-STK-ITEM-267 · Bin quantities shown on a row

`calculation` · trigger `api:erpnext.stock.get_item_details.get_bin_details` · applies to all transactions · confidence high

The public call requires select permission on Item and, for a supplied warehouse, user permission on it. It sums projected, actual and reserved quantity of the item's bins in the warehouse, or in the warehouse and all descendants when asked (descendants are not permission-checked), giving zeros without a warehouse. With a company, company_total_stock is added: the actual quantity over all bins in that company's warehouses, which is empty rather than zero if there are none. Pick List uses the same company total.

**Conditions**

- warehouse given for bin sums
- company given for the company total

**Steps**

1. sum bins
2. add the company total

**Refused when**

- No select permission on Item: permission refusal.
- Warehouse outside the user's permissions: refusal.

**Edge cases**

- Reserved, ordered and other components beyond these three are not returned.

**Evidence** [get_item_details.py L1933–1941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1933-L1941) `get_bin_details`; [get_item_details.py L1944–1971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1944-L1971) `_get_bin_details`; [get_item_details.py L1974–1984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1974-L1984) `get_company_total_stock`; [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`; [pick_list.py L2318–2318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2318-L2318) `get_item_details`

---

<a id="e-stk-item-268"></a>

### E-STK-ITEM-268 · Available quantity of one batch in a warehouse

`calculation` · trigger `api:erpnext.stock.get_item_details.get_batch_qty` · applies to all transactions · confidence high

The warehouse user permission is required even without a batch. Without a batch nothing is returned. With one, actual_batch_qty is the batch's balance in the warehouse (the item code argument is ignored), and Batch select permission is required. The balance sums non-cancelled ledger bundle entries, excluding disabled and expired batches, subtracting POS invoice and stock reservation quantities, and dropping results that are not positive at ledger quantity precision.

**Conditions**

- batch_no non-empty

**Steps**

1. check warehouse permission
2. check Batch select permission
3. sum available quantity

**Settings**

- Stock Settings pick_serial_and_batch_based_on (ordering only)

**Refused when**

- Warehouse outside the user's permissions: refusal.
- No select permission on Batch: permission refusal.

**Edge cases**

- An expired or disabled batch shows zero although it may physically hold stock.

**Evidence** [get_item_details.py L1988–1993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1988-L1993) `get_batch_qty`; [batch.py L293–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L293-L314) `get_batch_qty`; [serial_and_batch_bundle.py L3829–3844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3829-L3844) `get_batch_qty_for_stock`; [serial_and_batch_bundle.py L3863–3872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3863-L3872) `get_auto_batch_nos`; [serial_and_batch_bundle.py L3904–3906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3904-L3906) `get_auto_batch_nos`; [serial_and_batch_bundle.py L4055–4065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4055-L4065) `get_available_batches`

---

<a id="e-stk-item-269"></a>

### E-STK-ITEM-269 · Re-applying a price list to all rows

`state` · trigger `api:erpnext.stock.get_item_details.apply_price_list` · applies to all transactions · confidence high

The public call validates the pricing context first; server documents call the inner function directly. The context is pre-processed, list currency and exchange rate are resolved ([E-STK-ITEM-271](/kb/rules/e-stk-item-3/#e-stk-item-271)) and merged, and each item row is priced on a copy of the context overlaid with the row, keeping the context's transaction type. Normally the result is the currency values plus the non-empty row results. In document mode the list currency (as a one-element tuple) and list rate are set on the context, and each row is updated, by position, only for keys it already has, never name or doctype. Server documents trigger this when recalculating a row for a conversion factor change, but not for Material Request and not while a re-application is already running. That server call passes the context under a keyword the inner function does not accept (see [E-STK-ITEM-521](/kb/rules/e-stk-item-5/#e-stk-item-521)).

**Conditions**

- public call: validate_pricing_context passes
- document mode: only existing keys other than name and doctype

**Steps**

1. validate
2. pre-process
3. resolve list currency
4. price rows
5. return or write back

**Edge cases**

- A row result can be empty, in which case that row is left as it was.
- The context handed in is copied, so currency values set in document mode live on the returned copy while row dictionaries are shared.

**Evidence** [get_item_details.py L1996–2000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1996-L2000) `apply_price_list`; [get_item_details.py L2004–2060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2004-L2060) `_apply_price_list`; [transaction_base.py L698–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L698-L746) `TransactionBase._apply_price_list`; [__init__.py L187–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L187-L193) `normalize_ctx_input`; [transaction_base.py L649–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L649-L655) `TransactionBase.conversion_factor`

---

<a id="e-stk-item-270"></a>

### E-STK-ITEM-270 · Reprice one row when a price list is applied

`calculation` · trigger `called-by:_apply_price_list` · applies to all transactions · confidence high

For each row, the price list application routine loads the cached Item of the row's `item_code`, sets the conversion factor to the row's supplied `conversion_factor` read as a number or, when that is zero or missing, to the factor returned by `get_conversion_factor` for the item and unit (1 by default; see [E-STK-ITEM-265](/kb/rules/e-stk-item-3/#e-stk-item-265)), and sets `stock_qty` to quantity times factor without rounding. It then takes one of three paths: a row locked to a source document gets the source pricing; a row with a price list but no price list exchange rate (`plc_conversion_rate` zero or missing) gets no list price; every other row gets the list price lookup of `get_price_list_rate`. Pricing rules are then added to every row that was not locked and did not leave early.

**Conditions**

- A locked row is one for which `get_rate_locked_source_row` returns a saved source row (see [E-STK-ITEM-212](/kb/rules/e-stk-item-2/#e-stk-item-212) and [E-STK-ITEM-213](/kb/rules/e-stk-item-2/#e-stk-item-213)).
- The exchange rate branch applies only when `price_list` is populated and `plc_conversion_rate` is falsy.
- Pricing rules run only when there is no locked source row.

**Steps**

1. Load the Item and resolve the conversion factor and stock quantity.
2. For a locked row, start an empty result and copy `price_list_rate`, `rate`, discount and margin fields from the source row ([E-STK-ITEM-214](/kb/rules/e-stk-item-2/#e-stk-item-214)); apply no pricing rule.
3. Otherwise, with a price list and no exchange rate, look for an Item Price of the item and then, only when none is found, of its template (`variant_of`). If a price is found, even a price of zero, return nothing for the row so it stays unchanged and the user can be asked for the rate; if none is found, start an empty result.
4. Otherwise fetch the list price ([E-STK-ITEM-247](/kb/rules/e-stk-item-3/#e-stk-item-247) and [E-STK-ITEM-248](/kb/rules/e-stk-item-3/#e-stk-item-248)).
5. For unlocked rows that are still being processed, overlay the pricing rule result ([E-STK-ITEM-500](/kb/rules/e-stk-item-5/#e-stk-item-500) to [E-STK-ITEM-505](/kb/rules/e-stk-item-5/#e-stk-item-505)).

**Edge cases**

- A missing quantity gives a stock quantity of 0.
- The list price lookup returns no `price_list_rate` key when neither the item nor its template has a price, so the caller leaves that value alone unless a pricing rule sets it.
- The list price lookup can also insert or update an Item Price as a side effect ([E-STK-ITEM-247](/kb/rules/e-stk-item-3/#e-stk-item-247)).

**Formula**

stock quantity = number(row quantity) x number(conversion factor), unrounded

**Evidence** [get_item_details.py L2063–2086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2063-L2086) `apply_price_list_on_item`; [get_item_details.py L1347–1352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1347-L1352) `get_item_or_template_rate`; [get_item_details.py L293–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L293-L303) `lock_source_rate`; [get_item_details.py L1883–1888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1888) `get_conversion_factor`; [get_item_details.py L1915–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1915-L1915) `get_conversion_factor`

**Tests cited** `TestGetItemDetail.test_apply_price_list_returns_currency_when_exchange_rate_is_missing`, `TestGetItemDetail.test_apply_price_list_keeps_source_rate_when_maintain_same_rate`

---

<a id="e-stk-item-271"></a>

### E-STK-ITEM-271 · Price list currency, unit independence and exchange rate

`defaulting` · trigger `called-by:_apply_price_list and get_price_list_rate` · applies to all transactions · confidence high

When pricing needs the price list's currency data, nothing is returned if the context names no price list. Otherwise the Price List is read for its `currency` and `price_not_uom_dependent` flag, and a disabled or unknown list is refused. The exchange rate from list currency to company currency is looked up on the transaction date only when the supplied `plc_conversion_rate` is empty or zero, or when the list currency and the context's `price_list_currency` are both filled and differ. The result holds `price_list_currency`, `price_list_uom_dependant` and the rate as a number, which is 0 when no rate was found so that a later check asks the user for it.

**Conditions**

- Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice look up a selling rate (`for_selling`).
- Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice look up a buying rate (`for_buying`).
- Any other document type keeps whatever `exchange_rate` side the context already carries, normally none.

**Steps**

1. Return an empty result without a price list.
2. Choose the exchange side from the document type.
3. Read the list details (cached under `price_list_details`; only enabled lists are cached).
4. If a lookup is needed, call `get_exchange_rate` with list currency, company currency, transaction date and side ([E-STK-ITEM-473](/kb/rules/e-stk-item-4/#e-stk-item-473) to [E-STK-ITEM-475](/kb/rules/e-stk-item-4/#e-stk-item-475)); when it yields nothing or zero, keep the rate already supplied.
5. If the rate is still empty and the list currency equals the document `currency`, use the document `conversion_rate`.
6. Return currency, unit-independence flag and rate.

**Refused when**

- The operation is refused when the named price list does not exist or is not enabled; the user is told that the price list is disabled or does not exist.

**Edge cases**

- When the list currency changed and the new lookup fails, the old supplied rate, which belonged to the previous currency, is kept.
- Equal list and company currencies yield a rate of 1 from the lookup.

**Porting notes**

- Price list details are cached; the Price List controller must clear the cache when the record changes.

**Evidence** [get_item_details.py L2089–2125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2089-L2125) `get_price_list_currency_and_exchange_rate`; [get_item_details.py L41–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L48) `<module>`; [price_list.py L128–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L128-L141) `get_price_list_details`; [utils.py L109–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L109-L110) `get_exchange_rate`

---

<a id="e-stk-item-272"></a>

### E-STK-ITEM-272 · Default bill of materials lookup

`defaulting` · trigger `api:erpnext.stock.get_item_details.get_default_bom (called by the buying forms, item detail lookup for subcontracted rows, and Sales Order, Purchase Order, Subcontracting BOM and order-item update logic)` · applies to all transactions · confidence high

The default bill of materials lookup returns the name of one BOM of the item that is active (`is_active`), marked default (`is_default`) and submitted (`docstatus` 1), with no company filter. When the item has none and it is a variant (`variant_of` set), the template's default BOM is looked up with the same filters. The result is empty when no item code is given or neither lookup finds a BOM.

**Conditions**

- An item code must be supplied; otherwise nothing is returned.
- The template lookup runs only when the item itself has no qualifying BOM and has a template.

**Steps**

1. Stop without an item code.
2. Fetch at most one qualifying BOM of the item.
3. If none, repeat for the template item.
4. Return the BOM name or nothing.

**Edge cases**

- The method is exposed to clients and performs no permission check of its own; the query does not apply user permissions.
- No explicit sort order is given, so if more than one BOM qualified, which one is returned is left to the framework default.

**Evidence** [get_item_details.py L2128–2143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2128-L2143) `get_default_bom`; [get_item_details.py L2130–2132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2130-L2132) `get_default_bom._get_bom`

---

<a id="e-stk-item-273"></a>

### E-STK-ITEM-273 · Authorise and resolve a valuation rate request

`permission` · trigger `api:erpnext.stock.get_item_details.get_valuation_rate` · applies to all transactions · confidence high

The externally callable valuation rate method first requires permission on the named Item and select permission on the named Company. For a stock item it then takes the warehouse passed by the caller or, without one, the first non-empty `default_warehouse` found on the item's defaults row for the company, then its Item Group's row, then its Brand's row, and refuses a user who may not access that warehouse. It then returns the result of the internal valuation routine ([E-STK-ITEM-274](/kb/rules/e-stk-item-3/#e-stk-item-274)).

**Conditions**

- The warehouse permission check runs only for stock items and only when a warehouse was supplied or found.
- The Item Group row is taken from the item's own group only, not from parent groups; an item without a brand has no brand default.

**Steps**

1. Require Item permission, then Company select permission.
2. For stock items, choose the warehouse and check the user's permission on it.
3. Return the internal valuation rate.

**Refused when**

- Refused with a permission error when the user has no access to the Item.
- Refused with a permission error when the user lacks select permission on the Company.
- Refused with a permission error when the user may not access the supplied or default warehouse of a stock item.

**Edge cases**

- The first default is checked even if a later default would be permitted: the request is refused rather than falling back.
- For a non-stock item a supplied warehouse is passed on without any warehouse permission check.

**Evidence** [get_item_details.py L2146–2157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2146-L2157) `get_valuation_rate`; [get_item_details.py L2160–2161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2160-L2161) `get_default_warehouse`; [get_item_details.py L2164–2169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2164-L2169) `get_default_warehouses`; [item_group.py L90–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L90-L100) `get_item_group_defaults`; [brand.py L34–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.py#L34-L45) `get_brand_defaults`; [__init__.py L235–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L235-L237) `require_user_permission`

**Tests cited** `TestGetItemDetail.test_get_valuation_rate_applies_warehouse_user_permission`

---

<a id="e-stk-item-274"></a>

### E-STK-ITEM-274 · Valuation rate for stock and non-stock items

`calculation` · trigger `called-by:get_valuation_rate and set_valuation_rate` · applies to all transactions · confidence high

The internal valuation routine returns a rate of 0 when the supplied warehouse is a group warehouse. For a stock item it reads `valuation_rate` of the Bin for the item and warehouse; without a supplied warehouse it uses the item's first default warehouse, but only if the user may access it. If no Bin row is found it returns the item's own `valuation_rate`, or 0. For a non-stock item it divides the summed `base_net_amount` of all submitted Purchase Invoice Item rows of the item by their summed `qty` times `conversion_factor`, and returns 0 when that gives no value.

**Conditions**

- The stock or non-stock decision uses `is_stock_item` of the item merged with its company defaults row.
- The purchase average has no filter on company, date, supplier or return status, only `docstatus` 1 and the item code.

**Steps**

1. Return 0 for a group warehouse.
2. Stock item: resolve the warehouse, read the Bin, fall back to the item's `valuation_rate`.
3. Non-stock item: compute the purchase invoice average in company currency per stock unit.

**Edge cases**

- A Bin that exists with a rate of 0 returns 0; the item's own rate is not used.
- Only the first default warehouse is considered; if the user may not access it, no warehouse is used, no Bin matches and the item's own rate is returned.
- The group test is applied to the supplied warehouse only, before any default warehouse is resolved.
- Return invoices have their quantities and amounts included in the sums. No rounding is applied.

**Formula**

non-stock rate = sum(base_net_amount) / sum(qty x conversion_factor) over submitted Purchase Invoice Item rows

**Evidence** [get_item_details.py L2172–2196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2172-L2196) `_get_valuation_rate`; [get_item_details.py L865–878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L865-L878) `get_accessible_warehouse`; [get_item_details.py L2160–2161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2160-L2161) `get_default_warehouse`; [item.py L1720–1730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1720-L1730) `get_item_defaults`

**Tests cited** `TestGetItemDetail.test_get_valuation_rate_applies_warehouse_user_permission`

---

<a id="e-stk-item-275"></a>

### E-STK-ITEM-275 · Serial number compatibility endpoint

`integration` · trigger `api:erpnext.stock.get_item_details.get_serial_no` · applies to all transactions · confidence high

The externally callable `get_serial_no` method returns the `serial_nos` value it was given, or an empty list when that value is empty or missing. It looks nothing up, does not use its first argument or `sales_order`, performs no permission check of its own and writes nothing.

**Edge cases**

- No caller of this method was found in the application source; it appears to remain only for compatibility.

**Evidence** [get_item_details.py L2199–2202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2199-L2202) `get_serial_no`

---

<a id="e-stk-item-276"></a>

### E-STK-ITEM-276 · Select the blanket order for an item

`defaulting` · trigger `api:erpnext.stock.get_item_details.get_blanket_order_details; called-by:update_party_blanket_order` · applies to all transactions · confidence high

Blanket order selection searches submitted Blanket Orders of the context company that have a row for the item whose `ordered_qty` is still below the row quantity increased by the over-order allowance. The allowance is `blanket_order_allowance` from Selling Settings for Sales Order and Quotation and from Buying Settings for every other document type. It returns the order name (`blanket_order`) and row rate (`blanket_order_rate`) of the order with the earliest end date, ties broken by name, an empty value when none matches, and nothing when there is no item code.

**Conditions**

- The public method first authorises the pricing context ([E-STK-ITEM-449](/kb/rules/e-stk-item-4/#e-stk-item-449) and [E-STK-ITEM-450](/kb/rules/e-stk-item-4/#e-stk-item-450)).
- Sales Order and Quotation: only orders of type Selling for the customer; for a Quotation the customer is derived from `quotation_to` and `party_name` (or `customer`).
- Purchase Order: only orders of type Purchasing for the `supplier`.
- All other document types: no order type and no party filter is applied.
- When supplied, `blanket_order` restricts the name, `currency` the currency, and `transaction_date` must lie between `from_date` and `to_date` inclusive.

**Steps**

1. Stop without an item code.
2. Read the allowance, treating a missing value as 0.
3. Join order and row, apply company, item, submitted status and quantity limit, then the party and optional filters.
4. Sort by `to_date` then name and take one row.

**Settings**

- `blanket_order_allowance` in Selling Settings (Sales Order, Quotation) or Buying Settings (all other types): percentage by which the ordered quantity may exceed the blanket row quantity before the order stops being offered.

**Edge cases**

- The limit is strict: a row already ordered exactly up to the allowed quantity is not offered.
- The quantity of the current document row is not considered.
- For a Quotation, `quotation_to` Customer uses the party name directly; Lead, Prospect and CRM Deal look up the Customer by `lead_name`, `prospect_name` or `crm_deal`; an empty party or another target gives no customer.
- If an order has several rows for the item, only one is returned and the choice among them is not ordered.

**Open questions**

- How the query builder compares the customer column when no customer is resolved depends on framework behaviour outside this repository.

**Formula**

eligible when ordered_qty &lt; qty x (1 + allowance / 100)

**Evidence** [get_item_details.py L2210–2214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2210-L2214) `get_blanket_order_details`; [get_item_details.py L2218–2266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2218-L2266) `_get_blanket_order_details`; [quotation.py L684–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L684-L695) `get_existing_customer_name`

---

<a id="e-stk-item-277"></a>

### E-STK-ITEM-277 · Manufacturer contacts

`integration` · trigger `onload` · applies to Manufacturer · confidence high

Populate document load data with linked addresses and contacts using the framework contact loader.

**Conditions**

- Populate document load data with linked addresses and contacts using the framework contact loader.

**Evidence** [manufacturer.py L26–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.py#L26-L28) `Manufacturer.onload`

---

<a id="e-stk-item-278"></a>

### E-STK-ITEM-278 · The Transit warehouse type cannot be deleted

`validation` · trigger `on_trash` · applies to Warehouse Type · confidence high

Deleting the Warehouse Type named Transit is refused because the system relies on it. Any other warehouse type passes this check.

**Refused when**

- Deletion of the Transit type is refused, saying it is required by the system.

**Evidence** [warehouse_type.py L22–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse_type/warehouse_type.py#L22-L26) `WarehouseType.on_trash`

---

<a id="e-stk-item-279"></a>

### E-STK-ITEM-279 · Daily automatic reorder run

`automation` · trigger `scheduler:daily_maintenance` · applies to Item Reorder, Material Request · confidence high

The daily maintenance scheduler runs the reorder job. It does nothing unless at least one Company and one Fiscal Year exist and Stock Settings `auto_indent` is on. It maps every enabled warehouse to its company, takes the default company (the user's default, else Global Defaults `default_company`, else any one Company) as fallback, collects the items with reorder levels ([E-STK-ITEM-280](/kb/rules/e-stk-item-3/#e-stk-item-280)) and stops if there are none. It then computes projected quantities once ([E-STK-ITEM-281](/kb/rules/e-stk-item-3/#e-stk-item-281)), tests each reorder row ([E-STK-ITEM-282](/kb/rules/e-stk-item-3/#e-stk-item-282)) except rows of template items, and creates the Material Requests ([E-STK-ITEM-283](/kb/rules/e-stk-item-3/#e-stk-item-283)).

**Conditions**

- At least one Company and at least one Fiscal Year exist.
- Stock Settings `auto_indent` is truthy as an integer (off by default per the settings definition).
- Template items (`has_variants`) are never requested themselves.

**Steps**

1. Check setup and the `auto_indent` switch.
2. Build the enabled warehouse to company map and the fallback company.
3. Collect eligible reorder rows; stop when empty.
4. Compute projected quantities for those items.
5. Sort qualifying rows into Purchase, Transfer, Material Issue and Manufacture groups per company.
6. Create and submit the requests and return the list of created requests.

**Settings**

- Stock Settings `auto_indent`: enables the whole run.

**Edge cases**

- When disabled or not set up the job returns nothing; when enabled with eligible items but no shortfall it returns an empty list.
- A row whose request type is not one of the four groups would fail the run; the field is mandatory and limited to those four options in the Item Reorder definition.

**Evidence** [reorder_item.py L29–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L29-L36) `reorder_item`; [reorder_item.py L39–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L39-L56) `_reorder_item`; [reorder_item.py L96–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L96-L124) `_reorder_item`; [__init__.py L13–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L13-L26) `get_default_company`; [hooks.py L569–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L569) `<module>`; [hooks.py L593–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L593-L593) `<module>`; [item_reorder.json L55–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.json#L55-L60) `<module>`

**Tests cited** `TestStockEntry.test_auto_material_request`

---

<a id="e-stk-item-280"></a>

### E-STK-ITEM-280 · Which reorder rows are considered, including variant inheritance

`defaulting` · trigger `scheduler:daily_maintenance` · applies to Item Reorder, Material Request · confidence high

Reorder rows are read from Item Reorder joined to their Item, keeping only items that are not disabled, are stock items and whose end of life is empty, the zero date or later than today, and are grouped by item. Then every variant item that meets the same conditions and has no reorder rows of its own, while its template has eligible rows, receives copies of the template's rows. Each copy keeps the template's warehouse, check group, request type, level and quantity but carries the variant's own item details, including stock and purchase units and lead time days.

**Conditions**

- `disabled` is 0 and `is_stock_item` is 1.
- `end_of_life` is null, `0000-00-00`, or strictly after today.
- Inheritance needs `variant_of` set, no own rows for the variant, and rows for the template.

**Steps**

1. Read and group the reorder rows of eligible items.
2. Read all eligible variants.
3. Copy the template rows to each variant that has none, overlaying the variant's item fields.

**Edge cases**

- A variant with at least one own row uses only its own rows; template rows are not merged in.
- If the template itself is disabled, not a stock item or past end of life, its variants inherit nothing.
- Items whose end of life is today are excluded.

**Evidence** [reorder_item.py L127–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L127-L161) `get_items_for_reorder`; [reorder_item.py L164–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L164-L190) `get_reorder_levels_for_variants`; [reorder_item.py L15–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L15-L26) `<module>`

**Tests cited** `TestMaterialRequest.test_variant_without_reorder_levels_is_reordered_from_its_template`

---

<a id="e-stk-item-281"></a>

### E-STK-ITEM-281 · Projected quantity per warehouse and warehouse group for reorder

`calculation` · trigger `scheduler:daily_maintenance` · applies to Item Reorder, Material Request · confidence high

Before testing any reorder row, the job reads `projected_qty` from the Bins of all considered items that have a warehouse, across all companies and including disabled warehouses. Each Bin quantity is stored for its own warehouse and added to every ancestor of that warehouse up to the root, so a warehouse group shows the total of its descendants. The figures are a single snapshot taken before any request is created.

**Conditions**

- Only Bins of the considered items with a non-empty warehouse are read.

**Steps**

1. Load the parent of every warehouse.
2. For each Bin row, set the warehouse's own entry only if no entry exists yet for that item and warehouse.
3. Walk up the parents, adding the quantity to each (an absent or zero entry is simply set).

**Edge cases**

- If a warehouse already has an entry because a child was processed first, its own Bin quantity is not added; the query has no sort order, so for a group warehouse that itself has a Bin the total depends on row order.

**Porting notes**

- The parent walk assumes the warehouse tree has no cycle.

**Formula**

group projected quantity = sum of projected_qty of the Bins of its descendant warehouses

**Evidence** [reorder_item.py L193–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L193-L224) `get_item_warehouse_projected_qty`

**Tests cited** `TestStockEntry.test_auto_material_request_for_warehouse_group`

---

<a id="e-stk-item-282"></a>

### E-STK-ITEM-282 · Reorder trigger and requested quantity

`calculation` · trigger `scheduler:daily_maintenance` · applies to Item Reorder, Material Request · confidence high

A reorder row is skipped when its destination warehouse is disabled or unknown. Otherwise the projected quantity is read for the row's check group (`warehouse_group`) when set, else for the destination warehouse, with a missing figure counting as 0. A request is needed when the level or the quantity is non-zero and projected quantity is less than or equal to the level. The requested quantity is the configured quantity, plus the whole shortfall (level minus projected) if projected plus quantity would still be at or below the level.

**Conditions**

- The destination `warehouse` is among enabled warehouses.
- `warehouse_reorder_level` or `warehouse_reorder_qty` is non-zero.
- Projected quantity &lt;= level.

**Steps**

1. Skip disabled destinations.
2. Read the projected quantity.
3. Test the trigger and top up the quantity.
4. File the line under its request type and the destination warehouse's company (else the default company), keeping destination, item details, projected quantity, level and the configured quantity.

**Edge cases**

- With level 0 and a positive quantity the row triggers when projected quantity is zero or negative.
- A negative projected quantity increases the shortfall that is added.
- With quantity 0 and projected equal to the level the computed quantity is 0; nothing here removes such a line.
- The job keeps no record of earlier runs; a repeat is prevented only by the projected quantity rising once a request has been submitted, as the test shows.

**Formula**

requested = reorder_qty + (reorder_level - projected_qty if projected_qty + reorder_qty &lt;= reorder_level else 0)

**Evidence** [reorder_item.py L58–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L58-L94) `_reorder_item.add_to_material_request`; [reorder_item.py L39–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L39-L49) `_reorder_item`; [reorder_item.py L101–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L101-L108) `_reorder_item`

**Tests cited** `TestMaterialRequest.test_reorder_raises_one_request_for_a_shortfall`

---

<a id="e-stk-item-283"></a>

### E-STK-ITEM-283 · Create and submit automatic Material Requests

`state` · trigger `scheduler:daily_maintenance` · applies to Item Reorder, Material Request · confidence high

For each request type and company with lines, one Material Request is created with `auto_created_via_reorder` set, transaction date today and the type taken from the group, Transfer being written as Material Transfer. Its schedule date is the latest line schedule date. It is inserted with mandatory field checks ignored and then submitted. A failure is caught per request, remembered for the error notice and logged against the request, and the remaining requests are still processed.

**Conditions**

- The group for the request type and company is not empty.

**Steps**

1. Build the header and lines ([E-STK-ITEM-284](/kb/rules/e-stk-item-3/#e-stk-item-284)).
2. Set `schedule_date` to the maximum of the line dates, or today.
3. Insert, then submit.
4. Record the request in the returned list and under its company.
5. On any exception, keep the exception and log it.

**Edge cases**

- No source warehouse is set on Material Transfer lines.
- The function performs no rollback, so whether a request that was inserted but failed to submit survives as a draft depends on the scheduler's transaction handling.
- The error logging uses the request variable: a failure before it is assigned in the first processed group would itself raise, and in a later group the log would attach to the previous request.

**Porting notes**

- No savepoint or explicit commit separates the requests.

**Evidence** [reorder_item.py L227–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L227-L250) `create_material_request`; [reorder_item.py L296–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L296-L307) `create_material_request`

---

<a id="e-stk-item-284"></a>

### E-STK-ITEM-284 · Lines of an automatic Material Request

`calculation` · trigger `scheduler:daily_maintenance` · applies to Item Reorder, Material Request · confidence high

Each line is in the item's stock unit with conversion factor 1, except on Purchase requests where the item's purchase unit is used when set. When that unit differs from the stock unit, the factor is read from the item's own UOM Conversion Detail row for it, defaulting to 1. The line quantity is the requested stock quantity divided by the factor, rounded up to the next whole number only when the unit is marked `must_be_whole_number`. The schedule date is today plus the item's `lead_time_days`.

**Conditions**

- Unit conversion applies only to the Purchase group.

**Steps**

1. Choose unit and factor.
2. Divide and, for whole-number units, round up.
3. Write item code, destination warehouse, quantity, unit, stock unit, factor, schedule date, name, description, item group and brand.
4. Also write the configured reorder quantity (`reorder_qty`, before any shortfall top-up), `projected_on_hand` and `reorder_level`.

**Edge cases**

- Only the item's own conversion rows are consulted here: a variant relying on its template's row, or on a global conversion, gets factor 1 although the unit differs.
- Missing lead time days means a schedule date of today.
- Without the whole-number flag this code applies no rounding of its own.

**Formula**

line qty = requested stock qty / conversion_factor, ceiling if the unit must be whole

**Evidence** [reorder_item.py L252–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L252-L294) `create_material_request`

**Tests cited** `TestStockEntry.test_auto_reorder_level_with_lead_time_days`

---

<a id="e-stk-item-285"></a>

### E-STK-ITEM-285 · Notices after the reorder run

`automation` · trigger `scheduler:daily_maintenance` · applies to Item Reorder, Material Request · confidence high

After creating requests, if any were created and Stock Settings `reorder_email_notify` is on, each company with created requests and at least one recipient ([E-STK-ITEM-286](/kb/rules/e-stk-item-3/#e-stk-item-286)) is mailed a summary of its requests. Independently of that switch, if any request failed, the system managers are mailed a list of the error texts. The job returns the created requests.

**Conditions**

- The summary needs at least one successful request and `reorder_email_notify`.
- The error notice needs at least one caught exception.

**Steps**

1. Read `reorder_email_notify` once and cache it for the current execution context if not already set.
2. For each company, find recipients, skip the company if there are none, render the summary template and send it.
3. Send the error notice with each error text HTML-escaped; a text that cannot be formatted is logged and skipped.

**Settings**

- Stock Settings `reorder_email_notify`: sends the request summary mail when on.

**Edge cases**

- The summary mail is sent outside the per-request error handling, so an error while finding recipients or sending it stops the run before the error notice.

**Evidence** [reorder_item.py L309–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L309-L321) `create_material_request`; [reorder_item.py L324–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L324-L335) `send_email_notification`; [reorder_item.py L399–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L399-L421) `notify_errors`

---

<a id="e-stk-item-286"></a>

### E-STK-ITEM-286 · Recipients of the reorder summary for a company

`permission` · trigger `scheduler:daily_maintenance` · applies to Item Reorder, Material Request · confidence high

Recipients are the distinct email addresses of enabled users with the Purchase Manager or Stock Manager role, excluding Administrator, All and Guest. With more than one company, Company user permissions that apply to all document types or to Material Request are considered. A user matches the company when permitted on it directly, or on an ancestor company without `hide_descendants`. If any user matches, only matching users holding the role are mailed; if none matches, every role holder is mailed except those who have applicable Company permissions that do not cover this company.

**Conditions**

- When exactly one Company exists, no company restriction is applied.
- The user record has `enabled` 1 and `docstatus` below 2.

**Steps**

1. Find users whose permissions cover the company.
2. Select role holders.
3. Restrict to the matching users if there are any, otherwise exclude the restricted users.
4. Remove duplicate addresses.

**Edge cases**

- As soon as one user matches the company, managers with no Company permission at all are left out, even though they are not restricted.
- If the matching users hold neither role, nobody is mailed.

**Evidence** [reorder_item.py L338–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L338-L363) `get_email_list`; [reorder_item.py L366–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L366-L377) `get_comapny_wise_users`; [reorder_item.py L380–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L380-L396) `get_company_restricted_users`

**Tests cited** `TestMaterialRequest.test_reorder_mail_goes_to_the_company_and_shows_stock_qty`, `TestMaterialRequest.test_auto_email_users_with_company_user_permissions`, `TestMaterialRequest.test_auto_email_single_company_without_user_permission`

---

<a id="e-stk-item-287"></a>

### E-STK-ITEM-287 · Unit conversion, valuation method and company restriction edits

`state` · trigger `client` · applies to Item · confidence high

On the Item form, changing the stock unit (`stock_uom`) removes every row of the unit conversion table (`uoms`), because each factor is relative to the stock unit. Choosing a unit in a conversion row asks the server (`get_uom_conv_factor`) for the factor from that unit to the stock unit and writes it into `conversion_factor` only when the call has no error and returns a non-empty, non-zero value. On a saved item that already has stock transactions, switching `valuation_method` to `Moving Average` from a different current method asks for confirmation, warning that back-dated entries will cause earlier FIFO entries to be reposted and that switching back is not possible; refusing restores the current effective method (`current_valuation_method`). Unchecking `restrict_to_companies` empties `allowed_companies`.

**Edge cases**

- No confirmation is asked for a new item, for an item without stock transactions, or when the current method is already `Moving Average`.
- A row whose unit is cleared triggers no lookup, and a row keeps its old factor when the lookup returns nothing.

**Evidence** [item.js L10–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L10-L49) `<module>`; [item.js L1453–1472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L1453-L1472) `<module>`

---

<a id="e-stk-item-288"></a>

### E-STK-ITEM-288 · Item form queries, fetches and small automatic edits

`defaulting` · trigger `client` · applies to Item · confidence high

The Item form limits the item group picker to non-group entries and uses the server query `company_query` for `allowed_companies`. Selecting an attribute copies its `numeric_values`, `from_range`, `to_range` and `increment` into the row, and selecting a tax type copies its `tax_rate`. On loading a variant the attribute value column is shown, and on loading a fixed asset the asset naming series choices are applied. Entering `item_code` fills an empty `item_name` with the code. Unchecking `is_stock_item` sets `has_batch_no`, `create_new_batch` and `has_serial_no` to 0. On validation, a weight per unit without a weight unit (`weight_uom`) shows a notice but does not block saving.

**Evidence** [item.js L51–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L51-L60) `<module>`; [item.js L93–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L93-L102) `<module>`; [item.js L359–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L359-L375) `<module>`; [item.js L320–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L320-L322) `<module>`; [item.js L954–961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L954-L961) `<module>`

---

<a id="e-stk-item-289"></a>

### E-STK-ITEM-289 · Transaction shortcuts

`defaulting` · trigger `client` · applies to Item · confidence high

From an Item, the user can start a Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice, Material Request or Stock Entry. The new document gets one line carrying the item code, item name, description and a quantity of 1 when none is set. On Quotation, Sales Order, Delivery Note and Sales Invoice the line unit is the item sales unit (`sales_uom`) when set; on Purchase Order, Purchase Receipt and Purchase Invoice it is the purchase unit (`purchase_uom`) when set; in every other case, including Material Request and Stock Entry, it is the stock unit. After the quick-entry dialog is opened, the flag `ignore_company_party_validation` is set and the line item-code handler is run.

**Evidence** [item.js L62–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L62-L91) `<module>`; [item.js L6–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L6-L7) `<module>`; [item.js L1529–1556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L1529-L1556) `<module>`

---

<a id="e-stk-item-290"></a>

### E-STK-ITEM-290 · Field availability

`permission` · trigger `client` · applies to Item · confidence high

Field availability on the Item form depends on settings and history. When the user default `enable_serial_and_batch_no_for_item` is 0, the series fields, automatic batch creation, expiry and sample retention are hidden, the serial and batch check boxes are disabled, and a banner links to Stock Settings. The naming series is hidden unless the default `item_naming_by` is `Naming Series` and the item is not a variant. The standard selling rate is shown only to users who may create an Item Price. The `disabled` box is hidden on a new item, and nothing further in the refresh runs for new items. On saved items `is_stock_item`, `is_customer_provided_item`, `has_serial_no`, `has_batch_no` and `has_variants` are read-only exactly when stock transactions exist (`stock_exists`), and `is_fixed_asset` is read-only when an asset exists for the item (`asset_exists`).

**Settings**

- Stock Settings `enable_serial_and_batch_no_for_item` controls whether serial and batch fields are usable.
- The default `item_naming_by` controls whether the naming series is offered.

**Evidence** [item.js L104–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L104-L160) `<module>`; [item.js L306–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L306-L318) `<module>`

---

<a id="e-stk-item-291"></a>

### E-STK-ITEM-291 · Saved item actions

`integration` · trigger `client` · applies to Item · confidence high

A saved Item that is a stock item offers links to the Stock Balance, Stock Ledger and Stock Projected Qty reports filtered by its code. It also offers setting opening stock, but only when the user may both create and write Stock Entry and the item has no stock transactions. A saved item that is not a fixed asset loads an item stock dashboard, shown only for stock items, with a page length of 20. The embedded price list is hidden from users who cannot read Item Price. The duplicate action copies the record without running change handlers, so the unit conversion rows survive, and it clears the copied `item_name` when it equals the item code and the copied `description` when it equals the item code.

**Evidence** [item.js L162–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L162-L206) `<module>`; [item.js L285–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L285-L304) `<module>`; [item.js L685–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L685-L714) `<module>`

---

<a id="e-stk-item-292"></a>

### E-STK-ITEM-292 · Template actions

`state` · trigger `client` · applies to Item · confidence high

A template item (`has_variants`) shows a notice that it cannot be used in transactions, with actions to list its variants, open Item Variant Settings and open the Item Variant Details report. A template based on item attributes offers creating a single variant or multiple variants; any other template offers creating a variant by manufacturer. A variant shows a link to its template. The attribute grid is shown only for templates and variants whose `variant_based_on` is `Item Attribute`: for a template it is editable and the value column is hidden, while for a variant the value column is shown read-only and neither the attributes nor the grid can be changed. Toggling `has_variants` applies this again.

**Evidence** [item.js L216–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L216-L283) `<module>`; [item.js L373–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L373-L375) `<module>`; [item.js L1415–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L1415-L1450) `<module>`

---

<a id="e-stk-item-293"></a>

### E-STK-ITEM-293 · Fixed asset switch on the Item form

`state` · trigger `client` · applies to Item · confidence high

Changing `is_fixed_asset`, and also every refresh of a saved fixed-asset item, sets `has_serial_no` and `has_batch_no` to 0 and disables the serial number controls when the item is an asset. After fetching the asset naming series from `get_asset_naming_series`, the form sets `is_stock_item` to the opposite of `is_fixed_asset` and uses the series list loaded with the record in preference to the fetched one. The asset naming series field is shown and required exactly when `auto_create_assets` is checked.

**Edge cases**

- Because the same handler runs on refresh, opening a saved fixed asset rewrites these three flags on the form.

**Evidence** [item.js L328–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L328-L357) `<module>`; [item.js L208–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L208-L211) `<module>`

---

<a id="e-stk-item-294"></a>

### E-STK-ITEM-294 · Reorder rows on the Item form

`defaulting` · trigger `client` · applies to Item · confidence high

A new reorder row takes its `material_request_type` from the item default `default_material_request_type`, translating `Material Transfer` to `Transfer` and copying any other value unchanged. Clearing the group warehouse (`warehouse_group`) of a row raises an error asking the user to select the warehouse first. The group warehouse picker is filled by the server query `get_warehouses_for_reorder` with the row warehouse, and the warehouse picker offers only non-group warehouses.

**Refused when**

- Changing `warehouse_group` to an empty value is refused with a message to select the warehouse first.

**Edge cases**

- A default of `Customer Provided` is copied into the row although the row choices are Purchase, Transfer, Material Issue and Manufacture.
- The warehouse picker also tries to filter by parent group when the row has `parent_warehouse`, but the reorder row has no such field, and the call it uses is not a method of a plain object, so that branch never takes effect.

**Evidence** [item.js L378–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L378-L392) `<module>`; [item.js L611–639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L611-L639) `<module>`; [item_reorder.json L18–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.json#L18-L61) `<module>`

---

<a id="e-stk-item-295"></a>

### E-STK-ITEM-295 · Customer reference groups

`state` · trigger `client` · applies to Item · confidence high

On an Item customer row, a newly added row starts with an empty `customer_group`. Choosing a customer copies that customer group into the row. Editing the group while a customer is selected puts the customer own group back and tells the user that changing the group of a selected customer is not allowed. Without a customer, the group can be edited freely.

**Evidence** [item.js L394–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L394-L421) `<module>`

---

<a id="e-stk-item-296"></a>

### E-STK-ITEM-296 · Default link filters

`defaulting` · trigger `client` · applies to Item · confidence high

Pickers on the Item defaults and tax rows are filtered as follows. Expense and income accounts use the server queries `get_expense_account` and `get_income_account` for the row company. The inventory account must be a non-group account of type `Stock`; the discount account a non-group Profit and Loss account; the deferred revenue account a non-group Liability account; the deferred expense account a non-group Asset account; the provisional account a non-group Liability or Asset account; and the purchase expense, purchase expense contra, expenses added to stock, its contra and the cost of goods sold accounts non-group Expense accounts. Cost centers and the default warehouse must be non-group. All of these are limited to the row company. The tax type picker offers accounts of type Tax, Chargeable, Income Account or Expense Account whose document status is not 2, with no company filter.

**Evidence** [item.js L481–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L481-L559) `<module>`; [item.js L560–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L560-L609) `<module>`; [item.js L641–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L641-L683) `<module>`

---

<a id="e-stk-item-297"></a>

### E-STK-ITEM-297 · Embedded price actions

`integration` · trigger `client` · applies to Item · confidence high

The Item form lists active prices returned by `get_item_prices`, showing the price list, a type badge (buying and selling, buying, or selling), the party (customer, otherwise supplier), the rate in the row currency, the unit (the row unit, otherwise the stock unit) and the valid-until date. Clicking a row opens that Item Price, and when the server says there are more (`has_more`) a button opens the full list filtered by this item. Adding a price opens a new Item Price with the item code and stock unit filled in; for a sales-only item the price list picker is limited to selling lists, and for a purchase-only item to buying lists.

**Evidence** [item.js L716–815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L716-L815) `<module>`

---

<a id="e-stk-item-298"></a>

### E-STK-ITEM-298 · Setting opening stock from the Item form

`defaulting` · trigger `client` · applies to Item · confidence high

For an item with serial or batch tracking, setting opening stock opens a new Stock Reconciliation with purpose `Opening Stock` and the user default company, puts the item on its first line and, if the item default row for that company has a warehouse, that warehouse too. For other items the action needs at least one item default row with a company, otherwise a notice is shown and nothing happens. The dialog offers those companies (the first by default), a read-only warehouse taken from the chosen company default row, a required quantity (default: the item `opening_stock`, otherwise 1) and a valuation rate (default: the item `valuation_rate`, otherwise 0). Saving calls `make_opening_stock_entry` with item, company, quantity, rate (0 if empty) and warehouse (null if empty), then closes and reloads only when the call succeeds and returns a result. A full-form action instead opens the reconciliation as described for tracked items.

**Refused when**

- The action stops with a notice when the item is untracked and no item default row names a company.

**Evidence** [item.js L817–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L817-L862) `<module>`; [item.js L881–952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L881-L952) `<module>`

---

<a id="e-stk-item-299"></a>

### E-STK-ITEM-299 · Manufacturer variant

`integration` · trigger `client` · applies to Item · confidence high

Creating a variant by manufacturer asks for a required manufacturer and an optional part number, sends them with the template to the server method `get_variant`, and opens the document it returns.

**Evidence** [item.js L963–996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L963-L996) `<module>`

---

<a id="e-stk-item-300"></a>

### E-STK-ITEM-300 · Bulk variant choices

`defaulting` · trigger `client` · applies to Item · confidence high

The multiple-variant dialog offers one multi-value field per template attribute that is not disabled, after reading the numeric settings of each from the Item Attribute master rather than from the item row. For a discrete attribute it loads all values in row order and suggests at most 50 that contain the typed text, ignoring case. For a numeric attribute with a positive increment and a lower bound not above the upper bound, an empty box previews up to 50 values starting at the lower bound, each rounded to 6 decimal places; typed text is suggested, rounded to 6 places, only when it is a valid value. Otherwise nothing is suggested.

**Evidence** [item.js L998–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L998-L1065) `<module>`; [item.js L1212–1269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L1212-L1269) `<module>`

---

<a id="e-stk-item-301"></a>

### E-STK-ITEM-301 · Bulk variant validation

`validation` · trigger `client` · applies to Item · confidence high

Before creating multiple variants, the dialog checks every enabled attribute field. A discrete value must be exactly one of the listed values. A numeric value must be non-blank text that is a finite number, lie within the lower and upper bounds inclusive, and the increment must be positive with the number of steps from the lower bound within 1e-6 of a whole number. Any invalid selected value, and any text typed but not yet added as a selection, stops creation with a message listing them per attribute.

**Refused when**

- Creation is stopped when an attribute holds an invalid selection; the user is told to remove the listed values.
- Creation is stopped when text is typed but not selected; the user is told to select it or clear it.

**Formula**

steps = (value - lower bound) / increment

**Evidence** [item.js L1067–1122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L1067-L1122) `<module>`

---

<a id="e-stk-item-302"></a>

### E-STK-ITEM-302 · Bulk variant creation

`automation` · trigger `client` · applies to Item · confidence high

The multiple-variant dialog ignores disabled attributes and attributes with no selection. The create button is disabled while nothing is selected, and otherwise is labelled with the number of combinations. A box to copy the template image, off by default, is offered only when the template has an image. After validation the dialog closes and sends the template, the selected values per attribute and the image flag to `enqueue_multiple_variant_creation`; a `queued` reply is announced as queued, otherwise the reply is shown as the number of variants created.

**Formula**

combinations = product of the number of selected values of each attribute that has a selection

**Evidence** [item.js L1124–1210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L1124-L1210) `<module>`

---

<a id="e-stk-item-303"></a>

### E-STK-ITEM-303 · Single attribute variant

`integration` · trigger `client` · applies to Item · confidence high

The single-variant dialog offers one optional field per enabled attribute. A numeric attribute gets an integer field when its lower bound, upper bound and increment are all whole numbers, otherwise a decimal field, with a description of those three. Other attributes get a text field that is cleared on focus and asks `get_item_attribute` for suggestions from zero characters, showing up to 99. A box to copy the template image, off by default, appears when the template has an image. On submit, `get_variant` is called first: if a variant with that combination exists, the user gets a link to it and nothing is created; otherwise `create_variant` builds one and the form opens the returned document.

**Evidence** [item.js L1271–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L1271-L1413) `<module>`

---

<a id="e-stk-item-304"></a>

### E-STK-ITEM-304 · List classification

`state` · trigger `client` · applies to Item · confidence high

The Item list shows enabled items by default. The type column shows fixed asset if `is_fixed_asset`, else stock if `is_stock_item`, else service. The purpose column shows sales and purchase, sales, purchase or a dash from `is_sales_item` and `is_purchase_item`. The status indicator takes the first that applies of: disabled; expired, when `end_of_life` is strictly before today; template (`has_variants`); variant (`variant_of`). Otherwise no indicator is returned. The list offers the Stock Summary, Stock Ledger, Stock Balance and Stock Projected Qty reports.

**Evidence** [item_list.js L1–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_list.js#L1-L83) `<module>`

---

<a id="e-stk-item-305"></a>

### E-STK-ITEM-305 · Alternative picker

`defaulting` · trigger `client` · applies to Item Alternative · confidence high

On the Item Alternative form, the source item picker (`item_code`) offers only items with `allow_alternative_item` checked. The form sets no such filter on the alternative item.

**Evidence** [item_alternative.js L4–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.js#L4-L14) `<module>`

---

<a id="e-stk-item-306"></a>

### E-STK-ITEM-306 · Numeric mode

`state` · trigger `client` · applies to Item Attribute · confidence high

On the Item Attribute form, checking `numeric_values` removes all rows of `item_attribute_values`, so their mandatory fields cannot block saving. Unchecking it again does not restore the removed rows.

**Evidence** [item_attribute.js L4–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.js#L4-L13) `<module>`

---

<a id="e-stk-item-307"></a>

### E-STK-ITEM-307 · Capacity preview

`calculation` · trigger `client` · applies to Item Lead Time · confidence high

The Item Lead Time form computes total workstation time when the shift hours, number of workstations or number of shifts change, and on validation. When that total or the manufacturing time in minutes changes, units produced is the total divided by the minutes, times 60, or 0 if either is empty or zero; the stored unit count is truncated toward zero. Daily capacity is then recomputed, and again when the yield changes, as the ceiling of yield times the untruncated units divided by 100.

**Formula**

total_workstation_time = shift_time_in_hours * no_of_workstations * no_of_shift; units = total_workstation_time / manufacturing_time_in_mins * 60; no_of_units_produced = trunc(units); capacity_per_day = ceil(daily_yield * units / 100)

**Evidence** [item_lead_time.js L4–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.js#L4-L60) `<module>`

---

<a id="e-stk-item-308"></a>

### E-STK-ITEM-308 · Price form

`defaulting` · trigger `client` · applies to Item Price · confidence high

The Item Price form excludes templates from the item picker and limits batches to the chosen item. Selecting a price list copies its `buying`, `selling` and `currency`; selecting an item copies its `item_name`, description into `item_description` and stock unit into `uom`. When the item code changes, and on refresh of a record that has an item, the price list filter is reset and then limited to selling lists for a sales-only item or buying lists for a purchase-only item. The Item Price list view hides the record name column.

**Evidence** [item_price.js L4–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.js#L4-L65) `<module>`; [item_price_list.js L1–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price_list.js#L1-L3) `<module>`

---

<a id="e-stk-item-309"></a>

### E-STK-ITEM-309 · Item Standard Cost form query and back-dating warning

`defaulting` · trigger `client` · applies to Item Standard Cost · confidence high

The Item Standard Cost form offers items from the server query `get_standard_cost_items`, filtered by the chosen company. On refresh and on changes of item or effective date, a draft with both an item and an `effective_date` shows a warning that, once submitted, stock transactions for the item dated before that date will be blocked. Otherwise the warning is cleared.

**Evidence** [item_standard_cost.js L4–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.js#L4-L45) `<module>`

---

<a id="e-stk-item-310"></a>

### E-STK-ITEM-310 · Copy field choices

`defaulting` · trigger `client` · applies to Item Variant Settings · confidence high

The field-copy table of Item Variant Settings offers Item fields, labelled with their field name, except fields already listed, fields marked `no_copy`, fields of type HTML, Section Break, Column Break, Button or Read Only, and `naming_series`, `item_code`, `item_name`, `published_in_website`, `standard_rate`, `opening_stock`, `image`, `variant_of`, `valuation_rate`, `barcodes`, `has_variants` and `attributes`. When no field remains, a single empty choice says there are none.

**Edge cases**

- Tab breaks and child tables are not excluded by type.

**Evidence** [item_variant_settings.js L4–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.js#L4-L54) `<module>`

---

<a id="e-stk-item-311"></a>

### E-STK-ITEM-311 · Manufacturer contacts

`state` · trigger `client` · applies to Manufacturer · confidence high

On the Manufacturer form, an unsaved record hides and clears the address and contact panels; a saved record shows and loads them.

**Evidence** [manufacturer.js L4–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.js#L4-L14) `<module>`

---

<a id="e-stk-item-312"></a>

### E-STK-ITEM-312 · Price navigation

`integration` · trigger `client` · applies to Price List · confidence high

On the Price List form, a button to add or edit prices opens the Item Price report view filtered to this price list.

**Evidence** [price_list.js L4–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.js#L4-L14) `<module>`

---

<a id="e-stk-item-313"></a>

### E-STK-ITEM-313 · Series configuration

`naming` · trigger `client` · applies to Stock Settings · confidence high

On Stock Settings, the item naming series preview and its configure button are visible only when `item_naming_by` is `Naming Series`, and the preview is loaded then and blanked otherwise. The serial and batch bundle preview and its configure button are visible only when both `enable_serial_and_batch_no_for_item` and `set_serial_and_batch_bundle_naming_based_on_naming_series` are set. A table of naming series covers Stock Entry, Purchase Receipt, Delivery Note, Material Request, Pick List, Stock Reconciliation and Serial and Batch Bundle, plus Item only when items are named by series. Saving the configure dialog updates the preview.

**Evidence** [stock_settings.js L4–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.js#L4-L52) `<module>`; [stock_settings.js L128–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.js#L128-L168) `<module>`

---

<a id="e-stk-item-314"></a>

### E-STK-ITEM-314 · Selector, tracking activation and negative stock controls in Stock Settings

`validation` · trigger `client` · applies to Stock Settings · confidence high

After saving Stock Settings, the page reloads when `enable_serial_and_batch_no_for_item` differs from the value loaded for the user at login. Checking `use_serial_batch_fields` checks `disable_serial_no_and_batch_selector`, and unchecking the selector flag while serial/batch fields are in use checks it again and shows a notice that the selector cannot be used. Checking `allow_negative_stock` asks for confirmation, warning that FIFO and moving average valuation are disabled while stock is negative; refusing unchecks it.

**Evidence** [stock_settings.js L54–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.js#L54-L98) `<module>`

---

<a id="e-stk-item-315"></a>

### E-STK-ITEM-315 · Price update basis

`defaulting` · trigger `client` · applies to Stock Settings · confidence high

Checking `auto_insert_price_list_rate_if_missing` sets `update_price_list_based_on` to `Price List Rate` when the default `editable_price_list_rate` is set, otherwise to `Rate`. Choosing `Price List Rate` while `editable_price_list_rate` is not set shows a warning that item prices will then not be auto-updated; its secondary action switches back to `Rate`.

**Edge cases**

- The warning itself does not block the choice.
- Unchecking automatic insertion leaves the basis unchanged.

**Evidence** [stock_settings.js L100–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.js#L100-L125) `<module>`

---

<a id="e-stk-item-316"></a>

### E-STK-ITEM-316 · Warehouse form filters and field locks

`state` · trigger `client` · applies to Warehouse · confidence high

The Warehouse form offers as parent only group warehouses of the same company, as default in-transit warehouse only non-group warehouses of type `Transit` of the same company, and as account only non-group accounts of type `Stock` of the same company. Changing the company clears a chosen account. The warehouse name field is shown only on an unsaved record, and the address and contact panels only on a saved one. Every refresh disables `is_group` and `company`, and when a customer is set the `customer` field is read-only if stock transactions exist (`stock_exists`).

**Edge cases**

- The disabling of `is_group` and `company` is not limited to saved records.

**Evidence** [warehouse.js L5–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.js#L5-L48) `<module>`; [warehouse.js L78–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.js#L78-L80) `<module>`; [warehouse.js L100–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.js#L100-L104) `<module>`

---

<a id="e-stk-item-317"></a>

### E-STK-ITEM-317 · Tree inputs

`defaulting` · trigger `client` · applies to Warehouse · confidence high

The Warehouse tree view loads its nodes with `get_children` and adds nodes with `add_node` on the server, under a root label `Warehouses`. A company filter offers the company list with the tree default. The new-node dialog requires a warehouse name, offers a group flag (children can be created only under group nodes) and does not ask for `parent_warehouse`.

**Evidence** [warehouse_tree.js L1–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse_tree.js#L1-L25) `<module>`

---

<a id="e-stk-item-318"></a>

### E-STK-ITEM-318 · Company Restriction identity

`data-model` · trigger `validate` · applies to Company Restriction · confidence high

Company Restriction is a child table: its rows exist only inside a parent record. It has no submit step. The definition sets no naming rule, so naming is left to the controller or the framework default. Users may rename a record. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [company_restriction.py L47–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L47-L47) `<module>`; [company_restriction.json L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.json#L26-L26) `<module>`; [company_restriction.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.json#L4-L4) `<module>`; [company_restriction.json L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.json#L36-L36) `<module>`; [company_restriction.json L37–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.json#L37-L37) `<module>`

---

<a id="e-stk-item-319"></a>

### E-STK-ITEM-319 · Company Restriction fields: company

`data-model` · trigger `validate` · applies to Company Restriction · confidence high

Company Restriction field definitions. The link field `company` links to Company. It is always mandatory. It is flagged as editable after submission. User-permission restrictions on the linked records are not applied to this field.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [company_restriction.py L47–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L47-L47) `<module>`; [company_restriction.json L13–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.json#L13-L22) `<module>`

---

<a id="e-stk-item-320"></a>

### E-STK-ITEM-320 · Customs Tariff Number identity

`naming` · trigger `validate` · applies to Customs Tariff Number · confidence high

Customs Tariff Number is a standalone record. It has no submit step. The definition names each record after the value of `tariff_number`. Users may rename a record. Changes to records are tracked in a version history. New records can be created from a short quick-entry form. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [customs_tariff_number.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/customs_tariff_number/customs_tariff_number.py#L8-L8) `<module>`; [customs_tariff_number.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/customs_tariff_number/customs_tariff_number.json#L4-L4) `<module>`; [customs_tariff_number.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/customs_tariff_number/customs_tariff_number.json#L3-L3) `<module>`; [customs_tariff_number.json L64–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/customs_tariff_number/customs_tariff_number.json#L64-L64) `<module>`; [customs_tariff_number.json L60–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/customs_tariff_number/customs_tariff_number.json#L60-L60) `<module>`; [customs_tariff_number.json L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/customs_tariff_number/customs_tariff_number.json#L61-L61) `<module>`; [customs_tariff_number.json L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/customs_tariff_number/customs_tariff_number.json#L62-L62) `<module>`

---

<a id="e-stk-item-321"></a>

### E-STK-ITEM-321 · Customs Tariff Number role grants

`permission` · trigger `called-by:has_permission` · applies to Customs Tariff Number · confidence high

Customs Tariff Number permissions. At permission level 0, Stock Manager is granted: read, write, create, delete, report, export, share, print, email. At permission level 0, Stock User is granted: read, report, export, share, print, email. No other role is listed, and no operation beyond those named is granted to a listed role.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [customs_tariff_number.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/customs_tariff_number/customs_tariff_number.py#L8-L8) `<module>`; [customs_tariff_number.json L37–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/customs_tariff_number/customs_tariff_number.json#L37-L59) `<module>`

---

<a id="e-stk-item-322"></a>

### E-STK-ITEM-322 · Customs Tariff Number fields: tariff_number, description

`data-model` · trigger `validate` · applies to Customs Tariff Number · confidence high

Customs Tariff Number field definitions. The data field `tariff_number` is defined. It is always mandatory. Its value must be unique across records. The data field `description` is defined. It is not mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [customs_tariff_number.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/customs_tariff_number/customs_tariff_number.py#L8-L8) `<module>`; [customs_tariff_number.json L15–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/customs_tariff_number/customs_tariff_number.json#L15-L28) `<module>`

---

<a id="e-stk-item-323"></a>

### E-STK-ITEM-323 · Inventory Dimension identity

`naming` · trigger `validate` · applies to Inventory Dimension · confidence high

Inventory Dimension is a standalone record. It has no submit step. The definition names each record after the value of `dimension_name`. Renaming is not enabled. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [inventory_dimension.py L27–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L27-L27) `<module>`; [inventory_dimension.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.json#L3-L3) `<module>`; [inventory_dimension.json L225–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.json#L225-L225) `<module>`; [inventory_dimension.json L226–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.json#L226-L226) `<module>`

---

<a id="e-stk-item-324"></a>

### E-STK-ITEM-324 · Inventory Dimension role grants

`permission` · trigger `called-by:has_permission` · applies to Inventory Dimension · confidence high

Inventory Dimension permissions. At permission level 0, System Manager, Stock Manager are each granted: read, write, create, delete, report, export, share, print, email. At permission level 0, Stock User is granted: read. No other role is listed, and no operation beyond those named is granted to a listed role.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [inventory_dimension.py L27–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L27-L27) `<module>`; [inventory_dimension.json L194–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.json#L194-L223) `<module>`

---

<a id="e-stk-item-325"></a>

### E-STK-ITEM-325 · Inventory Dimension fields: reference_document, dimension_name, document_type and related

`data-model` · trigger `validate` · applies to Inventory Dimension · confidence high

Inventory Dimension field definitions. The link field `reference_document` links to DocType. It is always mandatory. The data field `dimension_name` is defined. It is always mandatory. Its value must be unique across records. The link field `document_type` links to DocType. It is mandatory only when not `apply_to_all_doctypes`. It is shown only when not `apply_to_all_doctypes`. The check box field `istable` is defined. It is not mandatory. Its default is `0`. It is read-only on forms. It is hidden on forms. It is shown only when not `apply_to_all_doctypes` and `document_type`. Its value is copied from `istable` of the record selected in `document_type`. The code field `condition` is defined. It is not mandatory. It is shown only when not `apply_to_all_doctypes`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [inventory_dimension.py L27–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L27-L27) `<module>`; [inventory_dimension.json L42–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.json#L42-L57) `<module>`; [inventory_dimension.json L63–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.json#L63-L70) `<module>`; [inventory_dimension.json L75–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.json#L75-L90) `<module>`

---

<a id="e-stk-item-326"></a>

### E-STK-ITEM-326 · Inventory Dimension fields: apply_to_all_doctypes, target_fieldname, source_fieldname and related

`data-model` · trigger `validate` · applies to Inventory Dimension · confidence high

Inventory Dimension field definitions. The check box field `apply_to_all_doctypes` is defined. It is not mandatory. Its default is `1`. The data field `target_fieldname` is defined. It is not mandatory. It is read-only on forms. It is not carried over when the record is duplicated. The data field `source_fieldname` is defined. It is not mandatory. It is read-only on forms. It is not carried over when the record is duplicated. The section heading field `field_mapping_section` is defined. It is hidden on forms. The select field `type_of_transaction` offers a blank choice, `Inward`, `Outward`, `Both`. It is not mandatory. It is shown only when not `apply_to_all_doctypes`. The column layout field `applicable_condition_example_section` is defined. It is shown only when not `apply_to_all_doctypes`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [inventory_dimension.py L27–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L27-L27) `<module>`; [inventory_dimension.json L91–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.json#L91-L124) `<module>`; [inventory_dimension.json L130–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.json#L130-L135) `<module>`

---

<a id="e-stk-item-327"></a>

### E-STK-ITEM-327 · Inventory Dimension fields: fetch_from_parent, conditional_rule_examples_section, reqd and related

`data-model` · trigger `validate` · applies to Inventory Dimension · confidence high

Inventory Dimension field definitions. The select field `fetch_from_parent` offers a blank choice, . It is not mandatory. The section heading field `conditional_rule_examples_section` is defined. It is shown only when not `apply_to_all_doctypes`. The check box field `reqd` is defined. It is not mandatory. Its default is `0`. The small text field `mandatory_depends_on_backend` is defined. It is not mandatory. It is shown only when not `reqd`. The check box field `validate_negative_stock` is defined. It is not mandatory. Its default is `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [inventory_dimension.py L27–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L27-L27) `<module>`; [inventory_dimension.json L140–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.json#L140-L145) `<module>`; [inventory_dimension.json L150–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.json#L150-L155) `<module>`; [inventory_dimension.json L161–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.json#L161-L173) `<module>`; [inventory_dimension.json L178–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.json#L178-L183) `<module>`

---

<a id="e-stk-item-328"></a>

### E-STK-ITEM-328 · Item identity

`naming` · trigger `validate` · applies to Item · confidence high

Item is a standalone record. It has no submit step. The definition names each record after the value of `item_code`. The controller also defines its own `autoname` method, which takes part in naming; see [E-STK-ITEM-032](/kb/rules/e-stk-item-1/#e-stk-item-032) and [E-STK-ITEM-456](/kb/rules/e-stk-item-4/#e-stk-item-456). Users may rename a record. Changes to records are tracked in a version history. New records can be created from a short quick-entry form. Records can be bulk imported. Records are titled by `item_name`. Record search also looks at `item_name`, `description`, `item_group`, `customer_code`. The record name appears in global search. Attached files are made public. The record picture is taken from `image`. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L5-L5) `<module>`; [item.py L173–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L173-L173) `Item.autoname`; [item.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L4-L4) `<module>`; [item.json L1223–1223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1223-L1223) `<module>`; [item.json L1214–1214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1214-L1214) `<module>`; [item.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L3-L3) `<module>`; [item.json L1222–1222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1222-L1222) `<module>`; [item.json L1216–1216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1216-L1216) `<module>`; [item.json L1217–1217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1217-L1217) `<module>`; [item.json L1143–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1143-L1143) `<module>`; [item.json L1141–1141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1141-L1141) `<module>`; [item.json L1219–1219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1219-L1219) `<module>`; [item.json L1220–1220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1220-L1220) `<module>`

---

<a id="e-stk-item-329"></a>

### E-STK-ITEM-329 · Item role grants

`permission` · trigger `called-by:has_permission` · applies to Item · confidence high

Item permissions. At permission level 0, Item Manager is granted: read, write, create, delete, report, export, import, share, print, email. At permission level 0, Stock Manager, Stock User are each granted: read, report, print, email. At permission level 0, Sales User, Purchase User, Maintenance User, Accounts User, Manufacturing User are each granted: read. At permission level 0, Desk User is granted: select, report, export, share, print, email. At permission level 1, Item Manager is granted: read, write. No other role is listed, and no operation beyond those named is granted to a listed role. The company-restriction fields `restrict_to_companies` and `allowed_companies` sit at permission level 1, so only a role with a level 1 grant can read or change them.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L1150–1213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1150-L1213) `<module>`; [item.json L1121–1128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1121-L1128) `<module>`; [item.json L1129–1137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1129-L1137) `<module>`

---

<a id="e-stk-item-330"></a>

### E-STK-ITEM-330 · Item fields: naming_series, item_code, variant_of and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The select field `naming_series` offers `STO-ITEM-.YYYY.-`. It is not mandatory. It can be set once and cannot be changed afterwards. The data field `item_code` is defined. It is always mandatory. Its value must be unique across records. The link field `variant_of` links to Item. It is not mandatory. It is read-only on forms. It is shown only when the field `variant_of` has a value. The selector offers only records where `has_variants` equals 1. It can be set once and cannot be changed afterwards. User-permission restrictions on the linked records are not applied to this field. The data field `item_name` is defined. It is not mandatory. The link field `item_group` links to Item Group. It is always mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L151–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L151-L207) `<module>`

---

<a id="e-stk-item-331"></a>

### E-STK-ITEM-331 · Item fields: stock_uom, disabled, allow_alternative_item and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The link field `stock_uom` links to UOM. It is always mandatory. User-permission restrictions on the linked records are not applied to this field. The check box field `disabled` is defined. It is not mandatory. Its default is `0`. The check box field `allow_alternative_item` is defined. It is not mandatory. Its default is `0`. The check box field `is_stock_item` is defined. It is not mandatory. Its default is `1`. It becomes read-only when `is_fixed_asset`. The check box field `include_item_in_manufacturing` is defined. It is not mandatory. Its default is `1`. It is shown only when not `is_fixed_asset`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L208–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L208-L218) `<module>`; [item.json L223–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L223-L262) `<module>`

---

<a id="e-stk-item-332"></a>

### E-STK-ITEM-332 · Item fields: opening_stock, valuation_rate, standard_rate and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The float field `opening_stock` is defined. It is not mandatory. It is hidden on forms. The currency field `valuation_rate` is defined. It is not mandatory. Negative values are not accepted. It is shown only when the field `is_stock_item` has a value. The currency field `standard_rate` is defined. It is not mandatory. It is shown only when the record is new and unsaved (`__islocal`) and `is_sales_item`. The check box field `is_fixed_asset` is defined. It is not mandatory. Its default is `0`. It becomes read-only when `is_stock_item`. The link field `asset_category` links to Asset Category. It is mandatory only when the field `is_fixed_asset` has a value. It is shown only when the field `is_fixed_asset` has a value.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L263–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L263-L307) `<module>`

---

<a id="e-stk-item-333"></a>

### E-STK-ITEM-333 · Item fields: asset_naming_series, image, brand and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The select field `asset_naming_series` offers a blank choice, . It is not mandatory. It is shown only when the field `is_fixed_asset` has a value. The image attachment field `image` is defined. It is not mandatory. It is hidden on forms. The link field `brand` links to Brand. It is not mandatory. The rich text field `description` is defined. It is not mandatory. The table field `barcodes` holds child rows of Item Barcode. It is not mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L308–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L308-L322) `<module>`; [item.json L329–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L329-L347) `<module>`; [item.json L353–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L353-L358) `<module>`

---

<a id="e-stk-item-334"></a>

### E-STK-ITEM-334 · Item fields: inventory_section, shelf_life_in_days, end_of_life and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The tab field `inventory_section` is defined. It is shown only when the field `is_stock_item` has a value. The integer field `shelf_life_in_days` is defined. It is mandatory only when `has_batch_no` and `has_expiry_date`. Negative values are not accepted. It is shown only when the field `has_expiry_date` has a value. The date field `end_of_life` is defined. It is not mandatory. Its default is `2099-12-31`. It is shown only when the field `is_stock_item` has a value. The select field `default_material_request_type` offers `Purchase`, `Material Transfer`, `Material Issue`, `Manufacture`, `Customer Provided`. It is not mandatory. Its default is `Purchase`. The select field `valuation_method` offers a blank choice, `FIFO`, `Moving Average`, `LIFO`, `Standard Cost`. It is not mandatory. It is shown only when the field `is_stock_item` has a value.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L359–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L359-L403) `<module>`

---

<a id="e-stk-item-335"></a>

### E-STK-ITEM-335 · Item fields: column_break1, warranty_period, weight_per_unit and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The column layout field `column_break1` is defined. It is shown only when the field `is_stock_item` has a value. The data field `warranty_period` is defined. It is not mandatory. It is shown only when `is_stock_item`. The float field `weight_per_unit` is defined. It is not mandatory. Negative values are not accepted. It is shown only when the field `is_stock_item` has a value. The link field `weight_uom` links to UOM. It is not mandatory. It is shown only when `is_stock_item`. User-permission restrictions on the linked records are not applied to this field. The section heading field `reorder_section` is defined. It is shown only when the field `is_stock_item` has a value.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L404–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L404-L441) `<module>`

---

<a id="e-stk-item-336"></a>

### E-STK-ITEM-336 · Item fields: reorder_levels, uoms, serial_nos_and_batches and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The table field `reorder_levels` holds child rows of Item Reorder. It is not mandatory. The table field `uoms` holds child rows of UOM Conversion Detail. It is not mandatory. The section heading field `serial_nos_and_batches` is defined. It is shown only when `is_stock_item`. The check box field `has_batch_no` is defined. It is not mandatory. Its default is `0`. It is shown only when `is_stock_item`. The check box field `create_new_batch` is defined. It is not mandatory. Its default is `0`. It is shown only when the field `has_batch_no` has a value.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L442–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L442-L448) `<module>`; [item.json L453–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L453-L488) `<module>`

---

<a id="e-stk-item-337"></a>

### E-STK-ITEM-337 · Item fields: batch_number_series, has_expiry_date, retain_sample and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The data field `batch_number_series` is defined. It is not mandatory. It is shown only when `has_batch_no` equals 1 and `create_new_batch` equals 1. The check box field `has_expiry_date` is defined. It is not mandatory. Its default is `0`. It is shown only when the field `has_batch_no` has a value. The check box field `retain_sample` is defined. It is not mandatory. Its default is `0`. It is shown only when the field `has_batch_no` has a value. The integer field `sample_quantity` is defined. It is not mandatory. It is shown only when (`retain_sample` and `has_batch_no`). The check box field `has_serial_no` is defined. It is not mandatory. Its default is `0`. It is shown only when `is_stock_item`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L489–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L489-L522) `<module>`; [item.json L527–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L527-L538) `<module>`

---

<a id="e-stk-item-338"></a>

### E-STK-ITEM-338 · Item fields: serial_no_series, use_serial_no_wise_valuation, variants_section and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The data field `serial_no_series` is defined. It is not mandatory. It is shown only when the field `has_serial_no` has a value. The check box field `use_serial_no_wise_valuation` is defined. It is not mandatory. Its default is `1`. It is shown only when `is_stock_item` and `has_serial_no`. The tab field `variants_section` is defined. It is shown only when not `is_fixed_asset`. The check box field `has_variants` is defined. It is not mandatory. Its default is `0`. It is shown only when not `variant_of`. The select field `variant_based_on` offers `Item Attribute`, `Manufacturer`. It is not mandatory. Its default is `Item Attribute`. It is shown only when the field `has_variants` has a value.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L539–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L539-L581) `<module>`

---

<a id="e-stk-item-339"></a>

### E-STK-ITEM-339 · Item fields: attributes, item_defaults, is_purchase_item and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The table field `attributes` holds child rows of Item Variant Attribute. It is mandatory only when (`has_variants` or `variant_of`) and `variant_based_on` equals 'Item Attribute'. It is hidden on forms. It is shown only when (`has_variants` or `variant_of`) and `variant_based_on` equals 'Item Attribute'. The table field `item_defaults` holds child rows of Item Default. It is not mandatory. The check box field `is_purchase_item` is defined. It is not mandatory. Its default is `1`. It becomes read-only when `is_customer_provided_item`. The link field `purchase_uom` links to UOM. It is not mandatory. It is shown only when `is_purchase_item`. The float field `min_order_qty` is defined. It is not mandatory. Its default is `0.00`. Negative values are not accepted. It is shown only when the field `is_stock_item` has a value.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L582–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L582-L624) `<module>`

---

<a id="e-stk-item-340"></a>

### E-STK-ITEM-340 · Item fields: safety_stock, lead_time_days, last_purchase_rate and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The float field `safety_stock` is defined. It is not mandatory. Negative values are not accepted. The integer field `lead_time_days` is defined. It is not mandatory. Negative values are not accepted. The float field `last_purchase_rate` is defined. It is not mandatory. Negative values are not accepted. It is read-only on forms. It is not carried over when the record is duplicated. The check box field `is_customer_provided_item` is defined. It is not mandatory. Its default is `0`. It becomes read-only when `is_purchase_item`. The section heading field `supplier_details` is defined. It is shown only when not `is_fixed_asset`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L625–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L625-L631) `<module>`; [item.json L636–671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L636-L671) `<module>`

---

<a id="e-stk-item-341"></a>

### E-STK-ITEM-341 · Item fields: delivered_by_supplier, supplier_items, country_of_origin and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The check box field `delivered_by_supplier` is defined. It is not mandatory. Its default is `0`. The table field `supplier_items` holds child rows of Item Supplier. It is not mandatory. The link field `country_of_origin` links to Country. It is not mandatory. The link field `customs_tariff_number` links to Customs Tariff Number. It is not mandatory. The tab field `sales_details` is defined. It is shown only when `is_sales_item`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L672–685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L672-L685) `<module>`; [item.json L692–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L692-L697) `<module>`; [item.json L702–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L702-L716) `<module>`

---

<a id="e-stk-item-342"></a>

### E-STK-ITEM-342 · Item fields: sales_uom, is_sales_item, max_discount and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The link field `sales_uom` links to UOM. It is not mandatory. It is shown only when `is_sales_item`. The check box field `is_sales_item` is defined. It is not mandatory. Its default is `1`. The float field `max_discount` is defined. It is not mandatory. The check box field `enable_deferred_revenue` is defined. It is not mandatory. Its default is `0`. The integer field `no_of_months` is defined. It is not mandatory. Negative values are not accepted. It is shown only when the field `enable_deferred_revenue` has a value.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L717–733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L717-L733) `<module>`; [item.json L740–761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L740-L761) `<module>`

---

<a id="e-stk-item-343"></a>

### E-STK-ITEM-343 · Item fields: enable_deferred_expense, no_of_months_exp, customer_details and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The check box field `enable_deferred_expense` is defined. It is not mandatory. Its default is `0`. The integer field `no_of_months_exp` is defined. It is not mandatory. Negative values are not accepted. It is shown only when the field `enable_deferred_expense` has a value. The section heading field `customer_details` is defined. It is shown only when not `is_fixed_asset`. The table field `customer_items` holds child rows of Item Customer Detail. It is not mandatory. The table field `taxes` holds child rows of Item Tax. It is not mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L762–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L762-L787) `<module>`; [item.json L797–805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L797-L805) `<module>`

---

<a id="e-stk-item-344"></a>

### E-STK-ITEM-344 · Item fields: inspection_required_before_purchase, inspection_required_before_delivery, quality_inspection_template and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The check box field `inspection_required_before_purchase` is defined. It is not mandatory. Its default is `0`. The check box field `inspection_required_before_delivery` is defined. It is not mandatory. Its default is `0`. The link field `quality_inspection_template` links to Quality Inspection Template. It is not mandatory. The tab field `manufacturing` is defined. It is shown only when the field `is_stock_item` has a value. The link field `default_bom` links to BOM. It is not mandatory. It is read-only on forms. It is not carried over when the record is duplicated. User-permission restrictions on the linked records are not applied to this field.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L806–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L806-L850) `<module>`

---

<a id="e-stk-item-345"></a>

### E-STK-ITEM-345 · Item fields: is_sub_contracted_item, customer_code, total_projected_qty and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The check box field `is_sub_contracted_item` is defined. It is not mandatory. Its default is `0`. The small text field `customer_code` is defined. It is not mandatory. It is hidden on forms. It is not carried over when the record is duplicated. The float field `total_projected_qty` is defined. It is not mandatory. It is read-only on forms. It is hidden on forms. The float field `over_delivery_receipt_allowance` is defined. It is not mandatory. Negative values are not accepted. It is shown only when the record has already been saved (not `__islocal`) and not `is_fixed_asset`. The float field `over_billing_allowance` is defined. It is not mandatory. Negative values are not accepted. It is shown only when the record has already been saved (not `__islocal`) and not `is_fixed_asset`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L851–859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L851-L859) `<module>`; [item.json L864–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L864-L897) `<module>`

---

<a id="e-stk-item-346"></a>

### E-STK-ITEM-346 · Item fields: auto_create_assets, default_item_manufacturer, default_manufacturer_part_no and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The check box field `auto_create_assets` is defined. It is not mandatory. Its default is `0`. It is shown only when the field `is_fixed_asset` has a value. The link field `default_item_manufacturer` links to Manufacturer. It is not mandatory. It is read-only on forms. The data field `default_manufacturer_part_no` is defined. It is not mandatory. It is read-only on forms. The check box field `grant_commission` is defined. It is not mandatory. Its default is `1`. The check box field `is_grouped_asset` is defined. It is not mandatory. Its default is `0`. It is shown only when `is_fixed_asset` and `auto_create_assets`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L898–934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L898-L934) `<module>`

---

<a id="e-stk-item-347"></a>

### E-STK-ITEM-347 · Item fields: allow_negative_stock, purchasing_tab, accounting and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The check box field `allow_negative_stock` is defined. It is not mandatory. Its default is `0`. The tab field `purchasing_tab` is defined. It is shown only when `is_purchase_item`. The tab field `accounting` is defined. It is shown only when not `is_fixed_asset`. The link field `purchase_tax_withholding_category` links to Tax Withholding Category. It is not mandatory. It is shown only when the field `is_purchase_item` has a value. The link field `sales_tax_withholding_category` links to Tax Withholding Category. It is not mandatory. It is shown only when the field `is_sales_item` has a value.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L935–941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L935-L941) `<module>`; [item.json L947–952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L947-L952) `<module>`; [item.json L971–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L971-L976) `<module>`; [item.json L1007–1013](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1007-L1013) `<module>`; [item.json L1018–1024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1018-L1024) `<module>`

---

<a id="e-stk-item-348"></a>

### E-STK-ITEM-348 · Item fields: stock_levels_section, pricing_tab, company_restrictions_section and related

`data-model` · trigger `validate` · applies to Item · confidence high

Item field definitions. The section heading field `stock_levels_section` is defined. It is shown only when the record has already been saved (not `__islocal`) and `is_stock_item`. The tab field `pricing_tab` is defined. It is shown only when the record has already been saved (not `__islocal`). The section heading field `company_restrictions_section` is defined. It is at permission level 1. The check box field `restrict_to_companies` is defined. It is not mandatory. Its default is `0`. It is at permission level 1. The multi-select table field `allowed_companies` holds child rows of Company Restriction. It is mandatory only when `restrict_to_companies`. It is shown only when `restrict_to_companies`. It is at permission level 1.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L61-L61) `<module>`; [item.json L1073–1078](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1073-L1078) `<module>`; [item.json L1104–1109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1104-L1109) `<module>`; [item.json L1115–1137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1115-L1137) `<module>`

---

<a id="e-stk-item-349"></a>

### E-STK-ITEM-349 · Item Alternative identity

`data-model` · trigger `validate` · applies to Item Alternative · confidence high

Item Alternative is a standalone record. It has no submit step. The definition sets no naming rule, so naming is left to the controller or the framework default. Renaming is not enabled. Changes to records are tracked in a version history. Records are titled by `item_code`. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_alternative.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L12-L12) `<module>`; [item_alternative.json L106–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.json#L106-L106) `<module>`; [item_alternative.json L105–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.json#L105-L105) `<module>`; [item_alternative.json L102–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.json#L102-L102) `<module>`; [item_alternative.json L103–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.json#L103-L103) `<module>`

---

<a id="e-stk-item-350"></a>

### E-STK-ITEM-350 · Item Alternative role grants

`permission` · trigger `called-by:has_permission` · applies to Item Alternative · confidence high

Item Alternative permissions. At permission level 0, Stock User, Stock Manager, Item Manager are each granted: read, write, create, delete, report, export, share, print, email. No other role is listed, and no operation beyond those named is granted to a listed role.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_alternative.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L12-L12) `<module>`; [item_alternative.json L64–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.json#L64-L101) `<module>`

---

<a id="e-stk-item-351"></a>

### E-STK-ITEM-351 · Item Alternative fields: item_code, alternative_item_code, two_way and related

`data-model` · trigger `validate` · applies to Item Alternative · confidence high

Item Alternative field definitions. The link field `item_code` links to Item. It is always mandatory. The link field `alternative_item_code` links to Item. It is always mandatory. The check box field `two_way` is defined. It is not mandatory. Its default is `0`. The read-only display field `item_name` is defined. It is not mandatory. Its value is copied from `item_name` of the record selected in `item_code`. The read-only display field `alternative_item_name` is defined. It is not mandatory. Its value is copied from `item_name` of the record selected in `alternative_item_code`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_alternative.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L12-L12) `<module>`; [item_alternative.json L18–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.json#L18-L39) `<module>`; [item_alternative.json L44–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.json#L44-L55) `<module>`

---

<a id="e-stk-item-352"></a>

### E-STK-ITEM-352 · Item Attribute identity

`naming` · trigger `validate` · applies to Item Attribute · confidence high

Item Attribute is a standalone record. It has no submit step. The definition names each record after the value of `attribute_name`. Users may rename a record. Changes to records are tracked in a version history. Records can be bulk imported. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_attribute.py L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L23-L23) `<module>`; [item_attribute.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.json#L5-L5) `<module>`; [item_attribute.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.json#L4-L4) `<module>`; [item_attribute.json L112–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.json#L112-L112) `<module>`; [item_attribute.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.json#L3-L3) `<module>`; [item_attribute.json L109–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.json#L109-L109) `<module>`; [item_attribute.json L110–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.json#L110-L110) `<module>`

---

<a id="e-stk-item-353"></a>

### E-STK-ITEM-353 · Item Attribute role grants

`permission` · trigger `called-by:has_permission` · applies to Item Attribute · confidence high

Item Attribute permissions. At permission level 0, Item Manager is granted: read, write, create, delete, report, share. No other role is listed, and no operation beyond those named is granted to a listed role.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_attribute.py L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L23-L23) `<module>`; [item_attribute.json L98–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.json#L98-L108) `<module>`

---

<a id="e-stk-item-354"></a>

### E-STK-ITEM-354 · Item Attribute fields: attribute_name, numeric_values, section_break_4 and related

`data-model` · trigger `validate` · applies to Item Attribute · confidence high

Item Attribute field definitions. The data field `attribute_name` is defined. It is always mandatory. Its value must be unique across records. The check box field `numeric_values` is defined. It is not mandatory. Its default is `0`. The section heading field `section_break_4` is defined. It is shown only when the field `numeric_values` has a value. The float field `from_range` is defined. It is not mandatory. Its default is `0`. The float field `increment` is defined. It is not mandatory. Its default is `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_attribute.py L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L23-L23) `<module>`; [item_attribute.json L26–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.json#L26-L56) `<module>`

---

<a id="e-stk-item-355"></a>

### E-STK-ITEM-355 · Item Attribute fields: to_range, section_break_5, item_attribute_values and related

`data-model` · trigger `validate` · applies to Item Attribute · confidence high

Item Attribute field definitions. The float field `to_range` is defined. It is not mandatory. Its default is `0`. The section heading field `section_break_5` is defined. It is shown only when not `numeric_values`. The table field `item_attribute_values` holds child rows of Item Attribute Value. It is not mandatory. The check box field `disabled` is defined. It is not mandatory. Its default is `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_attribute.py L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L23-L23) `<module>`; [item_attribute.json L61–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.json#L61-L77) `<module>`; [item_attribute.json L82–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.json#L82-L87) `<module>`

---

<a id="e-stk-item-356"></a>

### E-STK-ITEM-356 · Item Attribute Value identity

`data-model` · trigger `validate` · applies to Item Attribute Value · confidence high

Item Attribute Value is a child table: its rows exist only inside a parent record. It has no submit step. The definition sets no naming rule, so naming is left to the controller or the framework default. Renaming is not enabled. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_attribute_value.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute_value/item_attribute_value.py#L8-L8) `<module>`; [item_attribute_value.json L31–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute_value/item_attribute_value.json#L31-L31) `<module>`; [item_attribute_value.json L39–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute_value/item_attribute_value.json#L39-L39) `<module>`; [item_attribute_value.json L40–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute_value/item_attribute_value.json#L40-L40) `<module>`

---

<a id="e-stk-item-357"></a>

### E-STK-ITEM-357 · Item Attribute Value fields: attribute_value, abbr

`data-model` · trigger `validate` · applies to Item Attribute Value · confidence high

Item Attribute Value field definitions. The data field `attribute_value` is defined. It is always mandatory. The data field `abbr` is defined. It is always mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_attribute_value.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute_value/item_attribute_value.py#L8-L8) `<module>`; [item_attribute_value.json L13–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute_value/item_attribute_value.json#L13-L28) `<module>`

---

<a id="e-stk-item-358"></a>

### E-STK-ITEM-358 · Item Barcode identity

`naming` · trigger `validate` · applies to Item Barcode · confidence high

Item Barcode is a child table: its rows exist only inside a parent record. It has no submit step. The definition gives each record a random `hash` name. Renaming is not enabled. Changes to records are tracked in a version history. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_barcode.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_barcode/item_barcode.py#L8-L8) `<module>`; [item_barcode.json L38–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_barcode/item_barcode.json#L38-L38) `<module>`; [item_barcode.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_barcode/item_barcode.json#L3-L3) `<module>`; [item_barcode.json L51–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_barcode/item_barcode.json#L51-L51) `<module>`; [item_barcode.json L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_barcode/item_barcode.json#L48-L48) `<module>`; [item_barcode.json L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_barcode/item_barcode.json#L49-L49) `<module>`

---

<a id="e-stk-item-359"></a>

### E-STK-ITEM-359 · Item Barcode fields: barcode, barcode_type, uom

`data-model` · trigger `validate` · applies to Item Barcode · confidence high

Item Barcode field definitions. The data field `barcode` is defined. It is always mandatory. Its value must be unique across records. It is not carried over when the record is duplicated. The select field `barcode_type` offers a blank choice, `EAN`, `UPC-A`, `CODE-39`, `EAN-13`, `EAN-8`, `GS1`, `GTIN`, `GTIN-14`, `ISBN`, `ISBN-10`, `ISBN-13`, `ISSN`, `JAN`, `PZN`, `UPC`. It is not mandatory. The link field `uom` links to UOM. It is not mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_barcode.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_barcode/item_barcode.py#L8-L8) `<module>`; [item_barcode.json L13–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_barcode/item_barcode.json#L13-L36) `<module>`

---

<a id="e-stk-item-360"></a>

### E-STK-ITEM-360 · Item Customer Detail identity

`naming` · trigger `validate` · applies to Item Customer Detail · confidence high

Item Customer Detail is a child table: its rows exist only inside a parent record. It has no submit step. The definition gives each record a random `hash` name. Renaming is not enabled. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_customer_detail.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_customer_detail/item_customer_detail.py#L8-L8) `<module>`; [item_customer_detail.json L55–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_customer_detail/item_customer_detail.json#L55-L55) `<module>`; [item_customer_detail.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_customer_detail/item_customer_detail.json#L3-L3) `<module>`; [item_customer_detail.json L64–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_customer_detail/item_customer_detail.json#L64-L64) `<module>`; [item_customer_detail.json L65–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_customer_detail/item_customer_detail.json#L65-L65) `<module>`

---
