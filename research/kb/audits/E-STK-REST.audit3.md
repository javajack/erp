# E-STK-REST: audit round 3

Audited against the pinned source in sources/erpnext/ by reading the code; nothing was executed or imported.

## Rules judged: 30

| Verdict | Count |
|---|---|
| faithful | 23 |
| incomplete | 2 |
| inaccurate | 5 |
| wrong-citation | 0 |

| Severity (non-faithful) | Count |
|---|---|
| high | 0 |
| medium | 1 |
| low | 6 |

## Dispositions: 0

The input sample holds no dispositions.

## Functions checked: 4

Behaviours found 37, missing from the cited rules 0.

- `make_stock_entry` (erpnext/stock/dashboard/item_dashboard.py): 8 found, 0 missing
- `get` (erpnext/stock/dashboard_chart_source/warehouse_wise_stock_value/warehouse_wise_stock_value.py): 8 found, 0 missing
- `get_data` (erpnext/stock/dashboard/item_dashboard.py): 12 found, 0 missing
- `get_stock_item_details` (erpnext/stock/doctype/quick_stock_balance/quick_stock_balance.py): 9 found, 0 missing

## High-severity findings

None.

## Other findings

- E-STK-REST-159 (inaccurate, medium): get_chargeable_qty (buying_controller.py 1149-1166) is the fallback basis of every Actual valuation charge spread, not only the returned-charge spread: _spread_charge_over_items is also called by distribute_actual_tax_amount (lines 1095 and 1097) and get_capitalized_valuation_tax (line 1201). Under the stated trigger the spread runs on the original document, which is not a return, so the return branch the rule describes (line 1160) can only be reached through those unnamed callers. An implementer would apply the rejected-quantity basis only to returns.
- E-STK-REST-059 (inaccurate, low): The item row (item_dashboard.py 46-59) is right. The edge case saying the quantity, stock and same-warehouse checks exist only in the dashboard dialog is false: Stock Entry runs its own checks when the draft is saved or submitted (stock_entry.py 1268 and 2217 reject identical source and target; negative stock is checked at ledger time). Only make_stock_entry skips them.
- E-STK-REST-008 (inaccurate, low): The field and sort handlers (stock_balance.js 9-72) reset start to 0. The statement says any change of filter does, but a click on an item or warehouse sets the filter without resetting start (stock_balance.js 92-104), as E-STK-REST-009 itself records.
- E-STK-REST-036 (incomplete, low): Cited line 738 inserts the repost block (repost button, or why reposting is unavailable) before the calculation of the entry that is the repost target. The layout omits it; E-STK-REST-029 describes the block itself.
- E-STK-REST-043 (inaccurate, low): The sentences after JS line 1015 apply to items not valued by batch or serial number; batch and serial items are diverted to own_rate_headline. The rule calls the former "pooled items", while in the code and in E-STK-REST-052 a pooled view (is_pooled_view, JS 1590-1592) means a batch or serial item without focus, the opposite set.
- E-STK-REST-041 (incomplete, low): Cited line 957 sends every batch or serial valued receipt to own_value_inward before any of the described receipt sentences; the rule states them for all receipts. E-STK-REST-042 describes the other sentences but not from these lines.
- E-STK-REST-001 (inaccurate, low): The trigger is "validate", but the controller class of Quick Stock Balance is empty and nothing described happens on validate; this is schema metadata. The described flags and field order match the JSON. Role permissions in the cited lines are stated by E-STK-REST-004.

## Patterns

- Most findings are about scope: a sentence or trigger claims more or less than the cited code (159 names one caller of a shared helper; 008 and 041 generalise one branch).
- Claims about code outside the citation were not checked by the author (059 edge case on where checks exist).
- The word "pooled" is used with opposite meanings in 043 and 052.
- The sample had no dispositions, so none were judged.
