---
title: "E-STK-ITEM: rules 481 to 505"
description: "Rule catalogue for Items, item details lookup, prices, warehouses and stock settings, part 5 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 5 for [Items, item details lookup, prices, warehouses and stock settings](/kb/inventory/e-stk-item/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-item-481"></a>

### E-STK-ITEM-481 · Reconciliation stock targets

`posting` · trigger `on_submit` · applies to Item Standard Cost, Stock Reconciliation · confidence high

For ordinary reconciliation leave blank quantity unset and round positive quantity at row precision. Route rows lacking quantity, valuation and current quantity to adjustment handling and tracked items to [E-STK-ITEM-482](/kb/rules/e-stk-item-5/#e-stk-item-482). Reject a tracking bundle on an untracked item and identify the row. For other rows fill only blank or null quantity and valuation from the preceding item and warehouse ledger balance at posting date and time, when present. Reject nonzero quantity without valuation unless zero valuation is allowed, identifying the row and item. Skip equal quantities with unchanged rates or zero quantity, and skip zero quantity with no prior entry. Initialize actual movement to zero and record floating valuation and target quantity rounded to row precision for a nonbatch row. Pass generated rows to the ledger with explicit negative stock allowance or integer Stock Settings `allow_negative_stock`. Reject submission producing no entries and ask for corrected quantity or valuation. Check future batch quantities, book accounting entries and repost later stock and accounting entries.

**Conditions**

- For ordinary reconciliation leave blank quantity unset and round positive quantity at row precision.
- Reject a tracking bundle on an untracked item and identify the row.
- For other rows fill only blank or null quantity and valuation from the preceding item and warehouse ledger balance at posting date and time, when present.
- Reject nonzero quantity without valuation unless zero valuation is allowed, identifying the row and item.
- Skip equal quantities with unchanged rates or zero quantity, and skip zero quantity with no prior entry.
- Initialize actual movement to zero and record floating valuation and target quantity rounded to row precision for a nonbatch row.
- Pass generated rows to the ledger with explicit negative stock allowance or integer Stock Settings `allow_negative_stock`.
- Reject submission producing no entries and ask for corrected quantity or valuation.

**Steps**

1. For ordinary reconciliation leave blank quantity unset and round positive quantity at row precision.
2. Route rows lacking quantity, valuation and current quantity to adjustment handling and tracked items to [E-STK-ITEM-482](/kb/rules/e-stk-item-5/#e-stk-item-482).
3. Reject a tracking bundle on an untracked item and identify the row.
4. For other rows fill only blank or null quantity and valuation from the preceding item and warehouse ledger balance at posting date and time, when present.
5. Reject nonzero quantity without valuation unless zero valuation is allowed, identifying the row and item.
6. Skip equal quantities with unchanged rates or zero quantity, and skip zero quantity with no prior entry.
7. Initialize actual movement to zero and record floating valuation and target quantity rounded to row precision for a nonbatch row.
8. Pass generated rows to the ledger with explicit negative stock allowance or integer Stock Settings `allow_negative_stock`.
9. Reject submission producing no entries and ask for corrected quantity or valuation.
10. Check future batch quantities, book accounting entries and repost later stock and accounting entries.

**Settings**

- Pass generated rows to the ledger with explicit negative stock allowance or integer Stock Settings `allow_negative_stock`.

**Refused when**

- Reject a tracking bundle on an untracked item and identify the row.
- Reject nonzero quantity without valuation unless zero valuation is allowed, identifying the row and item.
- Reject submission producing no entries and ask for corrected quantity or valuation.

**Edge cases**

- For ordinary reconciliation leave blank quantity unset and round positive quantity at row precision.
- For other rows fill only blank or null quantity and valuation from the preceding item and warehouse ledger balance at posting date and time, when present.
- Reject nonzero quantity without valuation unless zero valuation is allowed, identifying the row and item.
- Skip equal quantities with unchanged rates or zero quantity, and skip zero quantity with no prior entry.
- Initialize actual movement to zero and record floating valuation and target quantity rounded to row precision for a nonbatch row.
- Pass generated rows to the ledger with explicit negative stock allowance or integer Stock Settings `allow_negative_stock`.
- Reject submission producing no entries and ask for corrected quantity or valuation.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Warehouse stock balance | No stock contra warehouse | Set target stock quantity and floating unit valuation for the item and company. | Restore the prior balance under E-STK-ITEM-483. |

**Evidence** [item_standard_cost.py L229–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L229-L260) `ItemStandardCost.create_revaluation_entry`; [item.py L2127–2158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2127-L2158) `create_opening_stock_reconciliation`; [stock_reconciliation.py L159–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L159-L165) `StockReconciliation.on_submit`; [stock_reconciliation.py L681–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L681-L689) `StockReconciliation.round_row_qty`; [stock_reconciliation.py L1075–1137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1075-L1137) `StockReconciliation.update_stock_ledger`; [stock_reconciliation.py L1218–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1218-L1244) `StockReconciliation.get_sle_for_items`; [stock_reconciliation.py L1285–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1285-L1302) `StockReconciliation.make_sle_on_cancel`

**Tests cited** `TestItemStandardCost.test_rate_change_revalues_on_hand_stock`, `TestItemStandardCost.test_opening_reconciliation_creates_standard_cost`

---

<a id="e-stk-item-482"></a>

### E-STK-ITEM-482 · Tracked reconciliation movements

`posting` · trigger `on_submit` · applies to Item Standard Cost, Stock Reconciliation · confidence high

For a tracked item with an existing bundle append a movement for negative current quantity at the old valuation against that bundle. Independently append a movement for nonzero requested quantity at the incoming valuation against the new bundle. When building the underlying submitted row with at least one populated dimension and either batch or bundle absent, initialize movement to row quantity, ending quantity to zero and incoming rate to floating valuation before applying the tracking overrides. Populate ledger dimensions through [E-STK-ITEM-470](/kb/rules/e-stk-item-4/#e-stk-item-470) and [E-STK-ITEM-471](/kb/rules/e-stk-item-4/#e-stk-item-471).

**Conditions**

- For a tracked item with an existing bundle append a movement for negative current quantity at the old valuation against that bundle.
- Independently append a movement for nonzero requested quantity at the incoming valuation against the new bundle.
- When building the underlying submitted row with at least one populated dimension and either batch or bundle absent, initialize movement to row quantity, ending quantity to zero and incoming rate to floating valuation before applying the tracking overrides.

**Steps**

1. For a tracked item with an existing bundle append a movement for negative current quantity at the old valuation against that bundle.
2. Independently append a movement for nonzero requested quantity at the incoming valuation against the new bundle.
3. When building the underlying submitted row with at least one populated dimension and either batch or bundle absent, initialize movement to row quantity, ending quantity to zero and incoming rate to floating valuation before applying the tracking overrides.
4. Populate ledger dimensions through [E-STK-ITEM-470](/kb/rules/e-stk-item-4/#e-stk-item-470) and [E-STK-ITEM-471](/kb/rules/e-stk-item-4/#e-stk-item-471).

**Edge cases**

- For a tracked item with an existing bundle append a movement for negative current quantity at the old valuation against that bundle.
- When building the underlying submitted row with at least one populated dimension and either batch or bundle absent, initialize movement to row quantity, ending quantity to zero and incoming rate to floating valuation before applying the tracking overrides.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | New tracking bundle | Old tracking bundle | Use incoming quantity at its new rate and remove the prior quantity at its original rate. | Reverse movements under E-STK-ITEM-483. |

**Evidence** [item_standard_cost.py L229–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L229-L260) `ItemStandardCost.create_revaluation_entry`; [item.py L2127–2158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2127-L2158) `create_opening_stock_reconciliation`; [stock_reconciliation.py L1081–1087](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1081-L1087) `StockReconciliation.update_stock_ledger`; [stock_reconciliation.py L1193–1216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1193-L1216) `StockReconciliation.get_sle_for_serialized_items`; [stock_reconciliation.py L1245–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1245-L1283) `StockReconciliation.get_sle_for_items`; [stock_reconciliation.py L1285–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1285-L1302) `StockReconciliation.make_sle_on_cancel`

---

<a id="e-stk-item-483"></a>

### E-STK-ITEM-483 · Reverse reconciliation stock

`posting` · trigger `on_cancel` · applies to Item Standard Cost, Stock Reconciliation · confidence high

Build a cancellation row per item and an extra noncurrent row when both old and new tracking bundles exist. Negate the floating amount difference. For value adjustments use zero movement, the original quantity on both sides, original valuation and original amount. Otherwise for nonzero current quantity on the current bundle use its negative as movement, restore original quantity and rate, retain row quantity as previous balance and attach the original bundle. In other cases send row quantity as movement with zero closing quantity and the row bundle and rate. Reverse the row sequence before posting with explicit negative stock allowance or integer Stock Settings `allow_negative_stock`.

**Conditions**

- Build a cancellation row per item and an extra noncurrent row when both old and new tracking bundles exist.
- For value adjustments use zero movement, the original quantity on both sides, original valuation and original amount.
- Otherwise for nonzero current quantity on the current bundle use its negative as movement, restore original quantity and rate, retain row quantity as previous balance and attach the original bundle.
- Reverse the row sequence before posting with explicit negative stock allowance or integer Stock Settings `allow_negative_stock`.
- In other cases send row quantity as movement with zero closing quantity and the row bundle and rate.

**Steps**

1. Build a cancellation row per item and an extra noncurrent row when both old and new tracking bundles exist.
2. Negate the floating amount difference.
3. For value adjustments use zero movement, the original quantity on both sides, original valuation and original amount.
4. Otherwise for nonzero current quantity on the current bundle use its negative as movement, restore original quantity and rate, retain row quantity as previous balance and attach the original bundle.
5. In other cases send row quantity as movement with zero closing quantity and the row bundle and rate.
6. Reverse the row sequence before posting with explicit negative stock allowance or integer Stock Settings `allow_negative_stock`.

**Settings**

- Reverse the row sequence before posting with explicit negative stock allowance or integer Stock Settings `allow_negative_stock`.

**Edge cases**

- Build a cancellation row per item and an extra noncurrent row when both old and new tracking bundles exist.
- For value adjustments use zero movement, the original quantity on both sides, original valuation and original amount.
- Otherwise for nonzero current quantity on the current bundle use its negative as movement, restore original quantity and rate, retain row quantity as previous balance and attach the original bundle.
- In other cases send row quantity as movement with zero closing quantity and the row bundle and rate.
- Reverse the row sequence before posting with explicit negative stock allowance or integer Stock Settings `allow_negative_stock`.

**Formula**

Restored stock value on the current bundle equals restored quantity times restored rate.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Restored warehouse balance | Reconciled balance | Negated amount difference in stock valuation units. | This is the cancellation movement. |

**Evidence** [item_standard_cost.py L211–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L211-L227) `ItemStandardCost.on_cancel`; [stock_reconciliation.py L1251–1274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1251-L1274) `StockReconciliation.get_sle_for_items`; [stock_reconciliation.py L1285–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1285-L1302) `StockReconciliation.make_sle_on_cancel`

**Tests cited** `TestItemStandardCost.test_cancel_reverses_revaluation`, `TestItemStandardCost.test_opening_reconciliation_cancel_cancels_standard_cost`

---

<a id="e-stk-item-484"></a>

### E-STK-ITEM-484 · Reconciliation inventory side

`defaulting` · trigger `called-by:get_inventory_account_dict` · applies to Stock Reconciliation, Item Standard Cost · confidence high

When Company `enable_item_wise_inventory_account` is active, merge mappings from items, packed items, supplied items and stock items in order. Prefer a populated raw material code to item code, skipping missing and already mapped codes within each table. Use the inventory account and currency of the first populated item, group or brand default for this company. Reject a missing item mapping and request an inventory default for the item, group or brand. Otherwise use the company warehouse map in [E-STK-ITEM-202](/kb/rules/e-stk-item-2/#e-stk-item-202), preferring row to header warehouse and resolving and caching account and currency on a miss when error reporting is enabled. Reject remaining unassigned company warehouses and request warehouse or company inventory coverage.

**Conditions**

- When Company `enable_item_wise_inventory_account` is active, merge mappings from items, packed items, supplied items and stock items in order.
- Prefer a populated raw material code to item code, skipping missing and already mapped codes within each table.
- Use the inventory account and currency of the first populated item, group or brand default for this company.
- Reject a missing item mapping and request an inventory default for the item, group or brand.
- Otherwise use the company warehouse map in [E-STK-ITEM-202](/kb/rules/e-stk-item-2/#e-stk-item-202), preferring row to header warehouse and resolving and caching account and currency on a miss when error reporting is enabled.
- Reject remaining unassigned company warehouses and request warehouse or company inventory coverage.

**Steps**

1. When Company `enable_item_wise_inventory_account` is active, merge mappings from items, packed items, supplied items and stock items in order.
2. Prefer a populated raw material code to item code, skipping missing and already mapped codes within each table.
3. Use the inventory account and currency of the first populated item, group or brand default for this company.
4. Reject a missing item mapping and request an inventory default for the item, group or brand.
5. Otherwise use the company warehouse map in [E-STK-ITEM-202](/kb/rules/e-stk-item-2/#e-stk-item-202), preferring row to header warehouse and resolving and caching account and currency on a miss when error reporting is enabled.
6. Reject remaining unassigned company warehouses and request warehouse or company inventory coverage.

**Refused when**

- Reject a missing item mapping and request an inventory default for the item, group or brand.
- Reject remaining unassigned company warehouses and request warehouse or company inventory coverage.

**Edge cases**

- Prefer a populated raw material code to item code, skipping missing and already mapped codes within each table.
- Reject a missing item mapping and request an inventory default for the item, group or brand.
- Otherwise use the company warehouse map in [E-STK-ITEM-202](/kb/rules/e-stk-item-2/#e-stk-item-202), preferring row to header warehouse and resolving and caching account and currency on a miss when error reporting is enabled.

**Evidence** [item_standard_cost.py L229–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L229-L260) `ItemStandardCost.create_revaluation_entry`; [item.py L2127–2158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2127-L2158) `create_opening_stock_reconciliation`; [stock_controller.py L302–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L302-L311) `StockController.get_item_wise_inventory_account_map`; [stock_controller.py L313–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L313-L315) `StockController.use_item_inventory_account`; [stock_controller.py L327–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L368) `StockController.get_inventory_account_dict`; [stock_controller.py L370–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L370-L374) `StockController.get_inventory_account_map`; [stock_controller.py L3644–3687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3644-L3687) `get_item_wise_inventory_account_map`; [stock_controller.py L1137–1144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1137-L1144) `StockController.get_gl_entries`

---

<a id="e-stk-item-485"></a>

### E-STK-ITEM-485 · Reconciliation accounting pair

`posting` · trigger `on_submit` · applies to Stock Reconciliation, Item Standard Cost · confidence high

Generate accounting entries on submission when stock items or packed rows need perpetual inventory mapping, provisional nonstock accounting is enabled or a fixed asset row exists. Reject a missing reconciliation cost center and request one. Group uncancelled stock entries for voucher type and number by voucher detail. Set opening status from stored Opening Stock purpose and use the reconciliation expense account and cost center. Reject missing expense account when posting an inventory amount and ask for an account. For each mapped entry debit inventory by the signed stock value difference rounded to the request-cached GL Entry `debit_in_account_currency` precision and debit the expense account by the negative of that rounded amount. Supply inventory account currency and prefer ledger project then row project then voucher project. On cancellation cancel any exchange gain or loss journal unless reposting and reverse by voucher type and number if accounting rows exist.

**Conditions**

- Generate accounting entries on submission when stock items or packed rows need perpetual inventory mapping, provisional nonstock accounting is enabled or a fixed asset row exists.
- Reject a missing reconciliation cost center and request one.
- Group uncancelled stock entries for voucher type and number by voucher detail.
- Reject missing expense account when posting an inventory amount and ask for an account.
- For each mapped entry debit inventory by the signed stock value difference rounded to the request-cached GL Entry `debit_in_account_currency` precision and debit the expense account by the negative of that rounded amount.
- On cancellation cancel any exchange gain or loss journal unless reposting and reverse by voucher type and number if accounting rows exist.

**Steps**

1. Generate accounting entries on submission when stock items or packed rows need perpetual inventory mapping, provisional nonstock accounting is enabled or a fixed asset row exists.
2. Reject a missing reconciliation cost center and request one.
3. Group uncancelled stock entries for voucher type and number by voucher detail.
4. Set opening status from stored Opening Stock purpose and use the reconciliation expense account and cost center.
5. Reject missing expense account when posting an inventory amount and ask for an account.
6. For each mapped entry debit inventory by the signed stock value difference rounded to the request-cached GL Entry `debit_in_account_currency` precision and debit the expense account by the negative of that rounded amount.
7. Supply inventory account currency and prefer ledger project then row project then voucher project.
8. On cancellation cancel any exchange gain or loss journal unless reposting and reverse by voucher type and number if accounting rows exist.

**Refused when**

- Reject a missing reconciliation cost center and request one.
- Reject missing expense account when posting an inventory amount and ask for an account.

**Edge cases**

- Reject a missing reconciliation cost center and request one.
- Reject missing expense account when posting an inventory amount and ask for an account.
- For each mapped entry debit inventory by the signed stock value difference rounded to the request-cached GL Entry `debit_in_account_currency` precision and debit the expense account by the negative of that rounded amount.
- On cancellation cancel any exchange gain or loss journal unless reposting and reverse by voucher type and number if accounting rows exist.

**Formula**

Inventory debit equals rounded stock value difference. The other signed debit is its negative.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Inventory account for a gain | Reconciliation difference account for a gain | Signed stock value change at ledger debit precision, with inventory account currency passed separately. A loss reverses the roles. | Reverse the voucher if ledger rows exist. |

**Evidence** [item_standard_cost.py L229–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L229-L260) `ItemStandardCost.create_revaluation_entry`; [item.py L2127–2158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2127-L2158) `create_opening_stock_reconciliation`; [stock_reconciliation.py L159–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L159-L165) `StockReconciliation.on_submit`; [stock_reconciliation.py L1332–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1332-L1336) `StockReconciliation.get_gl_entries`; [stock_controller.py L376–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L403) `StockController.make_gl_entries`; [stock_controller.py L1011–1084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1011-L1084) `StockController.get_gl_entries`; [stock_controller.py L1234–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1234-L1238) `StockController.get_debit_field_precision`; [stock_controller.py L1240–1256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1240-L1256) `StockController.get_voucher_details`; [stock_controller.py L1292–1322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1292-L1322) `StockController.get_stock_ledger_details`; [stock_controller.py L1324–1332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1324-L1332) `StockController.check_expense_account`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `StockController.make_gl_entries_on_cancel`; [stock_reconciliation.py L251–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L251-L255) `StockReconciliation.on_cancel`

**Tests cited** `TestItemStandardCost.test_rate_change_revalues_on_hand_stock`, `TestItemStandardCost.test_cancel_reverses_revaluation`

---

<a id="e-stk-item-486"></a>

### E-STK-ITEM-486 · Additional capitalized expense pair

`posting` · trigger `on_submit` · applies to Stock Reconciliation, Item Standard Cost · confidence high

When Accounts Settings `book_stock_expense_gl_entries` is enabled for the reconciliation, skip opening rows and rows without ledger matches. Round the sum of floating stock value differences per detail to GL Entry `debit_in_account_currency` precision. Skip a zero amount or nonstock item, using the row item or first ledger item. Cache both accounts together for this request, replacing the pair from item with group then brand only while the main account is missing, then filling each missing account from Company. Reject either unresolved account and identify the required field, company and item. Debit the expense added to stock account by the signed amount and its contra by the opposite, with row or company cost center and row or voucher project. Reverse with the voucher.

**Conditions**

- When Accounts Settings `book_stock_expense_gl_entries` is enabled for the reconciliation, skip opening rows and rows without ledger matches.
- Skip a zero amount or nonstock item, using the row item or first ledger item.
- Cache both accounts together for this request, replacing the pair from item with group then brand only while the main account is missing, then filling each missing account from Company.
- Reject either unresolved account and identify the required field, company and item.
- Debit the expense added to stock account by the signed amount and its contra by the opposite, with row or company cost center and row or voucher project.
- Reverse with the voucher.

**Steps**

1. When Accounts Settings `book_stock_expense_gl_entries` is enabled for the reconciliation, skip opening rows and rows without ledger matches.
2. Round the sum of floating stock value differences per detail to GL Entry `debit_in_account_currency` precision.
3. Skip a zero amount or nonstock item, using the row item or first ledger item.
4. Cache both accounts together for this request, replacing the pair from item with group then brand only while the main account is missing, then filling each missing account from Company.
5. Reject either unresolved account and identify the required field, company and item.
6. Debit the expense added to stock account by the signed amount and its contra by the opposite, with row or company cost center and row or voucher project.
7. Reverse with the voucher.

**Settings**

- When Accounts Settings `book_stock_expense_gl_entries` is enabled for the reconciliation, skip opening rows and rows without ledger matches.

**Refused when**

- Reject either unresolved account and identify the required field, company and item.

**Edge cases**

- Skip a zero amount or nonstock item, using the row item or first ledger item.
- Cache both accounts together for this request, replacing the pair from item with group then brand only while the main account is missing, then filling each missing account from Company.

**Formula**

The amount equals the rounded sum of stock value changes for one detail.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Expenses added to stock for a gain | Corresponding contra for a gain | Signed sum of stock value changes at debit precision. A loss reverses the roles. | Reverse with the voucher. |

**Evidence** [item_standard_cost.py L229–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L229-L260) `ItemStandardCost.create_revaluation_entry`; [stock_reconciliation.py L74–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L74-L74) `<module>`; [stock_controller.py L1146–1151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1146-L1151) `StockController.get_gl_entries`; [stock_controller.py L1153–1159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1153-L1159) `StockController.book_stock_expense_enabled`; [stock_controller.py L1161–1181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1161-L1181) `StockController.append_expenses_added_to_stock_entries`; [stock_controller.py L1183–1232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1183-L1232) `StockController.append_expenses_added_to_stock_pair`; [stock_controller.py L1234–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1234-L1238) `StockController.get_debit_field_precision`; [stock_controller.py L3690–3714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3690-L3714) `get_expenses_added_to_stock_accounts`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `StockController.make_gl_entries_on_cancel`; [stock_controller.py L376–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L378) `StockController.make_gl_entries`; [stock_reconciliation.py L251–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L251-L255) `StockReconciliation.on_cancel`

---

<a id="e-stk-item-487"></a>

### E-STK-ITEM-487 · Company grant expansion

`permission` · trigger `called-by:get_allowed_companies` · applies to Item, Customer, Supplier · confidence high

Use the session user if no user was specified. Missing users, Administrator and Guest have no permission map. Reuse a nonnull cached map per user or group every matching User Permission by allowed type, retaining value, scope, default flag and descendant restriction. For a known nested set type that permits descendants also add all descendants under the same scope as nondefaults without hiding descendants. Cache the result after a successful read. A database query error leaves the accumulated result available. For Company return only values whose scope is empty or matches the requested master type. No such values means unrestricted.

**Conditions**

- Use the session user if no user was specified.
- For a known nested set type that permits descendants also add all descendants under the same scope as nondefaults without hiding descendants.
- Cache the result after a successful read.
- For Company return only values whose scope is empty or matches the requested master type.
- Missing users, Administrator and Guest have no permission map.

**Steps**

1. Use the session user if no user was specified.
2. Missing users, Administrator and Guest have no permission map.
3. Reuse a nonnull cached map per user or group every matching User Permission by allowed type, retaining value, scope, default flag and descendant restriction.
4. For a known nested set type that permits descendants also add all descendants under the same scope as nondefaults without hiding descendants.
5. Cache the result after a successful read.
6. A database query error leaves the accumulated result available.
7. For Company return only values whose scope is empty or matches the requested master type.
8. No such values means unrestricted.

**Edge cases**

- Use the session user if no user was specified.
- Missing users, Administrator and Guest have no permission map.
- For Company return only values whose scope is empty or matches the requested master type.
- No such values means unrestricted.

**Evidence** [company_restriction.py L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L69) `get_allowed_companies`; [user_permission.py L95–152](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L95-L152) `get_user_permissions`; [permissions.py L809–811](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L809-L811) `get_allowed_docs_for_doctype`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`

---

<a id="e-stk-item-488"></a>

### E-STK-ITEM-488 · Warehouse permission scope

`permission` · trigger `called-by:get_accessible_warehouse` · applies to Warehouse · confidence high

The default picker skips permission filtering when there are no Warehouse grants. A full user permission test on a loaded warehouse passes without user restrictions. Otherwise a nonempty set of grants applicable to this type must contain the warehouse name. Check link fields of the warehouse and all children including computed ones, ignoring fields marked `ignore_user_permissions` and link types lacking grants. Skip empty links unless System Settings `apply_strict_user_permissions` is active. If a linked type has a nonempty set of values applicable globally or to the parent type, the text value must belong to that set. On failure skip a default candidate or deny the required warehouse permission check at the endpoint.

**Conditions**

- The default picker skips permission filtering when there are no Warehouse grants.
- A full user permission test on a loaded warehouse passes without user restrictions.
- Skip empty links unless System Settings `apply_strict_user_permissions` is active.
- If a linked type has a nonempty set of values applicable globally or to the parent type, the text value must belong to that set.
- On failure skip a default candidate or deny the required warehouse permission check at the endpoint.
- Otherwise a nonempty set of grants applicable to this type must contain the warehouse name.

**Steps**

1. The default picker skips permission filtering when there are no Warehouse grants.
2. A full user permission test on a loaded warehouse passes without user restrictions.
3. Otherwise a nonempty set of grants applicable to this type must contain the warehouse name.
4. Check link fields of the warehouse and all children including computed ones, ignoring fields marked `ignore_user_permissions` and link types lacking grants.
5. Skip empty links unless System Settings `apply_strict_user_permissions` is active.
6. If a linked type has a nonempty set of values applicable globally or to the parent type, the text value must belong to that set.
7. On failure skip a default candidate or deny the required warehouse permission check at the endpoint.

**Settings**

- Skip empty links unless System Settings `apply_strict_user_permissions` is active.

**Refused when**

- On failure skip a default candidate or deny the required warehouse permission check at the endpoint.

**Edge cases**

- The default picker skips permission filtering when there are no Warehouse grants.
- Otherwise a nonempty set of grants applicable to this type must contain the warehouse name.
- Skip empty links unless System Settings `apply_strict_user_permissions` is active.

**Evidence** [get_item_details.py L865–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L865-L875) `get_accessible_warehouse`; [get_item_details.py L95–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L95-L101) `get_item_details`; [__init__.py L235–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L235-L237) `require_user_permission`; [__init__.py L240–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L240-L252) `_is_within_user_permissions`; [permissions.py L355–415](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L355-L415) `has_user_permission`; [permissions.py L420–493](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L420-L493) `has_user_permission`; [permissions.py L809–811](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L809-L811) `get_allowed_docs_for_doctype`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`

---

<a id="e-stk-item-489"></a>

### E-STK-ITEM-489 · Repost merged warehouses

`state` · trigger `after_rename` · applies to Item, Bin · confidence high

For a full warehouse rebuild request valuation reposting from 1900-01-01 at 00:01 with the local zero rate and negative stock parameters defaulting to false. In bin-only mode skip that request and take actual quantity from the latest uncancelled matching item and warehouse ledger entry ordered by descending posting timestamp then creation, defaulting to zero. For a populated item and warehouse unless limited to actuals, compute sales reservations, requests, orders and planned production. Compare fields as floats and update only changes, setting modification time and recomputing projected quantity in the same update with changed values and null remaining inputs treated as zero. Clear bin cache after writing.

**Conditions**

- For a full warehouse rebuild request valuation reposting from 1900-01-01 at 00:01 with the local zero rate and negative stock parameters defaulting to false.
- In bin-only mode skip that request and take actual quantity from the latest uncancelled matching item and warehouse ledger entry ordered by descending posting timestamp then creation, defaulting to zero.
- For a populated item and warehouse unless limited to actuals, compute sales reservations, requests, orders and planned production.
- Compare fields as floats and update only changes, setting modification time and recomputing projected quantity in the same update with changed values and null remaining inputs treated as zero.
- Clear bin cache after writing.

**Steps**

1. For a full warehouse rebuild request valuation reposting from 1900-01-01 at 00:01 with the local zero rate and negative stock parameters defaulting to false.
2. In bin-only mode skip that request and take actual quantity from the latest uncancelled matching item and warehouse ledger entry ordered by descending posting timestamp then creation, defaulting to zero.
3. For a populated item and warehouse unless limited to actuals, compute sales reservations, requests, orders and planned production.
4. Compare fields as floats and update only changes, setting modification time and recomputing projected quantity in the same update with changed values and null remaining inputs treated as zero.
5. Clear bin cache after writing.

**Edge cases**

- For a full warehouse rebuild request valuation reposting from 1900-01-01 at 00:01 with the local zero rate and negative stock parameters defaulting to false.
- In bin-only mode skip that request and take actual quantity from the latest uncancelled matching item and warehouse ledger entry ordered by descending posting timestamp then creation, defaulting to zero.
- Compare fields as floats and update only changes, setting modification time and recomputing projected quantity in the same update with changed values and null remaining inputs treated as zero.

**Evidence** [item.py L893–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L893-L900) `Item.recalculate_bin_qty`; [stock_balance.py L45–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L45-L66) `repost_stock`; [stock_balance.py L69–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L69-L79) `repost_actual_qty`; [stock_balance.py L82–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L82-L91) `get_balance_qty_from_sle`; [stock_balance.py L279–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L279-L289) `update_bin_qty`; [bin.py L241–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L241-L249) `update_bin_columns`; [bin.py L252–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L252-L263) `get_projected_qty_term`; [bin.py L12–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L12-L18) `<module>`

**Tests cited** `TestItem.test_merge_keeps_the_target_bin_reservations`, `TestItem.test_merge_keeps_the_source_demand_in_other_warehouses`, `TestItem.test_item_merging`

---

<a id="e-stk-item-490"></a>

### E-STK-ITEM-490 · Merged sales demand

`calculation` · trigger `after_rename` · applies to Item, Bin · confidence high

Combine distinct packed and direct rows for the item and warehouse on submitted Sales Orders excluding On Hold and Closed. Take packed quantity for components differing from the parent item and stock quantity for direct lines. Exclude supplier deliveries, accepting null as off on direct rows and on the packed parent quantity lookup but requiring explicit off for packed parent delivered and returned amounts. Include only order quantities at least as large as delivered quantities. Selling Settings `dont_reserve_sales_order_qty_on_sales_return` additionally deducts returned quantity from undelivered demand before flooring at zero. Convert the sum to a floating quantity or zero. There is no explicit zero divisor guard.

**Conditions**

- Combine distinct packed and direct rows for the item and warehouse on submitted Sales Orders excluding On Hold and Closed.
- Take packed quantity for components differing from the parent item and stock quantity for direct lines.
- Exclude supplier deliveries, accepting null as off on direct rows and on the packed parent quantity lookup but requiring explicit off for packed parent delivered and returned amounts.
- Include only order quantities at least as large as delivered quantities.
- Selling Settings `dont_reserve_sales_order_qty_on_sales_return` additionally deducts returned quantity from undelivered demand before flooring at zero.

**Steps**

1. Combine distinct packed and direct rows for the item and warehouse on submitted Sales Orders excluding On Hold and Closed.
2. Take packed quantity for components differing from the parent item and stock quantity for direct lines.
3. Exclude supplier deliveries, accepting null as off on direct rows and on the packed parent quantity lookup but requiring explicit off for packed parent delivered and returned amounts.
4. Include only order quantities at least as large as delivered quantities.
5. Selling Settings `dont_reserve_sales_order_qty_on_sales_return` additionally deducts returned quantity from undelivered demand before flooring at zero.
6. Convert the sum to a floating quantity or zero. There is no explicit zero divisor guard.

**Settings**

- Selling Settings `dont_reserve_sales_order_qty_on_sales_return` additionally deducts returned quantity from undelivered demand before flooring at zero.

**Edge cases**

- Exclude supplier deliveries, accepting null as off on direct rows and on the packed parent quantity lookup but requiring explicit off for packed parent delivered and returned amounts.
- Selling Settings `dont_reserve_sales_order_qty_on_sales_return` additionally deducts returned quantity from undelivered demand before flooring at zero.
- Convert the sum to a floating quantity or zero.
- There is no explicit zero divisor guard.

**Porting notes**

- The aggregate relies on database division semantics if the order quantity is zero.

**Formula**

Reserved quantity equals the sum of each component or stock quantity times the nonnegative outstanding order quantity divided by order quantity.

**Evidence** [item.py L893–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L893-L897) `Item.recalculate_bin_qty`; [stock_balance.py L56–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L56-L62) `repost_stock`; [stock_balance.py L94–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L94-L152) `get_reserved_qty`

**Tests cited** `TestItem.test_merge_keeps_the_target_bin_reservations`, `TestItem.test_merge_keeps_the_source_demand_in_other_warehouses`

---

<a id="e-stk-item-491"></a>

### E-STK-ITEM-491 · Outstanding requests after merge

`calculation` · trigger `after_rename` · applies to Item, Bin · confidence high

For the given item and warehouse on submitted requests other than Stopped include only stock quantity greater than ordered quantity. Add remaining quantities for Purchase, Manufacture, Customer Provided, Material Transfer and Subcontracting, subtract them for Material Issue and ignore other types. Treat missing sums as zero.

**Conditions**

- For the given item and warehouse on submitted requests other than Stopped include only stock quantity greater than ordered quantity.
- Add remaining quantities for Purchase, Manufacture, Customer Provided, Material Transfer and Subcontracting, subtract them for Material Issue and ignore other types.
- Treat missing sums as zero.

**Steps**

1. For the given item and warehouse on submitted requests other than Stopped include only stock quantity greater than ordered quantity.
2. Add remaining quantities for Purchase, Manufacture, Customer Provided, Material Transfer and Subcontracting, subtract them for Material Issue and ignore other types.
3. Treat missing sums as zero.

**Edge cases**

- Treat missing sums as zero.

**Formula**

Requested balance equals inbound sum of stock quantity less ordered quantity minus corresponding issue sum.

**Evidence** [item.py L893–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L893-L897) `Item.recalculate_bin_qty`; [stock_balance.py L56–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L56-L62) `repost_stock`; [stock_balance.py L155–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L155-L181) `get_indented_qty`

---

<a id="e-stk-item-492"></a>

### E-STK-ITEM-492 · Outstanding orders after merge

`calculation` · trigger `after_rename` · applies to Item, Bin · confidence high

Sum submitted Purchase Order and Subcontracting Order quantities for the item and warehouse where ordered exceeds received. Exclude Closed on both, Delivered on purchases and Completed on subcontracting. Exclude supplier deliveries on purchases, treating null as off. Only for whole-number stock units apply database rounding to each converted remainder at Bin ordered quantity precision before summing. Add both floating totals, treating missing values as zero.

**Conditions**

- Sum submitted Purchase Order and Subcontracting Order quantities for the item and warehouse where ordered exceeds received.
- Only for whole-number stock units apply database rounding to each converted remainder at Bin ordered quantity precision before summing.
- Add both floating totals, treating missing values as zero.

**Steps**

1. Sum submitted Purchase Order and Subcontracting Order quantities for the item and warehouse where ordered exceeds received.
2. Exclude Closed on both, Delivered on purchases and Completed on subcontracting.
3. Exclude supplier deliveries on purchases, treating null as off.
4. Only for whole-number stock units apply database rounding to each converted remainder at Bin ordered quantity precision before summing.
5. Add both floating totals, treating missing values as zero.

**Edge cases**

- Exclude supplier deliveries on purchases, treating null as off.
- Add both floating totals, treating missing values as zero.

**Porting notes**

- Match database rounding on the stored numeric type.

**Formula**

Each stock remainder equals ordered less received quantity multiplied by conversion factor. 

**Evidence** [item.py L893–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L893-L897) `Item.recalculate_bin_qty`; [stock_balance.py L56–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L56-L62) `repost_stock`; [stock_balance.py L184–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L184-L192) `get_ordered_qty`; [stock_balance.py L195–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L195-L198) `get_whole_number_qty_precision`; [stock_balance.py L201–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L201-L227) `get_purchase_order_qty`; [stock_balance.py L230–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L230-L255) `get_subcontracting_order_qty`

---

<a id="e-stk-item-493"></a>

### E-STK-ITEM-493 · Planned output after merge

`calculation` · trigger `after_rename` · applies to Item, Bin · confidence high

Use submitted Work Orders for the finished item and finished goods warehouse except Stopped, Completed or Closed. For completion based on Manufactured Qty count no process loss, otherwise deduct process loss. Sum strictly positive remainders as a floating total or zero.

**Conditions**

- Use submitted Work Orders for the finished item and finished goods warehouse except Stopped, Completed or Closed.
- For completion based on Manufactured Qty count no process loss, otherwise deduct process loss.

**Steps**

1. Use submitted Work Orders for the finished item and finished goods warehouse except Stopped, Completed or Closed.
2. For completion based on Manufactured Qty count no process loss, otherwise deduct process loss.
3. Sum strictly positive remainders as a floating total or zero.

**Edge cases**

- For completion based on Manufactured Qty count no process loss, otherwise deduct process loss.
- Sum strictly positive remainders as a floating total or zero.

**Formula**

Planned output equals the sum of positive order quantity less produced quantity less counted process loss.

**Evidence** [item.py L893–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L893-L897) `Item.recalculate_bin_qty`; [stock_balance.py L56–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L56-L62) `repost_stock`; [stock_balance.py L258–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L258-L276) `get_planned_qty`; [work_order.py L3978–3979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3978-L3979) `counted_process_loss_qty`

---

<a id="e-stk-item-494"></a>

### E-STK-ITEM-494 · Concurrent bin creation

`state` · trigger `after_rename` · applies to Item, Bin · confidence high

Resolve a unique bin by item and warehouse. If missing, create one with permission checks bypassed under a savepoint. On a uniqueness conflict roll back only to that savepoint and use the latest matching bin. Reservation rebuilding loads the resolved bin before applying the three updates.

**Conditions**

- If missing, create one with permission checks bypassed under a savepoint.
- On a uniqueness conflict roll back only to that savepoint and use the latest matching bin.
- Reservation rebuilding loads the resolved bin before applying the three updates.

**Steps**

1. Resolve a unique bin by item and warehouse.
2. If missing, create one with permission checks bypassed under a savepoint.
3. On a uniqueness conflict roll back only to that savepoint and use the latest matching bin.
4. Reservation rebuilding loads the resolved bin before applying the three updates.

**Edge cases**

- If missing, create one with permission checks bypassed under a savepoint.

**Evidence** [item.py L1669–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1669-L1675) `rebuild_bin_reservations`; [utils.py L312–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L312-L319) `get_bin`; [utils.py L322–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L322-L328) `get_or_make_bin`; [utils.py L359–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L359-L372) `_create_bin`; [bin.py L219–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L219-L220) `on_doctype_update`

**Tests cited** `TestItem.test_merge_keeps_the_target_bin_reservations`, `TestItem.test_merge_keeps_the_source_demand_in_other_warehouses`

---

<a id="e-stk-item-495"></a>

### E-STK-ITEM-495 · Subcontract reservations after merge

`calculation` · trigger `after_rename` · applies to Item, Bin · confidence high

For the default Subcontracting Order path group supplied material rows by submitted nonclosed order with receipt percentage below 100, matching raw item and reserve warehouse. Subtract summed supplied quantities from summed requirements with nulls counted as zero. Floor each order difference separately at zero before summing. Write the reservation then refresh and write projected quantity, updating modification time.

**Conditions**

- For the default Subcontracting Order path group supplied material rows by submitted nonclosed order with receipt percentage below 100, matching raw item and reserve warehouse.
- Subtract summed supplied quantities from summed requirements with nulls counted as zero.
- Floor each order difference separately at zero before summing.

**Steps**

1. For the default Subcontracting Order path group supplied material rows by submitted nonclosed order with receipt percentage below 100, matching raw item and reserve warehouse.
2. Subtract summed supplied quantities from summed requirements with nulls counted as zero.
3. Floor each order difference separately at zero before summing.
4. Write the reservation then refresh and write projected quantity, updating modification time.

**Edge cases**

- Subtract summed supplied quantities from summed requirements with nulls counted as zero.
- Floor each order difference separately at zero before summing.

**Formula**

Reservation equals the sum of nonnegative per-order shortfalls.

**Evidence** [item.py L1669–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1669-L1675) `rebuild_bin_reservations`; [bin.py L164–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L164-L205) `Bin.update_reserved_qty_for_sub_contracting`

---

<a id="e-stk-item-496"></a>

### E-STK-ITEM-496 · Reserved physical stock after merge

`calculation` · trigger `after_rename` · applies to Item, Bin · confidence high

Use submitted Stock Reservation Entry rows for the item with delivered below reserved, filtering by warehouse when supplied. Group by item and warehouse and take the first sum or zero. Write the floating result to reserved stock with updated modification time. The aggregation has no lower clamp.

**Conditions**

- Use submitted Stock Reservation Entry rows for the item with delivered below reserved, filtering by warehouse when supplied.
- Write the floating result to reserved stock with updated modification time.

**Steps**

1. Use submitted Stock Reservation Entry rows for the item with delivered below reserved, filtering by warehouse when supplied.
2. Group by item and warehouse and take the first sum or zero.
3. Write the floating result to reserved stock with updated modification time.
4. The aggregation has no lower clamp.

**Edge cases**

- Group by item and warehouse and take the first sum or zero.
- The aggregation has no lower clamp.

**Formula**

Reserved stock equals the sum of reserved less delivered, transferred and consumed quantities.

**Evidence** [item.py L1669–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1669-L1675) `rebuild_bin_reservations`; [bin.py L207–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L207-L216) `Bin.update_reserved_stock`; [stock_reservation_entry.py L1008–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1008-L1028) `get_sre_reserved_qty_for_item_and_warehouse`

---

<a id="e-stk-item-497"></a>

### E-STK-ITEM-497 · Work order reservations after merge

`calculation` · trigger `after_rename` · applies to Item, Bin · confidence high

Match submitted Work Order materials for the item and source warehouse except Stopped, Completed and Closed. When completion uses Manufactured Qty and loss is positive scale the requirement by order quantity plus loss divided by order quantity and round upward for whole stock units. Otherwise use the original requirement. Exclude rows made by an earlier indexed operation on that order and require target demand above either transferred or consumed quantity. Deduct transferred quantity when transfers are required or consumed quantity when skipped. Cap each remainder at demand less subcontracted quantity and floor at zero. Persist the floating sum or zero before refreshing plan reservations and projection.

**Conditions**

- Match submitted Work Order materials for the item and source warehouse except Stopped, Completed and Closed.
- When completion uses Manufactured Qty and loss is positive scale the requirement by order quantity plus loss divided by order quantity and round upward for whole stock units.
- Otherwise use the original requirement.
- Exclude rows made by an earlier indexed operation on that order and require target demand above either transferred or consumed quantity.
- Deduct transferred quantity when transfers are required or consumed quantity when skipped.
- Persist the floating sum or zero before refreshing plan reservations and projection.

**Steps**

1. Match submitted Work Order materials for the item and source warehouse except Stopped, Completed and Closed.
2. When completion uses Manufactured Qty and loss is positive scale the requirement by order quantity plus loss divided by order quantity and round upward for whole stock units.
3. Otherwise use the original requirement.
4. Exclude rows made by an earlier indexed operation on that order and require target demand above either transferred or consumed quantity.
5. Deduct transferred quantity when transfers are required or consumed quantity when skipped.
6. Cap each remainder at demand less subcontracted quantity and floor at zero.
7. Persist the floating sum or zero before refreshing plan reservations and projection.

**Edge cases**

- Otherwise use the original requirement.
- Cap each remainder at demand less subcontracted quantity and floor at zero.
- Persist the floating sum or zero before refreshing plan reservations and projection.

**Formula**

Contribution equals the greater of zero and the lesser of remaining demand and demand less subcontracted quantity.

**Evidence** [item.py L1669–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1669-L1675) `rebuild_bin_reservations`; [bin.py L148–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L148-L162) `Bin.update_reserved_qty_for_production`; [work_order.py L4406–4461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4406-L4461) `get_reserved_qty_for_production`; [work_order.py L4464–4478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4464-L4478) `_target_required_qty`; [work_order.py L4481–4492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4481-L4492) `_earlier_operation_making_item`

---

<a id="e-stk-item-498"></a>

### E-STK-ITEM-498 · Production plan reservations after merge

`calculation` · trigger `after_rename` · applies to Item, Bin · confidence high

For submitted plans other than Completed and Closed group item requirements by plan and warehouse. Add material request plan bill requirements and In House subassembly requirements by finished warehouse. Separately sum item requirements from submitted work orders on those plans with nonempty source warehouses, without a status filter. Per plan subtract matching warehouse work demand with a floor of zero. If any remainder exists distribute unmatched work demand proportionally across these remainders capped at the total remaining. Sum the chosen warehouse results across plans. Without plan demand leave an already empty reservation alone, otherwise store the floating result or zero and defer projection to the caller.

**Conditions**

- For submitted plans other than Completed and Closed group item requirements by plan and warehouse.
- Add material request plan bill requirements and In House subassembly requirements by finished warehouse.
- Separately sum item requirements from submitted work orders on those plans with nonempty source warehouses, without a status filter.
- If any remainder exists distribute unmatched work demand proportionally across these remainders capped at the total remaining.
- Without plan demand leave an already empty reservation alone, otherwise store the floating result or zero and defer projection to the caller.
- Per plan subtract matching warehouse work demand with a floor of zero.

**Steps**

1. For submitted plans other than Completed and Closed group item requirements by plan and warehouse.
2. Add material request plan bill requirements and In House subassembly requirements by finished warehouse.
3. Separately sum item requirements from submitted work orders on those plans with nonempty source warehouses, without a status filter.
4. Per plan subtract matching warehouse work demand with a floor of zero.
5. If any remainder exists distribute unmatched work demand proportionally across these remainders capped at the total remaining.
6. Sum the chosen warehouse results across plans.
7. Without plan demand leave an already empty reservation alone, otherwise store the floating result or zero and defer projection to the caller.

**Edge cases**

- Per plan subtract matching warehouse work demand with a floor of zero.
- Without plan demand leave an already empty reservation alone, otherwise store the floating result or zero and defer projection to the caller.

**Formula**

Unmatched demand equals total work demand minus total plan demand plus total remaining, capped at total remaining. Each warehouse retains its remainder multiplied by one minus unmatched demand divided by total remaining, or zero when none remains.

**Evidence** [item.py L1669–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1669-L1675) `rebuild_bin_reservations`; [bin.py L112–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L112-L137) `Bin.update_reserved_qty_for_production_plan`; [bin.py L148–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L148-L162) `Bin.update_reserved_qty_for_production`; [production_plan.py L2992–3004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2992-L3004) `get_reserved_qty_for_production_plan`; [production_plan.py L3007–3019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3007-L3019) `_get_remaining_reserved_qty`; [production_plan.py L3022–3025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3022-L3025) `_get_plan_reservations`; [production_plan.py L3028–3042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3028-L3042) `_get_material_request_plan_query`; [production_plan.py L3045–3063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3045-L3063) `_get_sub_assembly_plan_query`; [production_plan.py L3066–3067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3066-L3067) `_is_open_plan`; [production_plan.py L3070–3090](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3070-L3090) `_get_work_order_reservations`; [production_plan.py L3093–3098](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3093-L3098) `_group_by_plan_and_warehouse`

---

<a id="e-stk-item-499"></a>

### E-STK-ITEM-499 · Final merged projection

`calculation` · trigger `after_rename` · applies to Item, Bin · confidence high

Refresh projected stock after subcontract reservation and again after work order and plan reservation. Use floating quantities throughout with no explicit rounding. The separately written physical stock reservation does not enter this projection. Persist the final quantity with updated modification time.

**Conditions**

- Refresh projected stock after subcontract reservation and again after work order and plan reservation.
- Use floating quantities throughout with no explicit rounding.
- Persist the final quantity with updated modification time.

**Steps**

1. Refresh projected stock after subcontract reservation and again after work order and plan reservation.
2. Use floating quantities throughout with no explicit rounding.
3. The separately written physical stock reservation does not enter this projection.
4. Persist the final quantity with updated modification time.

**Edge cases**

- Use floating quantities throughout with no explicit rounding.

**Formula**

Projection equals actual plus ordered plus requested plus planned, less sales reservations, production reservations, subcontract reservations and production plan reservations.

**Evidence** [item.py L1669–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1669-L1675) `rebuild_bin_reservations`; [bin.py L100–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L100-L110) `Bin.set_projected_qty`; [bin.py L148–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L148-L162) `Bin.update_reserved_qty_for_production`; [bin.py L201–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L201-L205) `Bin.update_reserved_qty_for_sub_contracting`; [bin.py L207–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L207-L216) `Bin.update_reserved_stock`

**Tests cited** `TestItem.test_merge_keeps_the_target_bin_reservations`, `TestItem.test_merge_keeps_the_source_demand_in_other_warehouses`

---

<a id="e-stk-item-500"></a>

### E-STK-ITEM-500 · Prepare unlocked pricing

`integration` · trigger `called-by:get_pricing_rule_for_item` · applies to all transactions · confidence high

Parse string documents and load supplied documents before evaluation. Return an empty result for free items or a Material Request parent. Initialize row identity, empty free item results and no margin. With ignored pricing rules or missing code reset existing rule effects only for a persisted row with previous rules, then exit. When group or brand is missing reload both, leaving preparation early on a missing item. Reject a fetched item missing its group and request an item group. For selling reload customer group and territory when either is missing and customer exists unless quoting a noncustomer, then clear supplier and supplier group. For other transactions with supplier and no supplier group fill it and clear customer, group and territory.

**Conditions**

- Parse string documents and load supplied documents before evaluation.
- Return an empty result for free items or a Material Request parent.
- With ignored pricing rules or missing code reset existing rule effects only for a persisted row with previous rules, then exit.
- When group or brand is missing reload both, leaving preparation early on a missing item.
- Reject a fetched item missing its group and request an item group.
- For selling reload customer group and territory when either is missing and customer exists unless quoting a noncustomer, then clear supplier and supplier group.
- For other transactions with supplier and no supplier group fill it and clear customer, group and territory.

**Steps**

1. Parse string documents and load supplied documents before evaluation.
2. Return an empty result for free items or a Material Request parent.
3. Initialize row identity, empty free item results and no margin.
4. With ignored pricing rules or missing code reset existing rule effects only for a persisted row with previous rules, then exit.
5. When group or brand is missing reload both, leaving preparation early on a missing item.
6. Reject a fetched item missing its group and request an item group.
7. For selling reload customer group and territory when either is missing and customer exists unless quoting a noncustomer, then clear supplier and supplier group.
8. For other transactions with supplier and no supplier group fill it and clear customer, group and territory.

**Refused when**

- Reject a fetched item missing its group and request an item group.

**Edge cases**

- Return an empty result for free items or a Material Request parent.
- Initialize row identity, empty free item results and no margin.
- With ignored pricing rules or missing code reset existing rule effects only for a persisted row with previous rules, then exit.
- When group or brand is missing reload both, leaving preparation early on a missing item.
- Reject a fetched item missing its group and request an item group.
- For selling reload customer group and territory when either is missing and customer exists unless quoting a noncustomer, then clear supplier and supplier group.
- For other transactions with supplier and no supplier group fill it and clear customer, group and territory.

**Evidence** [get_item_details.py L209–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L209-L210) `_get_item_details`; [get_item_details.py L2083–2084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2083-L2084) `apply_price_list_on_item`; [pricing_rule.py L478–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L478-L516) `get_pricing_rule_for_item`; [pricing_rule.py L703–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L703-L728) `update_args_for_pricing_rule`

---

<a id="e-stk-item-501"></a>

### E-STK-ITEM-501 · Reuse unchanged pricing at submission

`state` · trigger `called-by:get_pricing_rule_for_item` · applies to all transactions · confidence high

Only in validation mode with prior rules and a submitting document with previous state, locate the named child among items and require its previous state too. Reuse prior rules only if item code, quantity, unit, conversion factor, list rate, warehouse and rules are unchanged and no present parent pricing field changed. The parent fields are company, currency, coupon, customer, supplier, party name, both party groups, territory, campaign, sales partner, selling and buying lists, posting and transaction dates. Otherwise request fresh pricing candidates. Compare selected names with previously applied names and in validation mode notify for each removed rule, identifying row and item.

**Conditions**

- Only in validation mode with prior rules and a submitting document with previous state, locate the named child among items and require its previous state too.
- Reuse prior rules only if item code, quantity, unit, conversion factor, list rate, warehouse and rules are unchanged and no present parent pricing field changed.
- Compare selected names with previously applied names and in validation mode notify for each removed rule, identifying row and item.
- Otherwise request fresh pricing candidates.

**Steps**

1. Only in validation mode with prior rules and a submitting document with previous state, locate the named child among items and require its previous state too.
2. Reuse prior rules only if item code, quantity, unit, conversion factor, list rate, warehouse and rules are unchanged and no present parent pricing field changed.
3. The parent fields are company, currency, coupon, customer, supplier, party name, both party groups, territory, campaign, sales partner, selling and buying lists, posting and transaction dates.
4. Otherwise request fresh pricing candidates.
5. Compare selected names with previously applied names and in validation mode notify for each removed rule, identifying row and item.

**Edge cases**

- Reuse prior rules only if item code, quantity, unit, conversion factor, list rate, warehouse and rules are unchanged and no present parent pricing field changed.
- Otherwise request fresh pricing candidates.

**Evidence** [get_item_details.py L209–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L209-L210) `_get_item_details`; [get_item_details.py L2083–2084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2083-L2084) `apply_price_list_on_item`; [pricing_rule.py L38–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L38-L64) `<module>`; [pricing_rule.py L518–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L518-L531) `get_pricing_rule_for_item`; [pricing_rule.py L670–676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L670-L676) `select_pricing_rules`; [pricing_rule.py L679–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L679-L689) `is_row_unchanged_since_save`; [pricing_rule.py L692–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L692-L700) `notify_removed_pricing_rules`

---

<a id="e-stk-item-502"></a>

### E-STK-ITEM-502 · Remove obsolete pricing

`state` · trigger `called-by:get_pricing_rule_for_item` · applies to all transactions · confidence high

If any removed rule set the rate, price a copy with both rate and list rate zeroed. On a null list result for selling with Selling Settings `fallback_to_default_price_list` enabled retry using `selling_price_list` and reset `price_list_uom_dependant` to null. Copy a nonnull rate into context and output. Reset removed effects before applying remaining candidates and reset prior effects when nothing applies but prior rules existed. If the result still lacks a list rate after removing a coupon rate rule, require an item price before changing that rule. For other removed rate rules with no result use the context list rate. Reset skips nonexistent rules, zeros both discounts and restores supplied rate or zero for price adjustments, clearing applicable margins. For enforced product quantities mark the same or specified free item for removal. For mixed or alternate targets record normalized target and comma-joined affected items. Clear rule text and mark removal.

**Conditions**

- If any removed rule set the rate, price a copy with both rate and list rate zeroed.
- On a null list result for selling with Selling Settings `fallback_to_default_price_list` enabled retry using `selling_price_list` and reset `price_list_uom_dependant` to null.
- Reset removed effects before applying remaining candidates and reset prior effects when nothing applies but prior rules existed.
- If the result still lacks a list rate after removing a coupon rate rule, require an item price before changing that rule.
- For other removed rate rules with no result use the context list rate.
- Reset skips nonexistent rules, zeros both discounts and restores supplied rate or zero for price adjustments, clearing applicable margins.
- For enforced product quantities mark the same or specified free item for removal.
- For mixed or alternate targets record normalized target and comma-joined affected items.

**Steps**

1. If any removed rule set the rate, price a copy with both rate and list rate zeroed.
2. On a null list result for selling with Selling Settings `fallback_to_default_price_list` enabled retry using `selling_price_list` and reset `price_list_uom_dependant` to null.
3. Copy a nonnull rate into context and output.
4. Reset removed effects before applying remaining candidates and reset prior effects when nothing applies but prior rules existed.
5. If the result still lacks a list rate after removing a coupon rate rule, require an item price before changing that rule.
6. For other removed rate rules with no result use the context list rate.
7. Reset skips nonexistent rules, zeros both discounts and restores supplied rate or zero for price adjustments, clearing applicable margins.
8. For enforced product quantities mark the same or specified free item for removal.
9. For mixed or alternate targets record normalized target and comma-joined affected items.
10. Clear rule text and mark removal.

**Settings**

- On a null list result for selling with Selling Settings `fallback_to_default_price_list` enabled retry using `selling_price_list` and reset `price_list_uom_dependant` to null.

**Refused when**

- If the result still lacks a list rate after removing a coupon rate rule, require an item price before changing that rule.

**Edge cases**

- On a null list result for selling with Selling Settings `fallback_to_default_price_list` enabled retry using `selling_price_list` and reset `price_list_uom_dependant` to null.
- For other removed rate rules with no result use the context list rate.
- Reset skips nonexistent rules, zeros both discounts and restores supplied rate or zero for price adjustments, clearing applicable margins.

**Evidence** [get_item_details.py L209–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L209-L210) `_get_item_details`; [get_item_details.py L2083–2084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2083-L2084) `apply_price_list_on_item`; [pricing_rule.py L533–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L533-L565) `get_pricing_rule_for_item`; [pricing_rule.py L646–667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L646-L667) `get_pricing_rule_for_item`; [pricing_rule.py L861–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L861-L900) `reset_pricing_rule_details`

---

<a id="e-stk-item-503"></a>

### E-STK-ITEM-503 · Order eligible adjustments

`integration` · trigger `called-by:get_pricing_rule_for_item` · applies to all transactions · confidence medium

Skip empty candidates. Load named rules from cache, clear their unit and restore it only on an exact unit and target match including group ancestors or item template, then load affected items. Skip coupon rules without a matching coupon link and skip suggestions. Record each retained rule name, validation flag and discount type, normalizing mixed or alternate targets and serializing populated affected items. Validation-only rules contribute no adjustment. Process product awards during traversal, then all price rate overrides, then margins, then remaining price discounts in candidate order. With a nonempty candidate collection mark the rule flag and serialize retained names. Clear margin type and amount when applying adjustments without a margin.

**Conditions**

- Skip empty candidates.
- Load named rules from cache, clear their unit and restore it only on an exact unit and target match including group ancestors or item template, then load affected items.
- Skip coupon rules without a matching coupon link and skip suggestions.
- Validation-only rules contribute no adjustment.
- Clear margin type and amount when applying adjustments without a margin.
- Process product awards during traversal, then all price rate overrides, then margins, then remaining price discounts in candidate order.
- With a nonempty candidate collection mark the rule flag and serialize retained names.

**Steps**

1. Skip empty candidates.
2. Load named rules from cache, clear their unit and restore it only on an exact unit and target match including group ancestors or item template, then load affected items.
3. Skip coupon rules without a matching coupon link and skip suggestions.
4. Record each retained rule name, validation flag and discount type, normalizing mixed or alternate targets and serializing populated affected items.
5. Validation-only rules contribute no adjustment.
6. Process product awards during traversal, then all price rate overrides, then margins, then remaining price discounts in candidate order.
7. With a nonempty candidate collection mark the rule flag and serialize retained names.
8. Clear margin type and amount when applying adjustments without a margin.

**Edge cases**

- Skip empty candidates.
- Validation-only rules contribute no adjustment.

**Open questions**

- Which voucher-specific eligibility and free item calculations apply inside the external candidate and product award engines?

**Evidence** [get_item_details.py L209–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L209-L210) `_get_item_details`; [get_item_details.py L2083–2084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2083-L2084) `apply_price_list_on_item`; [pricing_rule.py L459–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L459-L475) `update_pricing_rule_uom`; [pricing_rule.py L518–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L518-L524) `get_pricing_rule_for_item`; [pricing_rule.py L567–644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L567-L644) `get_pricing_rule_for_item`

---

<a id="e-stk-item-504"></a>

### E-STK-ITEM-504 · Override rates and combine margins

`calculation` · trigger `called-by:get_pricing_rule_for_item` · applies to all transactions · confidence high

For a Rate rule with matching currency and nonzero rate overwrite the list rate and mark the rate override. Multiply by the conversion factor only for unequal units, defaulting an absent key to one. Rate rules always zero percentage discount but only clear amount when carried from last purchase. Accept percentage margins regardless of currency and amount margins only in matching currency. Replace the margin unless multiple rules are enabled and the prior margin is nonnull. In that case add margins, converting the percentage component of differing populated types to an amount using the output list rate or context rate when the key is absent. Record resulting type, amount and margin flag.

**Conditions**

- For a Rate rule with matching currency and nonzero rate overwrite the list rate and mark the rate override.
- Multiply by the conversion factor only for unequal units, defaulting an absent key to one.
- Rate rules always zero percentage discount but only clear amount when carried from last purchase.
- Accept percentage margins regardless of currency and amount margins only in matching currency.
- Replace the margin unless multiple rules are enabled and the prior margin is nonnull.
- In that case add margins, converting the percentage component of differing populated types to an amount using the output list rate or context rate when the key is absent.

**Steps**

1. For a Rate rule with matching currency and nonzero rate overwrite the list rate and mark the rate override.
2. Multiply by the conversion factor only for unequal units, defaulting an absent key to one.
3. Rate rules always zero percentage discount but only clear amount when carried from last purchase.
4. Accept percentage margins regardless of currency and amount margins only in matching currency.
5. Replace the margin unless multiple rules are enabled and the prior margin is nonnull.
6. In that case add margins, converting the percentage component of differing populated types to an amount using the output list rate or context rate when the key is absent.
7. Record resulting type, amount and margin flag.

**Edge cases**

- Multiply by the conversion factor only for unequal units, defaulting an absent key to one.
- Rate rules always zero percentage discount but only clear amount when carried from last purchase.
- In that case add margins, converting the percentage component of differing populated types to an amount using the output list rate or context rate when the key is absent.

**Formula**

Percentage margin as an amount equals floating list rate times percentage divided by 100.

**Evidence** [get_item_details.py L209–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L209-L210) `_get_item_details`; [get_item_details.py L2083–2084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2083-L2084) `apply_price_list_on_item`; [pricing_rule.py L620–626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L620-L626) `get_pricing_rule_for_item`; [pricing_rule.py L743–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L743-L766) `apply_price_discount_rule`; [pricing_rule.py L831–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L831-L850) `apply_pricing_rule_margin`

---

<a id="e-stk-item-505"></a>

### E-STK-ITEM-505 · Combine amount and percentage discounts

`calculation` · trigger `called-by:get_pricing_rule_for_item` · applies to all transactions · confidence high

Use floating output list rate or context list rate if the key is absent. Increase by the margin amount or multiply by one plus margin percentage divided by 100. With a nonzero adjusted rate add flat discounts directly and convert percentages to amounts on that adjusted rate, first subtracting existing discounts when `apply_discount_on_rate` is set. Refresh percentage on percentage additions or when a percentage already exists. With zero adjusted rate add each rule value to its own field. If any nonzero flat discount rule was present, clear percentage at the end and replace a percentage classification with amount. No explicit intermediate precision is applied.

**Conditions**

- Use floating output list rate or context list rate if the key is absent.
- With a nonzero adjusted rate add flat discounts directly and convert percentages to amounts on that adjusted rate, first subtracting existing discounts when `apply_discount_on_rate` is set.
- Refresh percentage on percentage additions or when a percentage already exists.
- If any nonzero flat discount rule was present, clear percentage at the end and replace a percentage classification with amount.
- With zero adjusted rate add each rule value to its own field.

**Steps**

1. Use floating output list rate or context list rate if the key is absent.
2. Increase by the margin amount or multiply by one plus margin percentage divided by 100.
3. With a nonzero adjusted rate add flat discounts directly and convert percentages to amounts on that adjusted rate, first subtracting existing discounts when `apply_discount_on_rate` is set.
4. Refresh percentage on percentage additions or when a percentage already exists.
5. With zero adjusted rate add each rule value to its own field.
6. If any nonzero flat discount rule was present, clear percentage at the end and replace a percentage classification with amount.
7. No explicit intermediate precision is applied.

**Edge cases**

- Use floating output list rate or context list rate if the key is absent.
- With zero adjusted rate add each rule value to its own field.
- No explicit intermediate precision is applied.

**Formula**

Effective percentage equals accumulated discount amount divided by the adjusted rate times 100.

**Evidence** [get_item_details.py L209–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L209-L210) `_get_item_details`; [get_item_details.py L2083–2084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2083-L2084) `apply_price_list_on_item`; [pricing_rule.py L627–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L627-L635) `get_pricing_rule_for_item`; [pricing_rule.py L768–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L768-L799) `apply_price_discount_rule`; [pricing_rule.py L802–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L802-L809) `get_rate_with_rule_margin`

---
