---
title: "E-STK-ITEM: rules 481 to 522"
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

`defaulting` · trigger `on_submit (accounting entries, get_inventory_account_dict)` · applies to Stock Reconciliation, Item Standard Cost · confidence high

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

### E-STK-ITEM-489 · Per-warehouse rebuild used after a merge

`automation` · trigger `after_rename` · applies to Bin · confidence high

In full mode the rebuild creates and submits a Repost Item Valuation for the item and warehouse from 1900-01-01 00:01 with `allow_zero_rate` off; this only queues the revaluation outside tests. It then computes reserved, requested, ordered and planned quantities and writes those that differ. In bin-only mode no repost is created and the actual quantity is also taken from the `qty_after_transaction` of the latest uncancelled ledger entry of the item and warehouse (by posting datetime, then creation, both descending), 0 if none.

**Steps**

1. Full mode only: create and submit the revaluation entry.
2. Compute the four demand and supply quantities ([E-STK-ITEM-490](/kb/rules/e-stk-item-5/#e-stk-item-490) to [E-STK-ITEM-493](/kb/rules/e-stk-item-5/#e-stk-item-493)).
3. Get or create the Bin and compare each value as a number.
4. Write only changed values with a new modification time, recompute projected quantity in the same statement, and clear the bin cache.

**Edge cases**

- After a merge, a freshly created bin of a ledger warehouse gets no actual quantity from this routine; it waits for the queued repost.
- The negative stock argument is not stored on the repost entry.

**Evidence** [item.py L893–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L893-L900) `Item.recalculate_bin_qty`; [stock_balance.py L45–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L45-L66) `repost_stock`; [stock_balance.py L69–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L69-L79) `repost_actual_qty`; [stock_balance.py L82–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L82-L91) `get_balance_qty_from_sle`; [stock_balance.py L279–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L279-L289) `update_bin_qty`; [bin.py L241–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L241-L249) `update_bin_columns`; [bin.py L252–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L252-L263) `get_projected_qty_term`; [bin.py L12–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L12-L18) `<module>`; [stock_controller.py L3315–3334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3315-L3334) `create_repost_item_valuation_entry`; [repost_item_valuation.py L399–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L399-L416) `RepostItemValuation.on_submit`

**Tests cited** `TestItem.test_merge_keeps_the_target_bin_reservations`, `TestItem.test_merge_keeps_the_source_demand_in_other_warehouses`, `TestItem.test_item_merging`

---

<a id="e-stk-item-490"></a>

### E-STK-ITEM-490 · Merged sales demand

`calculation` · trigger `after_rename` · applies to Item, Bin · confidence high

Reserved sales quantity of an item in a warehouse sums, over submitted Sales Orders not On Hold or Closed, the direct order lines' stock quantity and the packed component quantities (component differing from its parent item), each multiplied by the outstanding share of the order line: ordered quantity less delivered quantity (less returned quantity when the setting is on), floored at 0, divided by ordered quantity. No rounding is applied and a missing sum is 0.

**Conditions**

- Sales Order `docstatus` 1 and status not On Hold or Closed.
- Lines supplied directly by the supplier are excluded.

**Steps**

1. Combine distinct packed and direct rows for the item and warehouse on submitted Sales Orders excluding On Hold and Closed.
2. Take packed quantity for components differing from the parent item and stock quantity for direct lines.
3. Exclude supplier deliveries, accepting null as off on direct rows and on the packed parent quantity lookup but requiring explicit off for packed parent delivered and returned amounts.
4. Include only order quantities at least as large as delivered quantities.
5. Selling Settings `dont_reserve_sales_order_qty_on_sales_return` additionally deducts returned quantity from undelivered demand before flooring at zero.
6. Convert the sum to a floating quantity or zero. There is no explicit zero divisor guard.

**Settings**

- Selling Settings `dont_reserve_sales_order_qty_on_sales_return`: when on, returned quantity is also deducted from the outstanding quantity.

**Edge cases**

- For packed components the parent line's delivered and returned quantities are read only when `delivered_by_supplier` is exactly 0; a null flag there drops the component row.
- Identical rows of the combined selection are merged by the union.
- An order quantity of zero has no explicit guard.
- Over-delivered lines are excluded and the outstanding share is floored at 0.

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

- Material Request `docstatus` 1 and status not Stopped.
- Only rows with `stock_qty` greater than `ordered_qty`.

**Steps**

1. For the given item and warehouse on submitted requests other than Stopped include only stock quantity greater than ordered quantity.
2. Add remaining quantities for Purchase, Manufacture, Customer Provided, Material Transfer and Subcontracting, subtract them for Material Issue and ignore other types.
3. Treat missing sums as zero.

**Edge cases**

- Other request types contribute nothing; a missing sum is 0.
- The result can be negative when issue requests dominate.

**Formula**

Requested balance equals inbound sum of stock quantity less ordered quantity minus corresponding issue sum.

**Evidence** [item.py L893–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L893-L897) `Item.recalculate_bin_qty`; [stock_balance.py L56–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L56-L62) `repost_stock`; [stock_balance.py L155–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L155-L181) `get_indented_qty`

---

<a id="e-stk-item-492"></a>

### E-STK-ITEM-492 · Outstanding orders after merge

`calculation` · trigger `after_rename` · applies to Item, Bin · confidence high

Ordered quantity of an item in a warehouse is the sum of outstanding quantities, converted to stock units, of submitted Purchase Order lines and Subcontracting Order lines. Only when the stock unit must be a whole number is each line's converted remainder rounded in the database to the precision of Bin `ordered_qty` before summing. Missing totals count as 0.

**Conditions**

- Both order types must be submitted and have ordered quantity above received quantity.

**Steps**

1. Sum submitted Purchase Order and Subcontracting Order quantities for the item and warehouse where ordered exceeds received.
2. Exclude Closed on both, Delivered on purchases and Completed on subcontracting.
3. Exclude supplier deliveries on purchases, treating null as off.
4. Only for whole-number stock units apply database rounding to each converted remainder at Bin ordered quantity precision before summing.
5. Add both floating totals, treating missing values as zero.

**Edge cases**

- Purchase Orders that are Closed or Delivered and Subcontracting Orders that are Closed or Completed are excluded.
- Purchase lines supplied by the supplier direct to the customer are excluded, a null flag counting as off.

**Porting notes**

- Match database rounding on the stored numeric type.

**Formula**

remainder = (qty - received_qty) * conversion_factor

**Evidence** [item.py L893–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L893-L897) `Item.recalculate_bin_qty`; [stock_balance.py L56–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L56-L62) `repost_stock`; [stock_balance.py L184–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L184-L192) `get_ordered_qty`; [stock_balance.py L195–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L195-L198) `get_whole_number_qty_precision`; [stock_balance.py L201–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L201-L227) `get_purchase_order_qty`; [stock_balance.py L230–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L230-L255) `get_subcontracting_order_qty`

---

<a id="e-stk-item-493"></a>

### E-STK-ITEM-493 · Planned output after merge

`calculation` · trigger `after_rename` · applies to Item, Bin · confidence high

Use submitted Work Orders for the finished item and finished goods warehouse except Stopped, Completed or Closed. For completion based on Manufactured Qty count no process loss, otherwise deduct process loss. Sum strictly positive remainders as a floating total or zero.

**Conditions**

- Work Order `docstatus` 1, status not Stopped, Completed or Closed, for this production item and finished goods warehouse.

**Steps**

1. Use submitted Work Orders for the finished item and finished goods warehouse except Stopped, Completed or Closed.
2. For completion based on Manufactured Qty count no process loss, otherwise deduct process loss.
3. Sum strictly positive remainders as a floating total or zero.

**Edge cases**

- Only orders with a positive remainder are counted; a missing sum is 0.

**Formula**

Planned output equals the sum of positive order quantity less produced quantity less counted process loss.

**Evidence** [item.py L893–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L893-L897) `Item.recalculate_bin_qty`; [stock_balance.py L56–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L56-L62) `repost_stock`; [stock_balance.py L258–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L258-L276) `get_planned_qty`; [work_order.py L3978–3979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3978-L3979) `counted_process_loss_qty`

---

<a id="e-stk-item-494"></a>

### E-STK-ITEM-494 · Concurrent bin creation

`state` · trigger `after_rename` · applies to Item, Bin · confidence high

Before rebuilding reservations, the Bin of the item and warehouse is looked up and, if missing, inserted without permission checks under a savepoint; if a concurrent insert causes a uniqueness conflict, only that savepoint is rolled back and the latest matching Bin is used. The bin document is then loaded and three updates run in order: subcontracting reservation, reserved stock, and production reservation.

**Steps**

1. Resolve a unique bin by item and warehouse.
2. If missing, create one with permission checks bypassed under a savepoint.
3. On a uniqueness conflict roll back only to that savepoint and use the latest matching bin.
4. Reservation rebuilding loads the resolved bin before applying the three updates.

**Evidence** [item.py L1669–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1669-L1675) `rebuild_bin_reservations`; [utils.py L312–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L312-L319) `get_bin`; [utils.py L322–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L322-L328) `get_or_make_bin`; [utils.py L359–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L359-L372) `_create_bin`; [bin.py L219–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L219-L220) `on_doctype_update`

**Tests cited** `TestItem.test_merge_keeps_the_target_bin_reservations`, `TestItem.test_merge_keeps_the_source_demand_in_other_warehouses`

---

<a id="e-stk-item-495"></a>

### E-STK-ITEM-495 · Subcontract reservations after merge

`calculation` · trigger `after_rename` · applies to Item, Bin · confidence high

For the default Subcontracting Order path group supplied material rows by submitted nonclosed order with receipt percentage below 100, matching raw item and reserve warehouse. Subtract summed supplied quantities from summed requirements with nulls counted as zero. Floor each order difference separately at zero before summing. Write the reservation then refresh and write projected quantity, updating modification time.

**Conditions**

- Subcontracting Order `docstatus` 1, not Closed, `per_received` below 100, with the warehouse as reserve warehouse.

**Steps**

1. For the default Subcontracting Order path group supplied material rows by submitted nonclosed order with receipt percentage below 100, matching raw item and reserve warehouse.
2. Subtract summed supplied quantities from summed requirements with nulls counted as zero.
3. Floor each order difference separately at zero before summing.
4. Write the reservation then refresh and write projected quantity, updating modification time.

**Formula**

Reservation equals the sum of nonnegative per-order shortfalls.

**Evidence** [item.py L1669–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1669-L1675) `rebuild_bin_reservations`; [bin.py L164–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L164-L205) `Bin.update_reserved_qty_for_sub_contracting`

---

<a id="e-stk-item-496"></a>

### E-STK-ITEM-496 · Reserved physical stock after merge

`calculation` · trigger `after_rename` · applies to Item, Bin · confidence high

Reserved physical stock of an item and warehouse is the sum of `reserved_qty` less delivered, transferred and consumed quantity over submitted Stock Reservation Entry rows whose delivered quantity is below the reserved quantity, or 0 when there are none. The value is written to the bin's `reserved_stock` with a new modification time, with no lower limit.

**Conditions**

- Entry `docstatus` 1 and `delivered_qty` below `reserved_qty`; status is not filtered.

**Steps**

1. Use submitted Stock Reservation Entry rows for the item with delivered below reserved, filtering by warehouse when supplied.
2. Group by item and warehouse and take the first sum or zero.
3. Write the floating result to reserved stock with updated modification time.
4. The aggregation has no lower clamp.

**Formula**

Reserved stock equals the sum of reserved less delivered, transferred and consumed quantities.

**Evidence** [item.py L1669–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1669-L1675) `rebuild_bin_reservations`; [bin.py L207–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L207-L216) `Bin.update_reserved_stock`; [stock_reservation_entry.py L1008–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1008-L1028) `get_sre_reserved_qty_for_item_and_warehouse`

---

<a id="e-stk-item-497"></a>

### E-STK-ITEM-497 · Work order reservations after merge

`calculation` · trigger `after_rename` · applies to Item, Bin · confidence high

Match submitted Work Order materials for the item and source warehouse except Stopped, Completed and Closed. When completion uses Manufactured Qty and loss is positive scale the requirement by order quantity plus loss divided by order quantity and round upward for whole stock units. Otherwise use the original requirement. Exclude rows made by an earlier indexed operation on that order and require target demand above either transferred or consumed quantity. Deduct transferred quantity when transfers are required or consumed quantity when skipped. Cap each remainder at demand less subcontracted quantity and floor at zero. Persist the floating sum or zero before refreshing plan reservations and projection.

**Conditions**

- Submitted Work Order, status not Stopped, Completed or Closed, with the warehouse as source warehouse.

**Steps**

1. Match submitted Work Order materials for the item and source warehouse except Stopped, Completed and Closed.
2. When completion uses Manufactured Qty and loss is positive scale the requirement by order quantity plus loss divided by order quantity and round upward for whole stock units.
3. Otherwise use the original requirement.
4. Exclude rows made by an earlier indexed operation on that order and require target demand above either transferred or consumed quantity.
5. Deduct transferred quantity when transfers are required or consumed quantity when skipped.
6. Cap each remainder at demand less subcontracted quantity and floor at zero.
7. Persist the floating sum or zero before refreshing plan reservations and projection.

**Edge cases**

- Rows whose item is made by an earlier operation of the same order are excluded.
- The result is 0 when nothing matches.

**Formula**

Contribution equals the greater of zero and the lesser of remaining demand and demand less subcontracted quantity.

**Evidence** [item.py L1669–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1669-L1675) `rebuild_bin_reservations`; [bin.py L148–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L148-L162) `Bin.update_reserved_qty_for_production`; [work_order.py L4406–4461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4406-L4461) `get_reserved_qty_for_production`; [work_order.py L4464–4478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4464-L4478) `_target_required_qty`; [work_order.py L4481–4492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4481-L4492) `_earlier_operation_making_item`

---

<a id="e-stk-item-498"></a>

### E-STK-ITEM-498 · Production plan reservations after merge

`calculation` · trigger `after_rename` · applies to Item, Bin · confidence high

For submitted plans other than Completed and Closed group item requirements by plan and warehouse. Add material request plan bill requirements and In House subassembly requirements by finished warehouse. Separately sum item requirements from submitted work orders on those plans with nonempty source warehouses, without a status filter. Per plan subtract matching warehouse work demand with a floor of zero. If any remainder exists distribute unmatched work demand proportionally across these remainders capped at the total remaining. Sum the chosen warehouse results across plans. Without plan demand leave an already empty reservation alone, otherwise store the floating result or zero and defer projection to the caller.

**Conditions**

- Only submitted Production Plans whose status is not Completed or Closed.

**Steps**

1. For submitted plans other than Completed and Closed group item requirements by plan and warehouse.
2. Add material request plan bill requirements and In House subassembly requirements by finished warehouse.
3. Separately sum item requirements from submitted work orders on those plans with nonempty source warehouses, without a status filter.
4. Per plan subtract matching warehouse work demand with a floor of zero.
5. If any remainder exists distribute unmatched work demand proportionally across these remainders capped at the total remaining.
6. Sum the chosen warehouse results across plans.
7. Without plan demand leave an already empty reservation alone, otherwise store the floating result or zero and defer projection to the caller.

**Edge cases**

- A plan with nothing left after subtraction contributes 0.
- When no open plan demands the item and the bin value is already empty, nothing is written.

**Formula**

Unmatched demand equals total work demand minus total plan demand plus total remaining, capped at total remaining. Each warehouse retains its remainder multiplied by one minus unmatched demand divided by total remaining, or zero when none remains.

**Evidence** [item.py L1669–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1669-L1675) `rebuild_bin_reservations`; [bin.py L112–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L112-L137) `Bin.update_reserved_qty_for_production_plan`; [bin.py L148–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L148-L162) `Bin.update_reserved_qty_for_production`; [production_plan.py L2992–3004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2992-L3004) `get_reserved_qty_for_production_plan`; [production_plan.py L3007–3019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3007-L3019) `_get_remaining_reserved_qty`; [production_plan.py L3022–3025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3022-L3025) `_get_plan_reservations`; [production_plan.py L3028–3042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3028-L3042) `_get_material_request_plan_query`; [production_plan.py L3045–3063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3045-L3063) `_get_sub_assembly_plan_query`; [production_plan.py L3066–3067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3066-L3067) `_is_open_plan`; [production_plan.py L3070–3090](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3070-L3090) `_get_work_order_reservations`; [production_plan.py L3093–3098](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3093-L3098) `_group_by_plan_and_warehouse`

---

<a id="e-stk-item-499"></a>

### E-STK-ITEM-499 · Final merged projection

`calculation` · trigger `after_rename` · applies to Item, Bin · confidence high

Refresh projected stock after subcontract reservation and again after work order and plan reservation. Use floating quantities throughout with no explicit rounding. The separately written physical stock reservation does not enter this projection. Persist the final quantity with updated modification time.

**Steps**

1. Refresh projected stock after subcontract reservation and again after work order and plan reservation.
2. Use floating quantities throughout with no explicit rounding.
3. The separately written physical stock reservation does not enter this projection.
4. Persist the final quantity with updated modification time.

**Edge cases**

- Physical stock reservation (`reserved_stock`) is not part of the projected quantity.

**Formula**

Projection equals actual plus ordered plus requested plus planned, less sales reservations, production reservations, subcontract reservations and production plan reservations.

**Evidence** [item.py L1669–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1669-L1675) `rebuild_bin_reservations`; [bin.py L100–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L100-L110) `Bin.set_projected_qty`; [bin.py L148–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L148-L162) `Bin.update_reserved_qty_for_production`; [bin.py L201–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L201-L205) `Bin.update_reserved_qty_for_sub_contracting`; [bin.py L207–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L207-L216) `Bin.update_reserved_stock`

**Tests cited** `TestItem.test_merge_keeps_the_target_bin_reservations`, `TestItem.test_merge_keeps_the_source_demand_in_other_warehouses`

---

<a id="e-stk-item-500"></a>

### E-STK-ITEM-500 · Preparing a row for pricing rules, including the early exits

`integration` · trigger `called-by:get_pricing_rule_for_item` · applies to all transactions · confidence high

Pricing returns nothing for a free item row or a row whose `parenttype` is Material Request. With `ignore_pricing_rule` set or no item code, no rules are applied; previously applied rules are reset only if the context document exists in the database and the row carries `pricing_rules`. Otherwise missing item group or brand are read from the item, and party fields are completed according to the transaction type.

**Steps**

1. For selling, when a customer is given and group or territory is missing, read both from the Customer, except when `quotation_to` is filled with something other than Customer; then clear supplier and supplier group.
2. For buying, when a supplier is given without a group, read the group and clear customer, customer group and territory.

**Refused when**

- Pricing is refused when the item has no item group in its master.

**Edge cases**

- If the item record is not found, preparation stops without filling the party fields.
- The result starts with no margin and an empty list of free items.

**Evidence** [pricing_rule.py L478–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L478-L516) `get_pricing_rule_for_item`; [pricing_rule.py L703–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L703-L728) `update_args_for_pricing_rule`; [get_item_details.py L209–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L209-L210) `_get_item_details`; [get_item_details.py L2083–2084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2083-L2084) `apply_price_list_on_item`

---

<a id="e-stk-item-501"></a>

### E-STK-ITEM-501 · An unchanged row keeps its earlier pricing rules on submission

`state` · trigger `called-by:get_pricing_rule_for_item` · applies to all transactions · confidence high

When pricing runs for validation on a row that already has rules, and the document is being submitted with a saved previous version, the earlier rules are reused if neither the row nor the pricing-relevant header fields changed; otherwise candidate rules are searched again. In validation mode, each previously applied rule that is no longer selected is reported to the user with the row and item.

**Conditions**

- Row fields compared: item code, quantity, unit, conversion factor, price list rate, warehouse and pricing rules.
- Header fields compared, when the type has them: company, currency, coupon code, customer, supplier, party name, customer group, supplier group, territory, campaign, sales partner, selling and buying price lists, posting date and transaction date.
- Both the document and the row must have a saved previous version.

**Evidence** [pricing_rule.py L670–676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L670-L676) `select_pricing_rules`; [pricing_rule.py L679–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L679-L689) `is_row_unchanged_since_save`; [pricing_rule.py L38–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L38-L64) `<module>`; [pricing_rule.py L524–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L524-L531) `get_pricing_rule_for_item`; [pricing_rule.py L692–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L692-L700) `notify_removed_pricing_rules`; [get_item_details.py L209–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L209-L210) `_get_item_details`

---

<a id="e-stk-item-502"></a>

### E-STK-ITEM-502 · Effects of pricing rules that no longer apply are undone

`state` · trigger `called-by:get_pricing_rule_for_item` · applies to all transactions · confidence high

If a removed rule set the rate (type Rate), the list price is fetched again with `price_list_rate` and `rate` zeroed, falling back for selling to Selling Settings `selling_price_list` when none is found and `fallback_to_default_price_list` is on; a found rate replaces the context list rate. Removed rules are then reset: price rules clear discounts, set the rate to the list rate or zero, and clear margins; product rules flag the free item for removal when its quantity is enforced.

**Steps**

1. Reset removed rules before applying the remaining candidates.
2. If a removed Rate rule left no list rate, refuse when any of those rules is coupon based, else keep the context list rate.
3. If no rule is retained but rules were applied before, reset all of them.

**Refused when**

- The change is refused, asking for an Item Price, when a coupon-based Rate rule is removed and no list price can be found.

**Edge cases**

- Rules that no longer exist are skipped.
- For mixed-condition or apply-on-other rules the target type and the comma-separated item list are returned so other rows can be updated.
- The result clears `pricing_rules` and sets `pricing_rule_removed`.

**Evidence** [pricing_rule.py L533–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L533-L565) `get_pricing_rule_for_item`; [pricing_rule.py L646–667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L646-L667) `get_pricing_rule_for_item`; [pricing_rule.py L861–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L861-L900) `reset_pricing_rule_details`; [get_item_details.py L209–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L209-L210) `_get_item_details`

---

<a id="e-stk-item-503"></a>

### E-STK-ITEM-503 · Candidate pricing rules are filtered and applied in a fixed order

`integration` · trigger `called-by:get_pricing_rule_for_item` · applies to all transactions · confidence high

Each candidate rule is loaded, and coupon rules are skipped unless the context coupon maps to that rule; suggestion rules are skipped. A retained rule that only validates contributes no adjustment. Product rules are processed as they are met; then, over the price rules in candidate order, all Rate rules are applied, then all margins, then all discount rules.

**Steps**

1. For a rule given by name, set its unit only when one of its target rows matches both the item (or item group and ancestors, or template item, or brand) and the row unit.
2. Record the rule name and, for mixed or other-item rules, the target type and item list.
3. Apply Rate overrides, then margins, then discounts.
4. When some rule applies adjustments but none supplied a margin, clear the margin type and set the margin to 0.
5. Mark the row as having a pricing rule and store the list of rule names.

**Edge cases**

- A validate-only rule leaves a typed margin in place.
- If every candidate is skipped the stored rule list is empty.

**Open questions**

- The candidate search and the free item calculation are outside these lines.

**Evidence** [pricing_rule.py L459–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L459-L475) `update_pricing_rule_uom`; [pricing_rule.py L567–644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L567-L644) `get_pricing_rule_for_item`; [get_item_details.py L209–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L209-L210) `_get_item_details`

---

<a id="e-stk-item-504"></a>

### E-STK-ITEM-504 · Rate overrides replace the list rate and margins can be combined

`calculation` · trigger `called-by:get_pricing_rule_for_item` · applies to all transactions · confidence high

A Rate rule whose currency equals the context currency and whose rate is non-zero replaces `price_list_rate`; the rate is multiplied by the row `conversion_factor` when the rule unit differs from the row unit. Every Rate rule sets the discount percentage to 0, and clears the discount amount only if it came from the last purchase. Percentage margins apply in any currency and amount margins only in matching currency.

**Steps**

1. A later margin replaces the earlier one unless the rule allows multiple pricing rules and a margin value already exists.
2. When adding margins of different types, convert the percentage one to an amount on the list rate and record the type as Amount.

**Edge cases**

- No rounding is applied to these values.
- The list rate used for conversion is the result rate, or the context rate when the result has none.

**Formula**

margin amount from percentage = price list rate * percentage / 100

**Evidence** [pricing_rule.py L743–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L743-L766) `apply_price_discount_rule`; [pricing_rule.py L831–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L831-L850) `apply_pricing_rule_margin`; [get_item_details.py L209–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L209-L210) `_get_item_details`

---

<a id="e-stk-item-505"></a>

### E-STK-ITEM-505 · Discount amounts and percentages are accumulated on the margin-adjusted rate

`calculation` · trigger `called-by:get_pricing_rule_for_item` · applies to all transactions · confidence high

The base is the list rate increased by the margin (by the amount, or by the percentage). A discount-amount rule adds its amount. A percentage rule converts its percentage of the base to an amount, first reducing the base by the discount already accumulated when the rule has `apply_discount_on_rate`, and the percentage shown is recomputed as total discount over the margin-adjusted rate. If any rule gives a non-zero flat amount, the percentage is finally set to 0.

**Steps**

1. When the adjusted rate is zero, add each rule value to its own field instead of converting.
2. Recompute the percentage after a percentage rule, or after a flat rule when a percentage already exists.
3. After all rules, for a flat discount rule present, set the percentage to 0 and report a percentage classification as Discount Amount.

**Edge cases**

- No intermediate precision is applied.

**Formula**

discount_percentage = discount_amount / (price_list_rate adjusted for margin) * 100

**Evidence** [pricing_rule.py L802–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L802-L809) `get_rate_with_rule_margin`; [pricing_rule.py L768–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L768-L799) `apply_price_discount_rule`; [pricing_rule.py L627–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L627-L635) `get_pricing_rule_for_item`; [get_item_details.py L209–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L209-L210) `_get_item_details`

---

<a id="e-stk-item-506"></a>

### E-STK-ITEM-506 · Warehouse form actions

`integration` · trigger `client` · applies to Warehouse · confidence high

A saved Warehouse offers, to users with write permission, a button that flips `disabled` and saves at once, and a button that converts between group and ledger by calling `convert_to_group_or_ledger` and then refreshing the form. A saved record links to the Stock Balance report for this warehouse and company when the user is allowed that report. A non-group warehouse whose loaded data has an account links to the General Ledger report for that account and company when the user is allowed that report.

**Evidence** [warehouse.js L42–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.js#L42-L98) `<module>`; [warehouse.js L108–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.js#L108-L119) `<module>`

---

<a id="e-stk-item-507"></a>

### E-STK-ITEM-507 · One default row per company

`validation` · trigger `validate of Item, Item Group and Brand (validate_item_defaults)` · applies to Item, Item Group, Brand · confidence high

A set of default rows may hold each company only once. The check compares the number of distinct company values with the number of rows, so two rows without a company also count as duplicates. It runs before any other default row check.

**Refused when**

- Refused when two rows carry the same company.

**Evidence** [item.py L1929–1934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1929-L1934) `validate_item_defaults`

---

<a id="e-stk-item-509"></a>

### E-STK-ITEM-509 · Part number follows a changed manufacturer on saved buying documents

`defaulting` · trigger `validate of buying documents (set_manufacturer_part_no)` · applies to buying transactions · confidence high

On a previously saved buying document, a row whose `manufacturer` changed while its `manufacturer_part_no` stayed the same, and where no Item Manufacturer record matches item, new manufacturer and that part number, takes the part number recorded for the new manufacturer. If none is recorded the old part number is kept.

**Conditions**

- The document existed before this save and the row is matched to its saved row by name.
- New rows and rows without a manufacturer are not touched.

**Evidence** [buying_controller.py L102–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L102-L128) `BuyingController.set_manufacturer_part_no`; [item_manufacturer.py L89–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L89-L94) `_get_item_manufacturer_part_no`

---

<a id="e-stk-item-510"></a>

### E-STK-ITEM-510 · Choosing naming-series item naming shows the series field and hides the item code

`naming` · trigger `validate` · applies to Stock Settings, Item · confidence high

When Stock Settings is saved with `item_naming_by` equal to `Naming Series`, the system overrides the Item form so that `naming_series` is shown and is not mandatory, and `item_code` is not mandatory and is hidden. It then writes a default series into every Item whose `naming_series` is null or empty, using the first non-empty option of the Item naming series field.

**Conditions**

- `item_naming_by` equals `Naming Series`.
- Runs on every save of Stock Settings, whether or not the naming mode changed.

**Edge cases**

- A missing-series exception raised during the backfill is ignored.
- If the series field has no non-empty option, the default-series helper returns nothing and that empty value is what gets written.

**Porting notes**

- The backfill is a direct table update that bypasses Item validation and hooks.

**Evidence** [stock_settings.py L90–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L90-L98) `StockSettings.validate`; [naming.py L9–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/naming.py#L9-L33) `set_by_naming_series`; [naming.py L493–501](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L493-L501) `get_default_naming_series`

---

<a id="e-stk-item-511"></a>

### E-STK-ITEM-511 · Choosing item-code item naming requires the code and copies record names into empty codes

`naming` · trigger `validate` · applies to Stock Settings, Item · confidence high

When Stock Settings is saved with `item_naming_by` set to anything other than `Naming Series`, the system overrides the Item form so that `naming_series` is hidden and not mandatory, and `item_code` is shown and mandatory. It then fills `item_code` with the record name on every Item where `item_code` is null or empty.

**Conditions**

- `item_naming_by` is not `Naming Series`.
- Runs on every save of Stock Settings.

**Porting notes**

- The backfill is a direct table update that bypasses Item validation and hooks.

**Evidence** [stock_settings.py L90–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L90-L98) `StockSettings.validate`; [naming.py L34–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/naming.py#L34-L48) `set_by_naming_series`

---

<a id="e-stk-item-512"></a>

### E-STK-ITEM-512 · Turning stock reservation off also turns automatic reservation off

`defaulting` · trigger `validate` · applies to Stock Settings · confidence high

When Stock Settings is saved with `enable_stock_reservation` off and `auto_reserve_stock` on, the system sets `auto_reserve_stock` to 0. This correction is applied before, and regardless of, the test-mode exit that skips the reservation refusals.

**Conditions**

- `enable_stock_reservation` is off and `auto_reserve_stock` is on.

**Evidence** [stock_settings.py L221–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L221-L226) `StockSettings.validate_stock_reservation`

---

<a id="e-stk-item-513"></a>

### E-STK-ITEM-513 · Stock reservation cannot be disabled while reserved stock is outstanding

`validation` · trigger `validate` · applies to Stock Settings, Stock Reservation Entry · confidence high

When `enable_stock_reservation` is turned off, the system looks for one Stock Reservation Entry with `docstatus` 1 whose outstanding quantity is greater than zero, where outstanding is `reserved_qty` minus `delivered_qty`, `transferred_qty` and `consumed_qty`. If one exists, the change is refused.

**Conditions**

- The code is not running in test mode (`in_test`).
- `enable_stock_reservation` changed and its new value is off.

**Refused when**

- Saving is refused because there is still reserved stock, so stock reservation cannot be disabled.

**Edge cases**

- Entries in draft or cancelled state do not block the change.
- The check is across all items, warehouses and companies.

**Formula**

outstanding = reserved_qty - delivered_qty - transferred_qty - consumed_qty

**Evidence** [stock_settings.py L224–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L224-L260) `StockSettings.validate_stock_reservation`; [stock_settings.py L367–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L367-L378) `has_open_stock_reservation`

---

<a id="e-stk-item-514"></a>

### E-STK-ITEM-514 · Changing a warehouse parent is checked by the tree framework

`validation` · trigger `validate` · applies to Warehouse · confidence high

When the `parent_warehouse` value of a warehouse changes to a non-empty value, the tree base class refuses a parent that is the warehouse itself or one of its descendants, and a parent that is not a group.

**Conditions**

- A parent is filled in and differs from the previous value.
- The parent record can be read; a missing parent is not handled here.

**Refused when**

- Saving is refused because a node cannot be added to its own descendants.
- Saving is refused because the parent must be a group node.

**Evidence** [nestedset.py L296–298](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L296-L298) `NestedSet._validate`; [nestedset.py L304–323](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L304-L323) `NestedSet.validate_nsm_parent`; [nestedset.py L245–248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L245-L248) `validate_loop`; [warehouse.py L52–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L52-L52) `<module>`

---

<a id="e-stk-item-515"></a>

### E-STK-ITEM-515 · Bulk resolution of warehouse accounts uses the already resolved parent before company fallbacks

`defaulting` · trigger `called-by:get_warehouse_account_map` · applies to Warehouse · confidence medium

The warehouse account map processes warehouses ordered by their left and right tree numbers, so parents come before children. A warehouse without an own account takes the account of its direct parent if that parent is already in the map; otherwise the company `default_inventory_account`, otherwise the company stock account when exactly one exists. Resolution never raises an error here; unresolved warehouses are skipped, and resolved ones carry the account currency.

**Steps**

1. Read name, account, parent, company and group flag of the warehouses in tree order.
2. Preload the non-group Stock accounts of each company that has a warehouse without an account.
3. Resolve each missing account and keep only resolved warehouses.

**Edge cases**

- While the map is still empty, the resolver falls back to an ancestor query that uses the left and right numbers; the rows read here do not include those numbers, so that query finds nothing and resolution continues with the company fallbacks.
- A company-scoped map that is already non-empty is reused for the request outside tests; a map without a company is rebuilt on each call.

**Evidence** [__init__.py L19–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L19-L64) `get_warehouse_account_map`; [__init__.py L67–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L104) `get_warehouse_account`; [__init__.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L107-L108) `get_company_default_inventory_account`; [__init__.py L111–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L111-L114) `get_company_stock_accounts`; [warehouse.py L367–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L367-L378) `get_warehouses_based_on_account`

---

<a id="e-stk-item-516"></a>

### E-STK-ITEM-516 · Subcontracted rows receive a bill of materials

`defaulting` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

When the context is subcontracted (`is_subcontracted`), the result `bom` is the BOM already given in the context, otherwise the default BOM of the item (see [E-STK-ITEM-272](/kb/rules/e-stk-item-3/#e-stk-item-272) for how the default is chosen).

**Conditions**

- `is_subcontracted` is set.

**Edge cases**

- The result can be empty when no default BOM exists.

**Evidence** [get_item_details.py L222–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L222-L223) `_get_item_details`

---

<a id="e-stk-item-517"></a>

### E-STK-ITEM-517 · Material Request rows get a rate and an amount from the lookup

`calculation` · trigger `called-by:_get_item_details` · applies to Material Request · confidence high

For a Material Request, the result `rate` is the context rate when it is non-zero, otherwise the result `price_list_rate`. The result `amount` is the context quantity multiplied by that rate, with missing values counted as zero and no explicit rounding.

**Conditions**

- The context `doctype` is Material Request.

**Edge cases**

- Pricing rules return nothing for rows whose parent type is Material Request (see [E-STK-ITEM-500](/kb/rules/e-stk-item-5/#e-stk-item-500)).

**Formula**

amount = flt(qty) * flt(rate)

**Evidence** [get_item_details.py L225–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L225-L227) `_get_item_details`

---

<a id="e-stk-item-518"></a>

### E-STK-ITEM-518 · Desk refreshes a row tax template after a rate change

`automation` · trigger `client` · applies to all transactions · confidence high

When a row's rate changes and the row has an item code and a non-zero rate, the desk asks the server for the row's tax template, sending company, base net rate, tax category, current template and the posting, bill and transaction dates, and writes the answer to the row. An empty answer therefore clears the row's template.

**Conditions**

- item_code set and rate non-zero

**Edge cases**

- A row whose rate becomes zero keeps its template.

**Evidence** [transaction.js L105–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L105-L125) `TransactionController.setup`; [get_item_details.py L991–997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L991-L997) `get_item_tax_template`

---

<a id="e-stk-item-519"></a>

### E-STK-ITEM-519 · Desk keeps row tax rates in step with template and tax rows

`automation` · trigger `client` · applies to all transactions · confidence high

When a row's tax template is changed to a value, the desk fetches the tax-rate map, stores it on the row, adds any missing tax rows and recalculates; when it is cleared the row map becomes an empty object. When a tax row rate is edited, or a taxes template is loaded into the table (other than appended under a shipping rule), the map is rebuilt for each distinct row template (rows without one included) from the company and the current tax rows, only the latest request being applied, and totals are recalculated.

**Conditions**

- not while party details are being updated (template change)
- stale responses are discarded

**Steps**

1. fetch map per template
2. write item_tax_rate
3. recalculate

**Evidence** [transaction.js L2877–2904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2877-L2904) `TransactionController.item_tax_template`; [transaction.js L2838–2875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2838-L2875) `TransactionController.refresh_item_tax_rates`; [get_item_details.py L1117–1119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1117-L1119) `_get_item_tax_map`; [transaction.js L129–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L129-L131) `TransactionController.setup`; [transaction.js L2765–2773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2765-L2773) `TransactionController.taxes_and_charges`

---

<a id="e-stk-item-520"></a>

### E-STK-ITEM-520 · Write or clear the blanket order on a looked-up item row

`defaulting` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

During item detail lookup the blanket order search runs only when the row is flagged `against_blanket_order`. A match writes `blanket_order` and `blanket_order_rate` onto the returned row. When nothing matches, or there is no item code, `blanket_order` is cleared and `blanket_order_rate` is set to 0; the flag itself is left set.

**Conditions**

- The output value `against_blanket_order` is truthy.

**Edge cases**

- When the flag is not set, neither blanket field is added or cleared by this step.
- A previously chosen order that no longer matches the filters ([E-STK-ITEM-276](/kb/rules/e-stk-item-3/#e-stk-item-276)) is removed from the row.

**Evidence** [get_item_details.py L2205–2207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2205-L2207) `update_party_blanket_order`; [get_item_details.py L170–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L170-L170) `_get_item_details`

---

<a id="e-stk-item-521"></a>

### E-STK-ITEM-521 · Price list application: row overrides, document mode and dropped rows

`validation` · trigger `api:erpnext.stock.get_item_details.apply_price_list` · applies to all transactions · confidence medium

This rule adds to [E-STK-ITEM-269](/kb/rules/e-stk-item-3/#e-stk-item-269). Each row is priced on a copy of the parent context overwritten with all the row's own values, except that the parent's buying or selling direction (`transaction_type`) is kept; the public authorisation check runs only on the parent context before this overlay. The price list default and the barcode or serial number to item code resolution are likewise applied to the parent context only. In document mode (`as_doc`) the routine needs a price list: without one the currency step returns an empty plain mapping and reading `price_list_currency` from it fails.

**Conditions**

- The row overlay applies to every entry of `items`.
- The failure occurs only when `as_doc` is truthy and the context has no price list.

**Edge cases**

- Without `as_doc` and without a price list, the parent part of the response is empty and rows are still processed.
- In the normal response, rows that returned nothing are removed from `children`, so the list can be shorter than the input and positions no longer correspond.
- A price list value carried on a row replaces the parent's `price_list` for that row although only the parent's lists were authorised.

**Porting notes**

- The server-side caller `TransactionBase._apply_price_list` passes the context under the keyword `cts`, which the wrapper from `normalize_ctx_input` (it expects `ctx`) does not accept; that caller returns earlier when the row carries neither `selling_price_list` nor `buying_price_list`.

**Open questions**

- Whether any custom code reaches the server-side caller with a price list field on the row cannot be established here.

**Evidence** [get_item_details.py L2029–2060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2029-L2060) `_apply_price_list`; [get_item_details.py L1996–2000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1996-L2000) `apply_price_list`; [get_item_details.py L75–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L75-L84) `_preprocess_ctx`; [get_item_details.py L2089–2091](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2089-L2091) `get_price_list_currency_and_exchange_rate`; [transaction_base.py L698–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L698-L746) `TransactionBase._apply_price_list`; [__init__.py L187–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L187-L195) `normalize_ctx_input`

---

<a id="e-stk-item-522"></a>

### E-STK-ITEM-522 · Content of the reorder summary mail

`report` · trigger `called-by:send_email_notification` · applies to Material Request · confidence high

The reorder summary mail lists each Material Request created for the company with a link and a table of its lines: item code (with the item name when it differs), warehouse, quantity, unit and a projected quantity. The projected quantity shown is the figure after the request, namely `projected_on_hand` recorded on the line plus the line's `stock_qty`.

**Conditions**

- A mail is rendered only for a company that has recipients.

**Formula**

shown projected quantity = projected_on_hand + stock_qty

**Evidence** [reorder_item.py L324–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/reorder_item.py#L324-L335) `send_email_notification`; [reorder_item.html L3–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/emails/reorder_item.html#L3-L30) `<module>`

**Tests cited** `TestMaterialRequest.test_reorder_mail_goes_to_the_company_and_shows_stock_qty`

---
