---
title: "E-STK-PLAN: rules 001 to 120"
description: "Rule catalogue for Pick lists, reservation, reconciliation, material requests and putaway, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Pick lists, reservation, reconciliation, material requests and putaway](/kb/inventory/e-stk-plan/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-plan-001"></a>

### E-STK-PLAN-001 · Unique storage assignment

`validation` · trigger `validate` · applies to Putaway Rule · confidence high

When a Putaway Rule is saved, the system looks up any Putaway Rule with the same item (`item_code`) and `warehouse`, whether that rule is enabled or disabled. If the record found is not the one being saved, the save is refused. This is the first of the validation checks.

**Conditions**

- The lookup filters on item and warehouse only; company and the disabled flag are not filters.

**Refused when**

- A different Putaway Rule for the same item and warehouse exists: saving is refused as a duplicate, naming the item and warehouse.

**Evidence** [putaway_rule.py L44–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L44-L49) `PutawayRule.validate`; [putaway_rule.py L51–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L51-L61) `PutawayRule.validate_duplicate_rule`

---

<a id="e-stk-plan-002"></a>

### E-STK-PLAN-002 · Storage eligibility

`validation` · trigger `validate` · applies to Putaway Rule · confidence high

An enabled rule requires an active leaf warehouse and a cached stock item. Disabling bypasses both checks but never the company comparison.

**Conditions**

- An enabled rule requires an active leaf warehouse and a cached stock item.

**Refused when**

- An enabled rule for a group or inactive warehouse requires an active leaf instead.
- An enabled rule for a nonstock item identifies the invalid item.
- A warehouse outside the rule company prompts a company mismatch error.

**Evidence** [putaway_rule.py L44–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L44-L49) `PutawayRule.validate`; [putaway_rule.py L67–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L67-L88) `PutawayRule.validate_warehouse_and_company`

**Tests cited** `TestPutawayRule.test_putaway_rule_needs_an_enabled_ledger_warehouse_and_a_stock_item`

---

<a id="e-stk-plan-003"></a>

### E-STK-PLAN-003 · Normalize capacity

`calculation` · trigger `validate` · applies to Putaway Rule · confidence high

On every save of a Putaway Rule, including a disabled one, the stock unit (`stock_uom`) is set from the item, an empty rule unit (`uom`) is set to the stock unit, and `conversion_factor` and `stock_capacity` are recomputed and stored. No explicit rounding is applied to the product. This happens before the capacity check.

**Conditions**

- The computation does not depend on the `disable` flag.

**Steps**

1. Set `stock_uom` from the cached Item and default `uom` to it.
2. The conversion factor is one when the item code or item is missing or when the unit equals the stock unit.
3. Otherwise take the first matching unit conversion row of the item or its template (`variant_of`) whose item has the same stock unit, ordered by `has_variants` ascending.
4. When no row matches, use the general unit conversion between the two units; a missing or zero result becomes one.
5. Multiply the numeric factor by the numeric `capacity`.

**Refused when**

- The lookup refuses a stock item without a factor only for callers that set `throw_if_missing`; putaway does not set it, so this refusal never fires here.

**Edge cases**

- A unit with no conversion anywhere is treated as equal to the stock unit (factor one).
- During allocation, a transaction row without both a unit and an item code also gets factor one, and a zero factor from the lookup becomes one.

**Formula**

`stock_capacity` = `capacity` x `conversion_factor`

**Evidence** [putaway_rule.py L44–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L44-L49) `PutawayRule.validate`; [putaway_rule.py L108–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L108-L112) `PutawayRule.set_stock_capacity`; [putaway_rule.py L165–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L165-L169) `get_row_conversion_factor`; [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`

**Tests cited** `TestPutawayRule.test_putaway_rule_capacity_is_set_before_it_is_checked`, `TestPutawayRule.test_putaway_rules_multi_uom`

---

<a id="e-stk-plan-004"></a>

### E-STK-PLAN-004 · Capacity lower bound

`validation` · trigger `validate` · applies to Putaway Rule · confidence high

When an enabled Putaway Rule is saved, its stock capacity must not be smaller than the current stock of the item in the warehouse, taken from the latest stock ledger balance as of today at the current time (zero without a ledger entry). Equality is allowed. After that the entered `capacity` must be non-zero. A disabled rule skips both checks.

**Conditions**

- `disable` is not set.
- The saving user needs read permission on Item, because the balance lookup requires it.

**Steps**

1. Compare `stock_capacity` with the balance, both as unrounded numbers; refuse when capacity is smaller.
2. Refuse when `capacity` is zero or empty.

**Refused when**

- Stock capacity is below the current balance: the user is told the capacity must be greater than the existing stock, with quantity and stock unit.
- Entered capacity is zero or empty: the user is told capacity must be greater than zero.
- The user has no Item read permission: the balance lookup raises a permission error.

**Edge cases**

- There is no separate check against a negative capacity: a negative value passes only when the current balance is negative and not larger than the stock capacity.
- A rule can be disabled although stock already exceeds its capacity.

**Evidence** [putaway_rule.py L90–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L90-L106) `PutawayRule.validate_capacity`; [utils.py L151–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L151-L180) `_get_stock_balance`; [utils.py L207–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L207-L208) `_get_stock_balance`

**Tests cited** `TestPutawayRule.test_putaway_rule_can_be_disabled_when_stock_exceeds_its_capacity`

---

<a id="e-stk-plan-005"></a>

### E-STK-PLAN-005 · Priority floor

`validation` · trigger `validate` · applies to Putaway Rule · confidence high

The last validation applies even to disabled rules. Priority must be at least one.

**Conditions**

- A lower priority number fails with the minimum priority.

**Refused when**

- A lower priority number fails with the minimum priority.

**Evidence** [putaway_rule.py L44–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L44-L49) `PutawayRule.validate`; [putaway_rule.py L63–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L63-L65) `PutawayRule.validate_priority`

---

<a id="e-stk-plan-006"></a>

### E-STK-PLAN-006 · Available capacity

`calculation` · trigger `api:erpnext.stock.doctype.putaway_rule.putaway_rule.get_available_putaway_capacity; called-by:validate_putaway_capacity (without the rule permission check)` · applies to Putaway Rule · confidence high

The free space of a Putaway Rule is its stored `stock_capacity` minus the current stock balance of the rule item in the rule warehouse, never less than zero. The balance is the latest stock ledger quantity as of today at the current time, or zero without a ledger entry. The public method first checks read permission on the named rule; the internal function does not. Disabled rules are computed the same way.

**Conditions**

- The public method requires read permission on that Putaway Rule.
- The balance lookup requires read permission on Item for both callers.

**Steps**

1. Read `stock_capacity`, `item_code` and `warehouse` from the rule.
2. Subtract the balance and replace a result that is not positive by zero.

**Refused when**

- No read permission on the rule (public method): permission error.
- No read permission on Item: permission error from the balance lookup.
- The shared balance helper refuses an unknown inventory dimension field, but this caller passes no dimensions.

**Formula**

`free_space` = max(`stock_capacity` - `balance_qty`, 0)

**Evidence** [putaway_rule.py L116–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L116-L119) `get_available_putaway_capacity`; [putaway_rule.py L122–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L122-L128) `_get_available_putaway_capacity`; [putaway_rule.py L549–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L549-L549) `validate_putaway_capacity`; [utils.py L136–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L136-L208) `_get_stock_balance`

**Tests cited** `TestStockBalancePermissions.test_stock_balance_callers_require_item_read`

---

<a id="e-stk-plan-007"></a>

### E-STK-PLAN-007 · Preview authorization

`permission` · trigger `api:erpnext.stock.doctype.putaway_rule.putaway_rule.apply_putaway_rule; client (Apply Putaway Rule on Purchase Receipt and Stock Entry)` · applies to Purchase Receipt, Stock Entry · confidence high

The preview method that applies putaway rules to unsaved rows accepts only the voucher types Purchase Receipt and Stock Entry and requires write permission on that type. If the user has Company user restrictions that apply to the type and the given company is not among them, the call is refused. A user without Item read permission gets no result and nothing is allocated. Every distinct `serial_and_batch_bundle` named on the rows must be readable by the user, otherwise the call is refused; only then does the allocation run.

**Conditions**

- The browser runs it only after a company is chosen and only when the item table has rows; it sends the form rows with `sync` set and replaces the whole table with the returned rows, discarding their names and re-triggering the quantity handler.
- Server-side application before saving a document does not go through this method.

**Steps**

1. Check voucher type, write permission and company restriction.
2. Return nothing without Item read permission.
3. Parse the rows, collect the bundle names and compare the number of readable bundles (no page limit) with the number named.

**Refused when**

- Voucher type other than Purchase Receipt or Stock Entry: refused.
- No write permission on the voucher type: permission error.
- Company outside a non-empty allowed list: refused.
- Any named bundle missing or unreadable: refused.

**Evidence** [putaway_rule.py L132–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L132-L162) `apply_putaway_rule`; [transaction.js L3586–3616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3586-L3616) `<module>`

**Tests cited** `TestStockBalancePermissions.test_apply_putaway_rule_requires_form_write`, `TestPutawayRule.test_putaway_rule_preview_refuses_a_bundle_the_user_cannot_read`

---

<a id="e-stk-plan-008"></a>

### E-STK-PLAN-008 · Automatic allocation

`automation` · trigger `before_validate` · applies to Putaway Rule, Stock Entry, Purchase Receipt · confidence high

With items and `apply_putaway_rule` enabled, run allocation on nonreturn Purchase Receipts and on Material Receipt or Material Transfer stock entries. Only submission sets the strict shortage flag. Decode string items and interpret sync through JSON truthiness. The internal allocator itself does not filter purpose.

**Conditions**

- With items and `apply_putaway_rule` enabled, run allocation on nonreturn Purchase Receipts and on Material Receipt or Material Transfer stock entries.
- Only submission sets the strict shortage flag.

**Steps**

1. Only submission sets the strict shortage flag.
2. Decode string items and interpret sync through JSON truthiness.
3. The internal allocator itself does not filter purpose.

**Edge cases**

- Only submission sets the strict shortage flag.

**Evidence** [putaway_rule.py L172–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L172-L198) `_apply_putaway_rule`; [stock_entry.py L322–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L322-L335) `<module>`; [purchase_receipt.py L279–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L279-L285) `<module>`

**Tests cited** `TestPutawayRule.test_putaway_rule_on_stock_entry_material_transfer`, `TestPutawayRule.test_putaway_rule_on_stock_entry_material_receipt`, `TestPutawayRule.test_submit_is_refused_when_the_saved_qty_no_longer_fits`

---

<a id="e-stk-plan-009"></a>

### E-STK-PLAN-009 · Numeric convention across stock quantities

`calculation` · trigger `called-by:_apply_putaway_rule` · applies to Material Request, Pick List, Putaway Rule, Stock Reconciliation, Stock Reservation Entry · confidence high

Numeric coercion with `flt` strips commas and returns zero for missing or failed conversions. Without precision it leaves the float unrounded. With precision use explicit method then System Settings `rounding_method` then legacy bankers. Legacy rounds the scaled value to eight decimals, rounding exact halves toward positive infinity except at zero precision where ties go to even. Modern bankers rounds scaled magnitude to 12 decimals and treats distances from half below magnitude times two to the negative fifty-second power as ties if that tolerance is below half, then restores sign and scale. Commercial adds one signed floating spacing before nearest rounding unless spacing reaches a quarter step for finite input, when exact decimal quantization uses ties away from zero.

**Conditions**

- Numeric coercion with flt strips commas and returns zero for missing or failed conversions.
- Without precision it leaves the float unrounded.
- Legacy rounds the scaled value to eight decimals, rounding exact halves toward positive infinity except at zero precision where ties go to even.
- Modern bankers rounds scaled magnitude to 12 decimals and treats distances from half below magnitude times two to the negative fifty-second power as ties if that tolerance is below half, then restores sign and scale.
- Commercial adds one signed floating spacing before nearest rounding unless spacing reaches a quarter step for finite input, when exact decimal quantization uses ties away from zero.

**Steps**

1. Without precision it leaves the float unrounded.
2. With precision use explicit method then System Settings `rounding_method` then legacy bankers.
3. Legacy rounds the scaled value to eight decimals, rounding exact halves toward positive infinity except at zero precision where ties go to even.
4. Modern bankers rounds scaled magnitude to 12 decimals and treats distances from half below magnitude times two to the negative fifty-second power as ties if that tolerance is below half, then restores sign and scale.
5. Commercial adds one signed floating spacing before nearest rounding unless spacing reaches a quarter step for finite input, when exact decimal quantization uses ties away from zero.

**Settings**

- System Settings `rounding_method` selects the precision rounding convention.

**Refused when**

- An unknown method raises an invalid rounding method error.

**Edge cases**

- Without precision it leaves the float unrounded.

**Formula**

Scale by ten raised to precision and divide by the same scale after integer rounding.

**Evidence** [putaway_rule.py L194–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L194-L208) `_apply_putaway_rule`; [putaway_rule.py L200–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L200-L202) `_apply_putaway_rule.is_pending`; [putaway_rule.py L204–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L204-L208) `_apply_putaway_rule.get_row_stock_qty`; [data.py L1123–1164](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1164) `<module>`; [data.py L1242–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1337) `<module>`

---

<a id="e-stk-plan-010"></a>

### E-STK-PLAN-010 · Recognize pending stock

`calculation` · trigger `called-by:_apply_putaway_rule` · applies to Putaway Rule · confidence high

Use supplied numeric factor or resolve as in [E-STK-PLAN-003](/kb/rules/e-stk-plan-1/#e-stk-plan-003). Parse serial lists unchanged or split comma and newline text, trimming and dropping blanks. A row remains pending when either quantity rounded to child quantity precision or its stock equivalent rounded to `transfer_qty` precision for Stock Entry Detail or `stock_qty` precision for Purchase Receipt Item is positive. Otherwise, or without item code, copy unchanged quantities and retain rejects, preferring target then source then ordinary warehouse.

**Conditions**

- A row remains pending when either quantity rounded to child quantity precision or its stock equivalent rounded to `transfer_qty` precision for Stock Entry Detail or `stock_qty` precision for Purchase Receipt Item is positive.
- Otherwise, or without item code, copy unchanged quantities and retain rejects, preferring target then source then ordinary warehouse.

**Steps**

1. Parse serial lists unchanged or split comma and newline text, trimming and dropping blanks.
2. A row remains pending when either quantity rounded to child quantity precision or its stock equivalent rounded to `transfer_qty` precision for Stock Entry Detail or `stock_qty` precision for Purchase Receipt Item is positive.
3. Otherwise, or without item code, copy unchanged quantities and retain rejects, preferring target then source then ordinary warehouse.

**Edge cases**

- The resolved conversion factor is assigned to the input row before the pending test. A document row keeps it even when the table is not replaced, while a plain mapping is copied first and stays unchanged.

**Formula**

`pending_stock_qty` = `pending_qty` × `conversion_factor`

**Evidence** [putaway_rule.py L194–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L194-L210) `_apply_putaway_rule`; [putaway_rule.py L200–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L200-L202) `_apply_putaway_rule.is_pending`; [putaway_rule.py L204–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L204-L208) `_apply_putaway_rule.get_row_stock_qty`; [putaway_rule.py L212–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L212-L231) `_apply_putaway_rule`; [putaway_rule.py L165–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L165-L169) `get_row_conversion_factor`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `<module>`

**Tests cited** `TestPutawayRule.test_submit_is_refused_for_a_shortfall_below_stock_precision`, `TestPutawayRule.test_submit_is_refused_for_a_shortfall_below_row_precision`, `TestPutawayRule.test_rejected_qty_is_kept_when_the_accepted_qty_rounds_to_zero`, `TestPutawayRule.test_putaway_rule_keeps_rows_sent_without_stock_qty`

---

<a id="e-stk-plan-011"></a>

### E-STK-PLAN-011 · Choose storage order

`calculation` · trigger `called-by:_apply_putaway_rule` · applies to Putaway Rule · confidence high

Cache enabled rules per item and company in ascending priority then descending entered capacity order, subtracting today's stock from stock capacity with zero floor. Exclude source warehouse on each row. Without candidates retain the row including rejects, but with only full candidates record the entire quantity as unassigned. Otherwise sort positive vacancies by ascending priority then descending free space, retaining query order on ties.

**Conditions**

- Exclude source warehouse on each row.
- Without candidates retain the row including rejects, but with only full candidates record the entire quantity as unassigned.
- Otherwise sort positive vacancies by ascending priority then descending free space, retaining query order on ties.

**Steps**

1. Exclude source warehouse on each row.
2. Without candidates retain the row including rejects, but with only full candidates record the entire quantity as unassigned.
3. Otherwise sort positive vacancies by ascending priority then descending free space, retaining query order on ties.

**Edge cases**

- Without candidates retain the row including rejects, but with only full candidates record the entire quantity as unassigned.
- Otherwise sort positive vacancies by ascending priority then descending free space, retaining query order on ties.

**Formula**

`free_space` = max(`stock_capacity` − `balance_qty`, 0)

**Evidence** [putaway_rule.py L233–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L233-L245) `_apply_putaway_rule`; [putaway_rule.py L355–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L355-L357) `get_ordered_putaway_rules`; [putaway_rule.py L360–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L360-L371) `get_item_putaway_rules`; [putaway_rule.py L374–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L374-L383) `select_vacant_rules`

**Tests cited** `TestPutawayRule.test_putaway_rules_priority`, `TestPutawayRule.test_putaway_rules_with_same_priority`, `TestPutawayRule.test_putaway_rules_with_reoccurring_item`, `TestPutawayRule.test_putaway_rule_free_space_is_shared_across_source_warehouses`

---

<a id="e-stk-plan-012"></a>

### E-STK-PLAN-012 · Consume shared space

`calculation` · trigger `called-by:_apply_putaway_rule` · applies to Putaway Rule · confidence high

Walk the vacant rules in order while pending stock remains. Each allocation is the smaller of the pending stock quantity and the rule's `free_space`, divided by the conversion factor. For a whole-number unit the result is floored and a zero result skips to the next rule. Rows built this way replace the source row, so any quantity left unplaced is only listed as unassigned and gets no row of its own. A rule's remaining space is reduced as it is used, and later rows of the same item see the reduced figure.

**Conditions**

- The row still has pending quantity and at least one vacant rule outside its source warehouse.
- A rule is used only while pending quantity remains and its `free_space` is not zero.

**Steps**

1. Divide the stock quantity taken by `conversion_factor`, then floor it when the unit is flagged `must_be_whole_number` and recompute the stock quantity from the floored figure.
2. Append one allocated row per rule used. Only the first keeps the rejected quantity and rejected bundle.
3. Add each row's rounded stock quantity to the allocated total, then subtract the unrounded allocation from the pending quantity, pending stock quantity and rule space.
4. If anything is still pending, record the item and pending quantity as unassigned.

**Edge cases**

- The unassigned remainder, or the whole row when every rule is full, is missing from the replacement table. Outside submission the draft therefore ends up with a smaller quantity if the table is replaced.
- The rule list is read once per item per call, so rows of the same item share the remaining space.

**Formula**

Allocated stock equals allocated transaction units times the factor.

**Evidence** [putaway_rule.py L247–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L247-L283) `_apply_putaway_rule`; [putaway_rule.py L210–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L210-L245) `_apply_putaway_rule`

**Tests cited** `TestPutawayRule.test_putaway_rules_with_insufficient_capacity`, `TestPutawayRule.test_putaway_rules_multi_uom`, `TestPutawayRule.test_putaway_rules_multi_uom_whole_uom`, `TestPutawayRule.test_putaway_rules_skip_undersized_whole_uom_rule`, `TestPutawayRule.test_putaway_rule_on_stock_entry_material_transfer_reoccuring_item`

---

<a id="e-stk-plan-013"></a>

### E-STK-PLAN-013 · Prevent split loss

`validation` · trigger `called-by:_apply_putaway_rule` · applies to Putaway Rule · confidence high

Only after pending balances clear, compare rounded accumulated allocations against original stock. For each allocation and the original, round receipt quantity to row precision before conversion but use raw Stock Entry quantity, then round the product to stock precision. Round the sum again to stock precision.

**Conditions**

- Only after pending balances clear, compare rounded accumulated allocations against original stock.
- For each allocation and the original, round receipt quantity to row precision before conversion but use raw Stock Entry quantity, then round the product to stock precision.
- The row has no pending quantity left after the rules were applied.

**Steps**

1. For each allocation and the original, round receipt quantity to row precision before conversion but use raw Stock Entry quantity, then round the product to stock precision.
2. Round the sum again to stock precision.

**Refused when**

- If allocated stock falls short, identify the row, item and both totals and suggest changing quantity or disabling allocation.

**Edge cases**

- Only after pending balances clear, compare rounded accumulated allocations against original stock.
- The check runs only for rows whose pending quantity was fully placed, and it refuses draft saves as well as submission.

**Formula**

Stock equivalent equals rounded product of applicable quantity and factor.

**Evidence** [putaway_rule.py L194–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L194-L208) `_apply_putaway_rule`; [putaway_rule.py L200–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L200-L202) `_apply_putaway_rule.is_pending`; [putaway_rule.py L204–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L204-L208) `_apply_putaway_rule.get_row_stock_qty`; [putaway_rule.py L284–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L284-L289) `_apply_putaway_rule`; [putaway_rule.py L304–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L304-L312) `validate_rounding_shortfall`

**Tests cited** `TestPutawayRule.test_submit_a_fractional_qty_split_across_rules`, `TestPutawayRule.test_split_is_refused_when_its_rounded_rows_add_up_to_less`

---

<a id="e-stk-plan-014"></a>

### E-STK-PLAN-014 · Handle incomplete allocation

`state` · trigger `called-by:_apply_putaway_rule` · applies to Putaway Rule · confidence high

After all rows are processed, list every unassigned item and quantity. On submission this list is an error, and otherwise it is a warning and processing continues. When the allocated table is non-empty and differs from the input, split the picked bundles, overwrite the input table in place and show an applied alert. The rows are returned only for client-side (`sync`) calls.

**Conditions**

- At least one row of the allocated table must exist and `_items_changed` must report a difference before the table is replaced.
- The strict shortage refusal applies only when `on_submit` is set.

**Steps**

1. Raise or show the unassigned list, depending on `on_submit`.
2. If the output changed, split bundles, keeping the original bundle only for calls that are not `sync`.
3. Replace the table contents and alert, then return the table only when `sync` is set.

**Refused when**

- With `on_submit` set, any unassigned quantity refuses the submission and lists each item with its unassigned quantity.

**Edge cases**

- When every row is unassigned the allocated table is empty, so the original rows are left as they were.
- A warning on a draft can accompany a replaced table that no longer holds the unassigned quantity.

**Evidence** [putaway_rule.py L291–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L291-L301) `_apply_putaway_rule`; [putaway_rule.py L497–521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L497-L521) `show_unassigned_items_message`

**Tests cited** `TestPutawayRule.test_submit_is_refused_when_the_saved_qty_no_longer_fits`, `TestPutawayRule.test_putaway_rules_with_insufficient_capacity`

---

<a id="e-stk-plan-015"></a>

### E-STK-PLAN-015 · Detect actual changes

`validation` · trigger `called-by:_apply_putaway_rule` · applies to Putaway Rule · confidence high

Different lengths require replacement. Otherwise sort by item, destination, stock amount, then serial text, inserting received amount before serial text outside Stock Entry. Use string and float coercion for sorting but compare raw values of these fields in paired rows, ignoring names and other changes.

**Conditions**

- Different lengths require replacement.
- Otherwise sort by item, destination, stock amount, then serial text, inserting received amount before serial text outside Stock Entry.
- Use string and float coercion for sorting but compare raw values of these fields in paired rows, ignoring names and other changes.

**Steps**

1. Otherwise sort by item, destination, stock amount, then serial text, inserting received amount before serial text outside Stock Entry.
2. Use string and float coercion for sorting but compare raw values of these fields in paired rows, ignoring names and other changes.

**Edge cases**

- Otherwise sort by item, destination, stock amount, then serial text, inserting received amount before serial text outside Stock Entry.

**Evidence** [putaway_rule.py L315–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L315-L352) `_items_changed`

**Tests cited** `TestPutawayRule.test_putaway_rule_keeps_the_picked_bundle_when_only_the_target_changes`

---

<a id="e-stk-plan-016"></a>

### E-STK-PLAN-016 · Build allocated row

`state` · trigger `called-by:_apply_putaway_rule` · applies to Putaway Rule · confidence high

Deep copy each row with blank name and consecutive index starting at one. Set allocated quantity and optional rule, then target warehouse and transfer quantity for Stock Entry Detail or warehouse, stock and received quantities otherwise. Unless retaining rejects, zero receipt rejects and clear rejected bundle. Consume a prefix of remaining serials of integer stock length using unity for missing factor, joining with newlines when the input list is nonempty. Clear the main bundle for legacy mode or any original serial or batch field.

**Conditions**

- Set allocated quantity and optional rule, then target warehouse and transfer quantity for Stock Entry Detail or warehouse, stock and received quantities otherwise.
- Unless retaining rejects, zero receipt rejects and clear rejected bundle.
- Consume a prefix of remaining serials of integer stock length using unity for missing factor, joining with newlines when the input list is nonempty.
- Clear the main bundle for legacy mode or any original serial or batch field.

**Steps**

1. Set allocated quantity and optional rule, then target warehouse and transfer quantity for Stock Entry Detail or warehouse, stock and received quantities otherwise.
2. Unless retaining rejects, zero receipt rejects and clear rejected bundle.
3. Consume a prefix of remaining serials of integer stock length using unity for missing factor, joining with newlines when the input list is nonempty.
4. Clear the main bundle for legacy mode or any original serial or batch field.

**Edge cases**

- Unless retaining rejects, zero receipt rejects and clear rejected bundle.
- The warehouse and quantity fields written depend on the row's own `doctype`. A row that is not marked as a Stock Entry Detail takes the receipt fields.
- The serial count taken is the integer part of the allocated stock quantity, and the serial list is shortened so the next row starts where this one stopped.
- A row without serial numbers keeps whatever serial text the copy already had.

**Formula**

Stock or transfer quantity equals allocation times factor. Received quantity equals allocation plus retained rejects.

**Evidence** [putaway_rule.py L386–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L386-L419) `add_row`; [putaway_rule.py L524–530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L524-L530) `get_serial_nos_to_allocate`

**Tests cited** `TestPutawayRule.test_putaway_rule_keeps_the_rejected_qty`, `TestPutawayRule.test_putaway_rule_splits_serials_by_stock_qty`, `TestPutawayRule.test_putaway_rule_keeps_the_rejected_bundle_on_the_first_row_only`

---

<a id="e-stk-plan-017"></a>

### E-STK-PLAN-017 · Reassign selected bundles

`state` · trigger `called-by:_apply_putaway_rule` · applies to Putaway Rule · confidence high

Group linked rows by bundle and fetch matching bundles. Keep a single share equal in absolute stock quantity at total precision if outward or already at destination. Otherwise slice in row order, clearing empty links. Reuse the original only for the first row outside sync, otherwise copy with all fields, replace entries, set inward warehouse to destination, save and relink.

**Conditions**

- Keep a single share equal in absolute stock quantity at total precision if outward or already at destination.
- Otherwise slice in row order, clearing empty links.
- Reuse the original only for the first row outside sync, otherwise copy with all fields, replace entries, set inward warehouse to destination, save and relink.

**Steps**

1. Keep a single share equal in absolute stock quantity at total precision if outward or already at destination.
2. Otherwise slice in row order, clearing empty links.
3. Reuse the original only for the first row outside sync, otherwise copy with all fields, replace entries, set inward warehouse to destination, save and relink.

**Edge cases**

- Otherwise slice in row order, clearing empty links.

**Evidence** [putaway_rule.py L295–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L295-L296) `_apply_putaway_rule`; [putaway_rule.py L422–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L422-L467) `_split_bundles`

**Tests cited** `TestPutawayRule.test_putaway_rule_splits_the_picked_batch_bundle`, `TestPutawayRule.test_putaway_rule_keeps_the_picked_bundle_when_only_the_target_changes`, `TestPutawayRule.test_putaway_rule_preview_leaves_the_saved_bundle_alone`, `TestPutawayRule.test_putaway_rule_moves_the_receipt_bundle_to_the_rule_warehouse`

---

<a id="e-stk-plan-018"></a>

### E-STK-PLAN-018 · Partition batch entries

`calculation` · trigger `called-by:_split_bundles` · applies to Putaway Rule · confidence high

Round each requested magnitude to bundle precision and take entries sequentially until filled or exhausted. Copy without default fields and assign positive take, rounding both remainders after subtraction. Advance only on exhaustion and retain empty shares.

**Conditions**

- Round each requested magnitude to bundle precision and take entries sequentially until filled or exhausted.
- Copy without default fields and assign positive take, rounding both remainders after subtraction.
- Advance only on exhaustion and retain empty shares.

**Steps**

1. Copy without default fields and assign positive take, rounding both remainders after subtraction.
2. Advance only on exhaustion and retain empty shares.

**Formula**

Take the minimum of remaining absolute entry quantity and outstanding share.

**Evidence** [putaway_rule.py L470–494](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L470-L494) `_slice_entries`

**Tests cited** `TestPutawayRule.test_putaway_rule_splits_the_picked_batch_bundle`

---

<a id="e-stk-plan-019"></a>

### E-STK-PLAN-019 · Net capacity check

`validation` · trigger `called-by:StockController.validate_putaway_capacity` · applies to Putaway Rule · confidence high

Skip the check when no enabled Putaway Rule exists anywhere. Net the voucher's stock movements per item and warehouse, ignoring movements without a warehouse, and keep only nets that stay positive at `stock_capacity` precision. For each enabled rule on those exact pairs, refuse the voucher when the net exceeds the rule's current free space. Free space is capacity less today's stock balance, floored at zero, and is rounded to the same precision.

**Conditions**

- At least one enabled Putaway Rule exists.

**Steps**

1. Sum the signed stock-unit movements for each item and warehouse pair.
2. Fetch enabled rules for the item set and warehouse set and discard cross-pairs that no movement has.
3. Compare each positive net with the rule's free space rounded to `stock_capacity` precision.

**Refused when**

- Excess receipts identify item, warehouse, net and free space and ask for quantity or rule adjustment.

**Edge cases**

- Stock that leaves and re-enters the same warehouse in one voucher cancels out and takes no space.
- Free space is computed from the balance as of today, not the voucher posting date, and without a permission check.
- Pairs with no enabled rule are unlimited.

**Porting notes**

- There is no explicit capacity lock in this check.

**Formula**

Net receipt equals rounded sum of signed movements.

**Evidence** [putaway_rule.py L533–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L533-L551) `validate_putaway_capacity`; [putaway_rule.py L554–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L554-L565) `get_enabled_putaway_rules`; [putaway_rule.py L568–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L568-L578) `_prepare_over_receipt_message`; [putaway_rule.py L122–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L122-L128) `_get_available_putaway_capacity`

**Tests cited** `TestPutawayRule.test_validate_over_receipt_in_warehouse`, `TestPutawayRule.test_sales_return_over_capacity_is_refused`, `TestPutawayRule.test_return_of_a_product_bundle_over_capacity_is_refused`, `TestPutawayRule.test_internal_transfer_over_capacity_is_refused`, `TestPutawayRule.test_rejected_qty_over_capacity_is_refused`, `TestPutawayRule.test_stock_moved_within_a_full_warehouse_is_allowed`

---

<a id="e-stk-plan-020"></a>

### E-STK-PLAN-020 · Capacity preview

`defaulting` · trigger `client` · applies to Putaway Rule · confidence high

Restrict warehouse choices to company leaf nodes. On unit change with item and unit, successful conversion lookup replaces factor and stock capacity. Capacity edits recalculate using the existing numeric factor.

**Conditions**

- On unit change with item and unit, successful conversion lookup replaces factor and stock capacity.

**Steps**

1. On unit change with item and unit, successful conversion lookup replaces factor and stock capacity.
2. Capacity edits recalculate using the existing numeric factor.

**Edge cases**

- Only a unit change fetches a factor. Changing the item or clearing the unit leaves the earlier factor and capacity in stock units in place until edited again.

**Formula**

`stock_capacity` = `capacity` × `conversion_factor`

**Evidence** [putaway_rule.js L4–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.js#L4-L38) `<module>`

---

<a id="e-stk-plan-021"></a>

### E-STK-PLAN-021 · Rule list

`report` · trigger `client` · applies to Putaway Rule · confidence high

Show disabled rules in dark grey and active rules in blue with corresponding disable filters. Offer the Warehouse Capacity Summary route.

**Evidence** [putaway_rule_list.js L1–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule_list.js#L1-L17) `<module>`

---

<a id="e-stk-plan-022"></a>

### E-STK-PLAN-022 · Sales demand links

`state` · trigger `called-by:MaterialRequest.on_submit` · applies to Material Request · confidence high

Submission and cancellation refresh previous document progress. Route `stock_qty` to `requested_qty` by linked Sales Order Item against `stock_qty` and by linked Packed Item against component quantity, with Sales Order as parent.

**Evidence** [material_request.py L102–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L102-L125) `MaterialRequest.__init__`; [material_request.py L379–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L379-L384) `MaterialRequest.on_submit`; [material_request.py L461–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L461-L466) `MaterialRequest.on_cancel`

**Tests cited** `TestMaterialRequest.test_subcontracting_requested_qty_from_sales_order`, `TestMaterialRequest.test_manufacture_request_from_sales_order_updates_requested_qty`

---

<a id="e-stk-plan-023"></a>

### E-STK-PLAN-023 · Request validation sequence

`validation` · trigger `validate` · applies to Material Request · confidence high

Saving or submitting a Material Request runs `validate` in a fixed order. It first removes type-specific leftovers and checks the purpose, then runs the inherited controller checks, then dates, line amounts, held or closed Sales Orders, agreement with the linked Sales Order rows and whole-number units for both `qty` and `stock_qty`. A blank status then becomes Draft and is checked, the buying row checks run, and finally the title, header warehouses, production plan ceiling and buying price list are handled. A failure at any step stops the save.

**Conditions**

- The call that would limit quantities against the Sales Order (`validate_qty_against_so`) is commented out, so it never runs here.

**Steps**

1. Clear source warehouses and check the purpose ([E-STK-PLAN-034](/kb/rules/e-stk-plan-1/#e-stk-plan-034)).
2. Run the inherited controller validation.
3. Check required dates, set amounts, screen Sales Orders, compare with previous documents and check whole units.
4. Default and check the status, then run `validate_for_items`.
5. Set the title, reset header warehouse defaults, check the plan ceiling and set the price list.

**Refused when**

- A linked Sales Order that is on hold or closed blocks the save ([E-STK-PLAN-395](/kb/rules/e-stk-plan-4/#e-stk-plan-395)).
- A row that disagrees with its Sales Order or Sales Order Item is refused ([E-STK-PLAN-396](/kb/rules/e-stk-plan-4/#e-stk-plan-396)).
- A fractional quantity in a whole-number unit is refused ([E-STK-PLAN-388](/kb/rules/e-stk-plan-4/#e-stk-plan-388)).

**Evidence** [material_request.py L188–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L188-L232) `MaterialRequest.validate`; [material_request.py L130–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L130-L144) `MaterialRequest.validate_with_previous_doc`

**Tests cited** `TestMaterialRequest.test_whole_number_stock_qty_must_not_be_fractional`, `TestMaterialRequest.test_item_change_on_sales_order_row_is_blocked`

---

<a id="e-stk-plan-024"></a>

### E-STK-PLAN-024 · Dormant order ceiling

`validation` · trigger `called-by:MaterialRequest.validate_qty_against_so` · applies to Material Request · confidence high

Normal validation leaves this check disabled. If invoked directly, group request quantities by linked sales order and item and add quantities of other submitted request rows. Compare against summed submitted order stock units, treating missing sums as zero and skipping a zero limit.

**Conditions**

- If invoked directly, group request quantities by linked sales order and item and add quantities of other submitted request rows.
- Compare against summed submitted order stock units, treating missing sums as zero and skipping a zero limit.

**Steps**

1. If invoked directly, group request quantities by linked sales order and item and add quantities of other submitted request rows.
2. Compare against summed submitted order stock units, treating missing sums as zero and skipping a zero limit.

**Refused when**

- A total above a nonzero order quantity reports remaining allowance for the item and order.

**Edge cases**

- The other requests' total leaves out this request and counts only submitted ones; it adds their `qty` in transaction units, while the order total is in `stock_qty`.
- Rows without a `sales_order` are ignored.
- The active submission ceiling is covered by [E-STK-PLAN-414](/kb/rules/e-stk-plan-4/#e-stk-plan-414) and [E-STK-PLAN-415](/kb/rules/e-stk-plan-4/#e-stk-plan-415).

**Formula**

Remaining equals order stock minus other requested transaction units.

**Evidence** [material_request.py L146–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L146-L181) `MaterialRequest.validate_qty_against_so`; [material_request.py L223–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L223-L226) `MaterialRequest.validate`

---

<a id="e-stk-plan-025"></a>

### E-STK-PLAN-025 · Request valuation

`calculation` · trigger `validate` · applies to Material Request · confidence high

For every item multiply numeric transaction quantity by numeric rate and write amount rounded once to the child amount precision. Missing operands become zero.

**Conditions**

- For every item multiply numeric transaction quantity by numeric rate and write amount rounded once to the child amount precision.

**Edge cases**

- Missing operands become zero.

**Formula**

Round `qty` × `rate` at the precision of `amount`.

**Evidence** [material_request.py L183–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L183-L186) `MaterialRequest.set_item_amounts`; [material_request.py L193–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L193-L194) `MaterialRequest.validate`

**Tests cited** `TestMaterialRequest.test_amount_follows_qty_and_rate`

---

<a id="e-stk-plan-026"></a>

### E-STK-PLAN-026 · Required dates

`defaulting` · trigger `validate` · applies to Material Request · confidence high

During validation and before edits after submission, skip empty tables. Set the header to the earliest supplied row date if any, otherwise retain its date. Fill blank rows from it and compare each date against the transaction date when present.

**Conditions**

- During validation and before edits after submission, skip empty tables.
- Set the header to the earliest supplied row date if any, otherwise retain its date.
- Fill blank rows from it and compare each date against the transaction date when present.

**Steps**

1. Set the header to the earliest supplied row date if any, otherwise retain its date.
2. Fill blank rows from it and compare each date against the transaction date when present.

**Refused when**

- An earlier row date identifies the row and forbidden date ordering.
- No header or row date prompts for a schedule date.

**Evidence** [material_request.py L193–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L193-L193) `MaterialRequest.validate`; [material_request.py L321–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L321-L322) `MaterialRequest.before_update_after_submit`; [buying_controller.py L2102–2132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2102-L2132) `<module>`

---

<a id="e-stk-plan-027"></a>

### E-STK-PLAN-027 · Accepted input states

`validation` · trigger `validate` · applies to Material Request · confidence high

A blank status becomes Draft. Allow Draft, Submitted, Stopped, Cancelled, Pending, Partially Ordered, Ordered, Issued, Transferred and Received.

**Conditions**

- Any other input, including a partial receipt state, prompts for an allowed status.

**Refused when**

- Any other input, including a partial receipt state, prompts for an allowed status.

**Evidence** [material_request.py L200–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L200-L219) `MaterialRequest.validate`; [status_updater.py L19–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L19-L21) `<module>`

---

<a id="e-stk-plan-028"></a>

### E-STK-PLAN-028 · Refresh buying rows

`validation` · trigger `validate` · applies to Material Request · confidence high

On every validation each request row gets `projected_qty` from the Bin of its item and warehouse, and `ordered_qty` and `received_qty` are reset to zero. The row is then refused if the item does not exist, if a stock item with a quantity has no warehouse, or if the item is past its end of life or disabled. After all rows, repeated rows are refused unless Buying Settings `allow_multiple_items` is on. The duplicate key also names purchase, request and quotation reference fields, but request rows do not carry them, so in practice two rows with the same item code are duplicates even with different warehouses or dates.

**Conditions**

- Rows without an item code are left out of the duplicate test.
- The warehouse rule does not apply to rows marked `delivered_by_supplier`.

**Steps**

1. For each row set the stock levels, load the item, check the warehouse, then check item lifetime.
2. Test duplicates once after the loop.

**Settings**

- Buying Settings `allow_multiple_items` permits repeated tuples.

**Refused when**

- An item that does not exist is reported with the row number.
- A stock item with a quantity and no warehouse is refused unless supplier delivered.
- An item past its end of life or disabled is refused.
- The same item entered more than once is refused when multiple items are not allowed.

**Edge cases**

- Because the two completion counters are zeroed here, values sent in by an import or API call do not survive validation.

**Formula**

`projected_qty` = Bin `projected_qty`, or zero when there is no Bin.

**Evidence** [material_request.py L221–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L221-L221) `MaterialRequest.validate`; [utils.py L54–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L54-L124) `<module>`

**Tests cited** `TestMaterialRequest.test_material_request_qty`, `TestMaterialRequest.test_warehouse_company_validation`

---

<a id="e-stk-plan-029"></a>

### E-STK-PLAN-029 · Request title

`defaulting` · trigger `validate` · applies to Material Request · confidence high

Keep a supplied title. Otherwise form a localized title from request type and the first three item names in row order separated by commas and spaces, truncating to 100 characters.

**Conditions**

- Otherwise form a localized title from request type and the first three item names in row order separated by commas and spaces, truncating to 100 characters.

**Edge cases**

- Otherwise form a localized title from request type and the first three item names in row order separated by commas and spaces, truncating to 100 characters.

**Evidence** [material_request.py L223–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L223-L223) `MaterialRequest.validate`; [material_request.py L373–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L373-L377) `MaterialRequest.set_title`

---

<a id="e-stk-plan-030"></a>

### E-STK-PLAN-030 · Bulk warehouse defaults

`defaulting` · trigger `validate` · applies to Material Request · confidence high

Process destination then source. For a saved request with a changed nonempty default and no changed existing row warehouse, copy to existing rows and recheck write permission. Destination copying includes packed rows and excludes supplier delivery. Clear each default when its item rows have multiple distinct values, excluding supplier deliveries for destination.

**Conditions**

- For a saved request with a changed nonempty default and no changed existing row warehouse, copy to existing rows and recheck write permission.
- Clear each default when its item rows have multiple distinct values, excluding supplier deliveries for destination.

**Steps**

1. For a saved request with a changed nonempty default and no changed existing row warehouse, copy to existing rows and recheck write permission.
2. Destination copying includes packed rows and excludes supplier delivery.
3. Clear each default when its item rows have multiple distinct values, excluding supplier deliveries for destination.

**Refused when**

- A propagated change without write access fails.

**Evidence** [material_request.py L228–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L228-L229) `MaterialRequest.validate`; [transaction_base.py L254–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L254-L300) `<module>`

---

<a id="e-stk-plan-031"></a>

### E-STK-PLAN-031 · Buying price list check and fallback

`defaulting` · trigger `validate` · applies to Material Request · confidence high

A buying price list typed on the request is checked first by the inherited validation, which refuses a list that is disabled or not marked for buying. So the later cleanup in `set_buying_price_list` never silently replaces a bad list during a normal save. That step keeps a valid list, and when the field is empty it takes the user's default buying price list, only if that list is enabled, is a buying list and the user may read it. Otherwise the field stays empty.

**Conditions**

- The inherited check runs only when the field is filled.
- The default list is used only when it passes the enabled, buying and read-permission tests.

**Steps**

1. Refuse an unusable supplied list during inherited validation.
2. At the end of validation keep a valid list or try the default.

**Refused when**

- A disabled price list is refused as disabled.
- A list not marked for buying is refused as unusable on a buying transaction.

**Edge cases**

- A list name that no longer exists is reported as disabled, because no record is found.

**Evidence** [material_request.py L232–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L232-L232) `MaterialRequest.validate`; [material_request.py L234–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L234-L245) `MaterialRequest.set_buying_price_list`; [material_request.py L703–704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L703-L704) `is_valid_buying_price_list`; [accounts_controller.py L320–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L320-L320) `AccountsController.validate`; [accounts_controller.py L452–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L452-L497) `AccountsController.validate_price_list`

---

<a id="e-stk-plan-032"></a>

### E-STK-PLAN-032 · Selective repricing

`calculation` · trigger `on_update` · applies to Material Request · confidence high

When an already saved request is saved with a different, non-empty `buying_price_list`, every row is repriced from Item Price for that list and `transaction_date`, ignoring customer and supplier specific prices. Prices in the row unit or with no unit are read, ordered by batch, then latest `valid_from`, then unit; the first one whose packing unit is blank or divides the row quantity exactly is used. Only when no price at all exists for the row unit is the stock unit tried, without a packing-unit test. A price in another unit is multiplied by `conversion_factor` unless the list has `price_not_uom_dependent`. A found rate is written straight to `price_list_rate`, `rate` and `amount`; other rows keep their values, and a notice says rates were updated even if none changed.

**Conditions**

- A before-save copy exists and the price list value changed.
- Only prices valid on the transaction date count, with open ends treated as very old or far future.
- Prices that exist for the row unit but fit no packing unit, or a row with no quantity, give no rate and no stock-unit fallback.

**Steps**

1. Read the list's unit-dependence flag.
2. Look up a rate for each row.
3. Store rate and rounded amount directly in the database and show the notice.

**Settings**

- Price List `price_not_uom_dependent` suppresses factor multiplication.

**Edge cases**

- A price with a blank unit that matches is also multiplied by the factor when the list depends on units.
- Nothing is repriced on first save.

**Formula**

`amount` = rate × `qty`, rounded to the amount precision; converted rate = stock-unit price × `conversion_factor`, not rounded.

**Evidence** [material_request.py L247–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L247-L253) `MaterialRequest.on_update`; [material_request.py L255–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L255-L289) `MaterialRequest.update_item_rates`; [get_item_details.py L1489–1496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1489-L1496) `get_item_price`; [get_item_details.py L1542–1572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1542-L1572) `_get_item_price_query`; [get_item_details.py L1575–1585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1575-L1585) `_order_item_prices`; [get_item_details.py L1620–1658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1620-L1658) `get_price_list_rate_for`; [get_item_details.py L1691–1699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1691-L1699) `get_prices_fitting_packing_unit`

**Tests cited** `TestMaterialRequest.test_item_rates_refresh_only_on_price_list_change`

---

<a id="e-stk-plan-033"></a>

### E-STK-PLAN-033 · Cumulative plan ceiling

`validation` · trigger `validate` · applies to Material Request · confidence high

Load named plan rows once for items with a plan detail reference, otherwise skip. Divide each stock quantity by plan factor or unity and accumulate unrounded by reference. At current row quantity precision compare the greater of rounded individual and running values with rounded remaining plan quantity.

**Conditions**

- Load named plan rows once for items with a plan detail reference, otherwise skip.

**Steps**

1. Divide each stock quantity by plan factor or unity and accumulate unrounded by reference.
2. At current row quantity precision compare the greater of rounded individual and running values with rounded remaining plan quantity.

**Refused when**

- Excess reports item and available plan units.

**Formula**

Remaining plan units equal the planned quantity less prior requests, rounded at the request quantity precision. Incoming plan units equal stock quantity divided by the plan conversion factor or unity.

**Evidence** [material_request.py L231–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L231-L231) `MaterialRequest.validate`; [material_request.py L291–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L291-L309) `MaterialRequest.validate_pp_qty`; [material_request.py L311–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L311-L319) `MaterialRequest.get_plan_items`; [material_request.py L659–660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L659-L660) `get_qty_in_plan_uom`

**Tests cited** `TestMaterialRequest.test_production_plan_qty_with_repeated_references`, `TestMaterialRequest.test_production_plan_requested_qty_follows_the_stock_qty`

---

<a id="e-stk-plan-034"></a>

### E-STK-PLAN-034 · Clear stale type fields

`defaulting` · trigger `validate` · applies to Material Request · confidence high

Before inherited checks clear every source warehouse outside Material Transfer. Keep customer only on Customer Provided and run its item checks there. Run subcontract checks only for Subcontracting.

**Conditions**

- Before inherited checks clear every source warehouse outside Material Transfer.
- Keep customer only on Customer Provided and run its item checks there.
- Run subcontract checks only for Subcontracting.

**Steps**

1. Keep customer only on Customer Provided and run its item checks there.
2. Run subcontract checks only for Subcontracting.

**Evidence** [material_request.py L188–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L188-L191) `MaterialRequest.validate`; [material_request.py L324–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L324-L330) `MaterialRequest.clear_source_warehouse`; [material_request.py L332–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L332-L341) `MaterialRequest.validate_material_request_type`

**Tests cited** `TestMaterialRequest.test_customer_provided_parts_mr`, `TestMaterialRequest.test_purchase_request_ignores_customer_item_restrictions`

---

<a id="e-stk-plan-035"></a>

### E-STK-PLAN-035 · Customer material eligibility

`validation` · trigger `validate` · applies to Material Request · confidence high

For Customer Provided compare unique nonblank codes with the subset marked `is_customer_provided_item`. Unknown codes also fall outside the subset.

**Conditions**

- For Customer Provided compare unique nonblank codes with the subset marked `is_customer_provided_item`.

**Refused when**

- Report every ineligible code in sorted order.

**Evidence** [material_request.py L335–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L335-L337) `MaterialRequest.validate_material_request_type`; [material_request.py L343–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L343-L353) `MaterialRequest.validate_customer_provided_items`

**Tests cited** `TestMaterialRequest.test_customer_provided_request_refuses_other_items`

---

<a id="e-stk-plan-036"></a>

### E-STK-PLAN-036 · Subcontract eligibility

`validation` · trigger `validate` · applies to Material Request · confidence high

For Subcontracting load stock and subcontract flags for distinct nonempty codes. Check each found item in row order, skipping missing records at this stage.

**Conditions**

- For Subcontracting load stock and subcontract flags for distinct nonempty codes.
- Check each found item in row order, skipping missing records at this stage.

**Refused when**

- A found item lacking either flag fails with row and item identification and both requirements.

**Evidence** [material_request.py L340–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L340-L341) `MaterialRequest.validate_material_request_type`; [material_request.py L355–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L355-L371) `MaterialRequest.validate_subcontracted_items`

**Tests cited** `TestMaterialRequest.test_subcontracting_material_request_item_validation`

---

<a id="e-stk-plan-037"></a>

### E-STK-PLAN-037 · Request status precedence

`state` · trigger `before_save` · applies to Material Request · confidence high

Recompute before save, submission, cancellation and manual changes. New amendments start Draft and other new records bypass computation. For submitted records outside Stopped, first choose Partially Ordered for ordered percentage strictly between zero and 100 with received below 100 except transfer and customer provision. Next choose Partially Received for those exceptions with partial ordering or purchases with partial receipts, then Received for purchases fully received or customer provision fully ordered. At exactly 100 ordered choose Issued for issue, Transferred for transfer or Ordered for purchase, manufacture and subcontracting, and at zero choose Pending. Otherwise prefer cancelled document state then Stopped then Draft.

**Conditions**

- Explicit changes supply the candidate status before evaluating the map.

**Edge cases**

- Otherwise prefer cancelled document state then Stopped then Draft.

**Evidence** [material_request.py L390–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L390-L391) `MaterialRequest.before_save`; [material_request.py L393–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L393-L396) `MaterialRequest.before_submit`; [material_request.py L415–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L415-L419) `MaterialRequest.before_cancel`; [material_request.py L428–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L428-L431) `MaterialRequest.update_status`; [status_updater.py L133–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L133-L166) `<module>`; [status_updater.py L215–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L215-L267) `<module>`

**Tests cited** `TestMaterialRequest.test_mr_changes_from_stopped_to_pending_after_reopen`, `TestMaterialRequest.test_mr_changes_from_pending_to_cancelled_after_cancel`, `TestMaterialRequest.test_pending_mr_changes_to_stopped_after_stop`, `TestMaterialRequest.test_manufacture_type_status_over_wo`, `TestMaterialRequest.test_customer_provided_received_status`, `TestMaterialRequest.test_customer_provided_partially_received_status`

---

<a id="e-stk-plan-038"></a>

### E-STK-PLAN-038 · Job card demand

`validation` · trigger `before_submit` · applies to Material Request · confidence high

Before submitting a request that carries a `job_card`, whatever its purpose, the Job Card is loaded with a row lock and asked whether the new demand still fits. When Manufacturing Settings `job_card_excess_transfer` is on, nothing is checked. Otherwise the request's stock quantities are added up per `job_card_item`, and for each matching card row the pending quantity is its `required_qty` less what submitted, unstopped requests for this card already ask for. Demand above pending, compared at `required_qty` precision, stops submission.

**Conditions**

- The request is linked to a Job Card.
- Card rows not present in the request are skipped, and request rows that match no card row are not checked.

**Steps**

1. Lock the card.
2. Total incoming stock by card row.
3. Compare with the pending requirement.

**Settings**

- Manufacturing Settings `job_card_excess_transfer` bypasses this limit.

**Refused when**

- The user is told only the pending quantity, floored at zero, with its unit, item and Job Card is left to request.

**Formula**

Excess = incoming − (`required_qty` − already requested), rounded at `required_qty` precision; refuse when above zero.

**Evidence** [material_request.py L393–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L393-L396) `MaterialRequest.before_submit`; [material_request.py L398–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L398-L401) `MaterialRequest.validate_pending_qty_in_job_card`; [job_card.py L1679–1692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1679-L1692) `JobCard.get_requested_qty_by_item`; [job_card.py L1694–1716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1694-L1716) `JobCard.validate_incoming_material_demand`

---

<a id="e-stk-plan-039"></a>

### E-STK-PLAN-039 · Work order demand

`validation` · trigger `before_submit` · applies to Material Request · confidence high

Before submitting a Material Transfer request for a `work_order` without a `job_card`, the order is loaded with a row lock and the request's stock quantity is totalled per item. For each item the order requires, pending demand is the transfer allowance of all its requirement rows less stock already transferred, already requested and already picked. Transferred counts submitted manufacture transfers, including substitutes under the original item and excluding corrective job cards. Requested counts the unordered part of submitted, unstopped transfer requests without a job card; picked counts untransferred picks not covered by a live request. Items the order does not require are not checked.

**Conditions**

- Only Material Transfer requests with a work order and no job card are checked.
- Both sides are rounded at the work order item `required_qty` precision.

**Steps**

1. Ignore items outside requirements.
2. At Work Order Item required precision compare rounded incoming with rounded sum of transfer allowances for matching requirements less nonreturn transfers, pending requests and pending picks.

**Refused when**

- Demand above pending names the pending quantity floored at zero, the unit, item and Work Order.

**Edge cases**

- Only for Material Transfer with work order and no job card, lock the order and sum incoming stock by item.

**Formula**

Pending = sum of allowances − transferred − requested − picked ([E-STK-PLAN-381](/kb/rules/e-stk-plan-4/#e-stk-plan-381) defines the allowance).

**Evidence** [material_request.py L393–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L393-L396) `MaterialRequest.before_submit`; [material_request.py L403–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L403-L413) `MaterialRequest.validate_pending_qty_in_work_order`; [work_order.py L2554–2587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2554-L2587) `WorkOrder.validate_incoming_material_demand`; [work_order.py L2595–2613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2595-L2613) `WorkOrder._material_request_pending_qty_by_item`; [work_order.py L2622–2648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2622-L2648) `WorkOrder._pick_list_pending_qty_by_item`; [work_order.py L2337–2363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2337-L2363) `WorkOrder._material_transfer_qty_by_item`; [work_order.py L2370–2382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2370-L2382) `WorkOrder._material_transfer_filter`

---

<a id="e-stk-plan-040"></a>

### E-STK-PLAN-040 · Propagation order

`automation` · trigger `on_submit` · applies to Material Request · confidence high

Submit and cancel refresh production plans, bins, job card, work order and previous document progress in that order. Only submission of Purchase checks budget and only if any submitted Budget applies to requests, without company filtering at this gate.

**Conditions**

- Only submission of Purchase checks budget and only if any submitted Budget applies to requests, without company filtering at this gate.

**Edge cases**

- Only submission of Purchase checks budget and only if any submitted Budget applies to requests, without company filtering at this gate.

**Evidence** [material_request.py L379–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L379-L388) `MaterialRequest.on_submit`; [material_request.py L461–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L461-L466) `MaterialRequest.on_cancel`

---

<a id="e-stk-plan-041"></a>

### E-STK-PLAN-041 · Cancellation gate

`state` · trigger `before_cancel` · applies to Material Request · confidence high

Cancelling a Material Request first reads its saved status and refuses when it is Closed or On Hold, then recomputes the status with Cancelled proposed. Request statuses do not include Closed or On Hold, so in normal use this refusal is never met. A Stopped request can be cancelled.

**Conditions**

- The status is read from the database, not from the form.

**Refused when**

- A request whose saved status is Closed or On Hold cannot be cancelled, and the message names that status.

**Evidence** [material_request.py L415–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L415-L419) `MaterialRequest.before_cancel`; [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `<module>`; [status_updater.py L133–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L133-L166) `<module>`

**Tests cited** `TestMaterialRequest.test_mr_changes_from_pending_to_cancelled_after_cancel`

---

<a id="e-stk-plan-042"></a>

### E-STK-PLAN-042 · Manual status write

`permission` · trigger `api:erpnext.stock.doctype.material_request.material_request.update_status` · applies to Material Request · confidence high

The whitelisted `update_status` action loads the request fresh, requires write access and applies the requested status; the form uses it to stop and to re-open a request. The modification check compares the database timestamp with the copy just loaded, not with what the user was looking at, so it only catches a change made between the load and the check. After the transition test the status is recomputed and saved, then requested stock in Bins, the Job Card counter and the Work Order counters are refreshed.

**Conditions**

- The user has write permission on this request.

**Steps**

1. Before transition checks use database time difference between stored and supplied modification timestamps.
2. After setting status refresh bins, job card and work order counters in order.

**Refused when**

- A user without write permission is refused.
- A timestamp difference asks the user to refresh.

**Edge cases**

- The proposed status is only an input to the status map, so re-opening a stopped request yields whatever status its completion percentages give.
- A screen showing stale data is not detected by this check.

**Evidence** [material_request.py L806–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L806-L809) `update_status`; [material_request.py L421–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L421-L426) `MaterialRequest.check_modified_date`; [material_request.py L428–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L428-L434) `MaterialRequest.update_status`

**Tests cited** `TestMaterialRequest.test_mr_changes_from_stopped_to_pending_after_reopen`, `TestMaterialRequest.test_stopped_mr_changes_to_pending_after_reopen`, `TestMaterialRequest.test_pending_mr_changes_to_stopped_after_stop`

---

<a id="e-stk-plan-043"></a>

### E-STK-PLAN-043 · Transition restrictions

`validation` · trigger `called-by:MaterialRequest.update_status` · applies to Material Request · confidence high

A cancelled request accepts only Cancelled as a new status. A request whose status is Draft accepts only Pending. Requests in any other status, or with a blank status, have no restriction here. For an unsubmitted draft the proposed Pending still computes back to Draft, so no status is written, although the stock, job card and work order counters are refreshed.

**Conditions**

- A cancelled request can only retain its status.
- A draft accepts only Pending as its proposed status.

**Steps**

1. A draft accepts only Pending as its proposed status.
2. Other current statuses have no local transition restriction.

**Refused when**

- Any change to a cancelled request is refused as already cancelled.
- Any other change to a draft is refused because it has not been submitted.

**Evidence** [material_request.py L436–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L436-L459) `MaterialRequest.status_can_change`; [material_request.py L428–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L428-L434) `MaterialRequest.update_status`; [status_updater.py L133–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L133-L166) `<module>`

**Tests cited** `TestMaterialRequest.test_cannot_stop_cancelled_material_request`, `TestMaterialRequest.test_cannot_change_cancelled_mr`, `TestMaterialRequest.test_cannot_stop_unsubmitted_mr`

---

<a id="e-stk-plan-044"></a>

### E-STK-PLAN-044 · Measure completed demand

`calculation` · trigger `called-by:MaterialRequest.update_completed_qty` · applies to Material Request · confidence high

Restrict to selected request detail names belonging to this document and group submitted linked records by detail. Issue, transfer and customer provision sum Stock Entry Detail transfer quantities. Manufacture sums Work Order quantities substituting produced quantity only for closed short production. Other types return an empty map.

**Conditions**

- Manufacture sums Work Order quantities substituting produced quantity only for closed short production.

**Steps**

1. Issue, transfer and customer provision sum Stock Entry Detail transfer quantities.
2. Manufacture sums Work Order quantities substituting produced quantity only for closed short production.
3. Other types return an empty map.

**Formula**

A closed order contributes the lesser of planned and produced units.

**Evidence** [material_request.py L468–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L468-L500) `MaterialRequest.get_mr_items_ordered_qty`

**Tests cited** `TestMaterialRequest.test_completed_qty_for_transfer`, `TestMaterialRequest.test_completed_qty_for_issue`, `TestMaterialRequest.test_closed_work_order_keeps_its_produced_qty`, `TestMaterialRequest.test_closing_an_overproduced_work_order_is_allowed`

---

<a id="e-stk-plan-045"></a>

### E-STK-PLAN-045 · Transfer tolerance

`validation` · trigger `called-by:update_completed_and_requested_qty` · applies to Material Request · confidence high

Skip Purchase entirely and default an empty selection to all rows. For issue, transfer or customer provision replace ordered stock by the numeric submitted aggregate or zero. Compare nonzero amounts at ordered precision against rounded stock including any percentage allowance. Persist selected ordered quantities, then refresh percentage and work order counters.

**Conditions**

- Skip Purchase entirely and default an empty selection to all rows.
- For issue, transfer or customer provision replace ordered stock by the numeric submitted aggregate or zero.

**Steps**

1. For issue, transfer or customer provision replace ordered stock by the numeric submitted aggregate or zero.
2. Compare nonzero amounts at ordered precision against rounded stock including any percentage allowance.
3. Persist selected ordered quantities, then refresh percentage and work order counters.

**Settings**

- Stock Settings `mr_qty_allowance` increases permitted completion.

**Refused when**

- With a nonzero allowance, excess reports the enlarged limit.
- Without allowance, excess over stock reports the requested transaction quantity.

**Edge cases**

- Skip Purchase entirely and default an empty selection to all rows.
- Other nonpurchase types without a matching quantity branch still write the existing ordered amount and refresh the percentage and work order counters.

**Formula**

Allowed equals `stock_qty` × (1 + `mr_qty_allowance` / 100).

**Evidence** [material_request.py L502–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L502-L536) `MaterialRequest.update_completed_qty`; [material_request.py L543–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L543-L546) `MaterialRequest.update_completed_qty`

**Tests cited** `TestMaterialRequest.test_completed_qty_for_purchase`, `TestMaterialRequest.test_completed_qty_for_transfer`, `TestMaterialRequest.test_over_transfer_qty_allowance`, `TestMaterialRequest.test_completed_qty_for_over_transfer`, `TestMaterialRequest.test_completed_qty_for_issue`

---

<a id="e-stk-plan-046"></a>

### E-STK-PLAN-046 · Manufacturing increases

`validation` · trigger `called-by:WorkOrder.update_completed_qty_in_material_request` · applies to Material Request · confidence high

For Manufacture requests the ordered quantity of a row is the total of its submitted Work Orders. It is refreshed when such a Work Order is submitted, cancelled or closed, for only the linked row. A check applies only when the new total is higher than the stored one: the request must not be Stopped and the total must stay within `stock_qty` plus the Stock Settings `mr_qty_allowance` percentage. Equal or lower totals are written without any test. The request percentage and work order counters are then refreshed.

**Conditions**

- The Work Order carries both a request and a request row link.
- The request purpose is Manufacture for this branch.

**Settings**

- Stock Settings `mr_qty_allowance` increases the order ceiling by a percentage of requested stock.

**Refused when**

- An increase on a stopped request reports the stop.
- An increase beyond the rounded stock allowance reports the permitted total.

**Formula**

Round `stock_qty` × (1 + numeric `mr_qty_allowance` / 100) at `ordered_qty` precision.

**Evidence** [material_request.py L538–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L538-L546) `MaterialRequest.update_completed_qty`; [material_request.py L574–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L574-L588) `MaterialRequest.validate_work_order_qty`; [work_order.py L1881–1885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1881-L1885) `<module>`; [material_request.py L502–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L502-L514) `MaterialRequest.update_completed_qty`; [work_order.py L1291–1300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1291-L1300) `WorkOrder.on_submit`; [work_order.py L1311–1315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1311-L1315) `WorkOrder.on_close_or_cancel`

**Tests cited** `TestMaterialRequest.test_closed_work_order_keeps_its_produced_qty`, `TestMaterialRequest.test_closing_an_overproduced_work_order_is_allowed`

---

<a id="e-stk-plan-047"></a>

### E-STK-PLAN-047 · Completion percentage

`calculation` · trigger `called-by:MaterialRequest.update_completed_qty` · applies to Material Request · confidence high

Use all matching parent and parent-type rows. Sum absolute ordered amounts individually capped at absolute requested stock and divide by summed absolute stock, or return zero without a positive denominator. Round the percentage to six places using nearest even and snap values at least 99.999999 to 100. Recompute status with the new percentage and persist with notification unless modification tracking is off and nothing changed.

**Conditions**

- Sum absolute ordered amounts individually capped at absolute requested stock and divide by summed absolute stock, or return zero without a positive denominator.
- Recompute status with the new percentage and persist with notification unless modification tracking is off and nothing changed.

**Steps**

1. Sum absolute ordered amounts individually capped at absolute requested stock and divide by summed absolute stock, or return zero without a positive denominator.
2. Round the percentage to six places using nearest even and snap values at least 99.999999 to 100.
3. Recompute status with the new percentage and persist with notification unless modification tracking is off and nothing changed.

**Formula**

`per_ordered` equals capped completion fraction times 100.

**Evidence** [material_request.py L548–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L548-L559) `MaterialRequest.update_per_ordered`; [status_updater.py L11–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L11-L12) `<module>`; [status_updater.py L729–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L729-L758) `<module>`; [status_updater.py L787–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L787-L830) `<module>`

**Tests cited** `TestMaterialRequest.test_completed_qty_for_transfer`, `TestMaterialRequest.test_completed_qty_for_over_transfer`, `TestMaterialRequest.test_manufacture_type_status_over_wo`

---

<a id="e-stk-plan-048"></a>

### E-STK-PLAN-048 · Rebuild manufacturing coverage

`state` · trigger `called-by:MaterialRequest.on_submit` · applies to Material Request · confidence high

Submitting, cancelling, stopping or re-opening a Material Transfer request linked to a work order refreshes two counters on the order's required items. `requested_qty` is the unordered stock of submitted, unstopped transfer requests without a job card. `picked_qty` is picked less transferred stock of submitted pick lists for the order whose row has no request detail, or whose request is not submitted or is Stopped. Both are totalled per item and written to every requirement row of that item, so an item listed on two rows shows the full total on each. A missing total writes zero.

**Conditions**

- Only linked transfer requests refresh work order rows.
- Write per-item positive pending stock from submitted unstopped transfers without job cards.
- Separately write positive picked less transferred amounts from submitted lists for this order only when request detail is blank or request is unsubmitted, cancelled or stopped.

**Steps**

1. Write per-item positive pending stock from submitted unstopped transfers without job cards.
2. Separately write positive picked less transferred amounts from submitted lists for this order only when request detail is blank or request is unsubmitted, cancelled or stopped.
3. Both default to zero and preserve modification times.

**Edge cases**

- The writes keep the modification time unchanged.
- Completion updates of a request also trigger this refresh.

**Evidence** [material_request.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L561-L568) `MaterialRequest.update_requested_qty_in_work_order`; [work_order.py L2589–2648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2589-L2648) `<module>`

---

<a id="e-stk-plan-049"></a>

### E-STK-PLAN-049 · Job card coverage

`calculation` · trigger `called-by:MaterialRequest.on_submit` · applies to Material Request · confidence high

When a request linked to a Job Card is submitted, cancelled or has its status changed, the card's `requested_qty` is recalculated. For each card row with a positive `required_qty` it takes the stock requested on submitted, unstopped requests for that row divided by the requirement, uses the smallest of these fractions and multiplies it by `for_quantity`. With no required rows it is zero. The fraction is not capped at one, so over-requesting every item raises the figure above the card quantity.

**Conditions**

- Only refresh a linked card.
- Sum stock on submitted unstopped requests per card detail.
- Take the minimum requested fraction among positive requirements or zero if none, multiply by card output and persist rounded at requested precision.

**Steps**

1. Sum stock on submitted unstopped requests per card detail.
2. Take the minimum requested fraction among positive requirements or zero if none, multiply by card output and persist rounded at requested precision.

**Edge cases**

- Only refresh a linked card.

**Formula**

`requested_qty` = min(requested ÷ `required_qty`) × `for_quantity`, rounded at the `requested_qty` precision.

**Evidence** [material_request.py L570–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L570-L572) `MaterialRequest.update_requested_qty_in_job_card`; [job_card.py L1679–1692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1679-L1692) `JobCard.get_requested_qty_by_item`; [job_card.py L1718–1726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1718-L1726) `JobCard.set_requested_qty`

---

<a id="e-stk-plan-050"></a>

### E-STK-PLAN-050 · Rebuild requested stock

`calculation` · trigger `called-by:MaterialRequest.on_submit` · applies to Material Request · confidence high

Requested stock in the Bin (`indented_qty`) is rebuilt on submission, cancellation, status change, Stock Entry submission or cancellation and Work Order submission, cancellation or closing. For each distinct item and warehouse of the affected rows that is a stock item, it sums stock quantity not yet ordered over submitted, unstopped requests, counting Material Issue negatively and Purchase, Manufacture, Customer Provided, Material Transfer and Subcontracting positively. Only rows with more stock quantity than ordered count. The Bin is written only when the value differs.

**Conditions**

- Rows without a warehouse are ignored.
- When row names are passed only those rows choose the pairs; the sum still covers all requests.

**Steps**

1. Skip nonstock items.
2. Set bin `indented_qty` from submitted unstopped requests with stock above ordered, counting Purchase, Manufacture, Customer Provided, Material Transfer and Subcontracting positively and Material Issue negatively.

**Refused when**

- A Stock Entry against a Stopped or Cancelled request is refused before any bin is rebuilt.

**Edge cases**

- Skip nonstock items.

**Formula**

Sum signed differences of `stock_qty` and `ordered_qty` or zero without demand.

**Evidence** [material_request.py L590–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L590-L621) `MaterialRequest.update_requested_qty`; [material_request.py L379–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L379-L384) `MaterialRequest.on_submit`; [material_request.py L461–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L461-L466) `MaterialRequest.on_cancel`; [material_request.py L707–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L707-L726) `update_completed_and_requested_qty`; [work_order.py L1311–1315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1311-L1315) `WorkOrder.on_close_or_cancel`; [work_order.py L1291–1300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1291-L1300) `WorkOrder.on_submit`; [stock_balance.py L155–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L155-L181) `get_indented_qty`; [stock_balance.py L279–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L279-L289) `update_bin_qty`

**Tests cited** `TestMaterialRequest.test_requested_qty_multi_uom`, `TestMaterialRequest.test_subcontracting_request_is_counted_in_indented_qty`

---

<a id="e-stk-plan-051"></a>

### E-STK-PLAN-051 · Rebuild plan progress

`state` · trigger `called-by:MaterialRequest.on_submit` · applies to Material Request · confidence high

Use only rows linked to both plan and detail. For distinct referenced details left join submitted request rows and persist summed stock with missing values zero divided by plan conversion factor or unity. Recompute and persist each distinct plan status ignoring permissions. The cancellation argument does not change this query. This runs both on submission and on cancellation of the request.

**Conditions**

- Use only rows linked to both plan and detail.
- For distinct referenced details left join submitted request rows and persist summed stock with missing values zero divided by plan conversion factor or unity.

**Steps**

1. For distinct referenced details left join submitted request rows and persist summed stock with missing values zero divided by plan conversion factor or unity.
2. Recompute and persist each distinct plan status ignoring permissions.
3. The cancellation argument does not change this query.

**Evidence** [material_request.py L623–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L623-L629) `MaterialRequest.update_requested_qty_in_production_plan`; [material_request.py L632–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L632-L637) `update_production_plan_status`; [material_request.py L640–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L640-L656) `update_plan_item_requested_qty`; [material_request.py L461–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L461-L462) `MaterialRequest.on_cancel`

**Tests cited** `TestMaterialRequest.test_production_plan_requested_qty_follows_the_stock_qty`, `TestMaterialRequest.test_production_plan_requested_qty_is_rebuilt_from_submitted_requests`

---

<a id="e-stk-plan-052"></a>

### E-STK-PLAN-052 · Stopped source gate

`validation` · trigger `called-by:make_purchase_order` · applies to Material Request · confidence high

Before building a Purchase Order, Request for Quotation, Supplier Quotation, Stock Entry (including the in-transit variant) or Pick List from a request, its saved status is read and the action is refused when it is Stopped. Creating Work Orders has its own stop test, and the supplier-based Purchase Order mapping has none.

**Conditions**

- Only the Stopped status triggers this refusal.

**Refused when**

- A stopped source reports that the request is stopped.
- Creating Work Orders from a stopped request is refused by that action itself.

**Edge cases**

- Only Stopped triggers this shared refusal.

**Evidence** [material_request.py L663–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L663-L665) `validate_request_not_stopped`; [material_request.py L818–818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L818-L818) `make_purchase_order`; [material_request.py L1017–1017](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1017-L1017) `make_request_for_quotation`; [material_request.py L1180–1180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1180-L1180) `make_supplier_quotation`; [material_request.py L1213–1213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1213-L1213) `make_stock_entry`; [material_request.py L1404–1404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1404-L1404) `create_pick_list`; [material_request.py L1445–1446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1445-L1446) `make_in_transit_stock_entry`; [material_request.py L1329–1330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1329-L1330) `raise_work_orders`; [material_request.py L1055–1094](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1055-L1094) `make_purchase_order_based_on_supplier`

**Tests cited** `TestMaterialRequest.test_mappers_skip_ordered_rows_and_stopped_requests`

---

<a id="e-stk-plan-053"></a>

### E-STK-PLAN-053 · Stock Entry event

`automation` · trigger `on_submit` · applies to Material Request, Stock Entry · confidence high

Submitting or cancelling any Stock Entry runs a hook that groups its rows with a `material_request` link by request. For each such request it refuses the action if the request is Stopped or Cancelled, then recalculates completed quantities for the referenced rows and rebuilds Bin requested stock for them. Purchase requests skip the completed-quantity step but still refresh the Bin. Rows without a request link are ignored.

**Conditions**

- On both Stock Entry submission and cancellation group rows with request references by request, retaining their detail names.
- Load each request, refresh completed amounts first and then bin demand for those rows.

**Steps**

1. Load each request, refresh completed amounts first and then bin demand for those rows.
2. Other voucher types do nothing.

**Refused when**

- Stopped or cancelled requests block the event as inactive.

**Evidence** [material_request.py L707–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L707-L726) `update_completed_and_requested_qty`; [hooks.py L447–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L447-L450) `<module>`; [material_request.py L502–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L502-L504) `MaterialRequest.update_completed_qty`

**Tests cited** `TestMaterialRequest.test_completed_qty_for_transfer`, `TestMaterialRequest.test_completed_qty_for_issue`

---

<a id="e-stk-plan-054"></a>

### E-STK-PLAN-054 · Buying document finalization

`defaulting` · trigger `called-by:make_purchase_order` · applies to Material Request · confidence medium

Purchase Order mapping, supplier-based Purchase Order mapping and Supplier Quotation mapping finish by running the new document's own missing-value routine and then its tax and total calculation. For a Purchase Order only, a header `schedule_date` earlier than today is cleared first. The Request for Quotation mapping does not run this step.

**Conditions**

- Clear a past header schedule only for Purchase Order.

**Open questions**

- Which prices and tax rows are supplied by each external target controller?

**Evidence** [material_request.py L729–733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L729-L733) `set_missing_values`; [material_request.py L832–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L832-L836) `make_purchase_order`; [material_request.py L1060–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1060-L1069) `make_purchase_order_based_on_supplier`; [material_request.py L1182–1183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1182-L1183) `make_supplier_quotation`; [material_request.py L1016–1051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1016-L1051) `make_request_for_quotation`

---

<a id="e-stk-plan-055"></a>

### E-STK-PLAN-055 · Purchase row balance

`calculation` · trigger `called-by:make_purchase_order` · applies to Material Request · confidence high

For explicit requested units copy the source, zero ordered and received and replace stock by requested units times source factor. Copy factor to target, subtract ordered stock or failing that received stock, divide by factor and multiply back for target stock. Clear past target row dates.

**Conditions**

- For explicit requested units copy the source, zero ordered and received and replace stock by requested units times source factor.
- Copy factor to target, subtract ordered stock or failing that received stock, divide by factor and multiply back for target stock.

**Steps**

1. Copy factor to target, subtract ordered stock or failing that received stock, divide by factor and multiply back for target stock.
2. Clear past target row dates.

**Formula**

Target quantity equals remaining stock divided by copied factor.

**Evidence** [material_request.py L736–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L736-L743) `get_source_item_for_qty`; [material_request.py L746–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L746-L753) `update_item`

**Tests cited** `TestMaterialRequest.test_multi_uom_for_purchase`, `TestMaterialRequest.test_fractional_conversion_factor_for_purchase`, `TestMaterialRequest.test_make_purchase_orders_by_supplier_sets_schedule_date`

---

<a id="e-stk-plan-056"></a>

### E-STK-PLAN-056 · Subcontract service expansion

`calculation` · trigger `called-by:make_purchase_order.update_requested_item` · applies to Material Request · confidence high

For a finished good set finished quantity to target stock. With a subcontract BOM replace code and unit by its service, resolve the service conversion detail by parent and unit or unity and rebuild stock. On subcontract orders warn once with distinct finished goods in encounter order still lacking service codes, allowing manual completion.

**Conditions**

- For a finished good set finished quantity to target stock.
- On subcontract orders warn once with distinct finished goods in encounter order still lacking service codes, allowing manual completion.

**Steps**

1. With a subcontract BOM replace code and unit by its service, resolve the service conversion detail by parent and unit or unity and rebuild stock.
2. On subcontract orders warn once with distinct finished goods in encounter order still lacking service codes, allowing manual completion.

**Formula**

Service quantity equals finished stock times BOM factor and service stock equals service quantity times service factor.

**Evidence** [material_request.py L755–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L755-L769) `update_item`; [material_request.py L772–785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L772-L785) `notify_missing_service_items`

**Tests cited** `TestMaterialRequest.test_make_subcontracted_purchase_order`, `TestMaterialRequest.test_subcontracted_purchase_order_uses_service_item_expense_account`, `TestMaterialRequest.test_subcontracted_purchase_order_without_subcontracting_bom`

---

<a id="e-stk-plan-057"></a>

### E-STK-PLAN-057 · Portal access to requests

`permission` · trigger `called-by:get_list_context` · applies to Material Request · confidence high

The web portal lists Material Requests with the shared transaction list, adding a sidebar, search, no breadcrumbs and the standard list template. Only submitted requests are listed, and a website user sees only those whose `customer` is one the user is linked to as a portal user; a user with no linked customer or supplier gets an empty list. Opening a single request through website permission needs the Supplier or Customer role and the same customer match.

**Conditions**

- Customer links come from Portal User rows.
- Users without the Supplier or Customer role fall back to normal permissions.

**Edge cases**

- Purpose is not filtered by these functions; only customer provided requests normally carry a customer.

**Evidence** [material_request.py L788–802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L788-L802) `get_list_context`; [website_list_for_contact.py L35–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L35-L49) `get_list_context`; [website_list_for_contact.py L96–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L96-L125) `get_transaction_list`; [website_list_for_contact.py L286–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L286-L305) `get_customers_suppliers`; [website_list_for_contact.py L308–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L308-L316) `get_parents_for_user`; [website_list_for_contact.py L319–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L319-L334) `has_website_permission`; [hooks.py L399–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L399-L399) `<module>`

---

<a id="e-stk-plan-058"></a>

### E-STK-PLAN-058 · Purchase mapping eligibility

`integration` · trigger `api:erpnext.stock.doctype.material_request.material_request.make_purchase_order` · applies to Material Request · confidence high

Creating a Purchase Order from a request is refused when the request is Stopped or not submitted. The mapping also declares that the purpose must be Purchase or Subcontracting, but the framework mapper enforces only equality conditions, so this list is not checked on the server. Arguments come from the call or the request flags. Only rows in any given child selection are taken, and only while ordered (or else received) stock plus stock already placed for that row in the target draft is below `stock_qty`. The already-placed amount only affects selection, not the quantity mapped.

**Conditions**

- The request is submitted and not Stopped.
- The row passes the child selection and pending test.

**Steps**

1. Use supplied arguments or request flags if absent, decoding strings.
2. Sum stock already mapped by request detail in the supplied target, including unsaved rows.
3. Map only rows in any nonempty child selection where ordered or fallback received plus already mapped is below requested stock.
4. Already mapped quantity affects selection but does not reduce the row formula.

**Refused when**

- A request that is not submitted fails the mapping condition.
- A stopped request is refused.

**Edge cases**

- A request of another purpose can be turned into a Purchase Order by calling the method directly.

**Open questions**

- Whether the ignored purpose list is intended.

**Evidence** [material_request.py L813–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L813-L852) `make_purchase_order`; [material_request.py L832–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L832-L836) `make_purchase_order.postprocess`; [material_request.py L838–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L838-L844) `make_purchase_order.update_requested_item`; [material_request.py L846–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L846-L852) `make_purchase_order.select_item`; [material_request.py L870–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L870-L893) `make_purchase_order`; [mapper.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/mapper.py#L8-L25) `<module>`; [mapper.py L178–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L178-L184) `<module>`

**Tests cited** `TestMaterialRequest.test_make_purchase_order`, `TestMaterialRequest.test_mappers_skip_ordered_rows_and_stopped_requests`

---

<a id="e-stk-plan-059"></a>

### E-STK-PLAN-059 · Purchase order fields

`integration` · trigger `api:erpnext.stock.doctype.material_request.material_request.make_purchase_order` · applies to Material Request · confidence high

Map request and detail, sales order and detail and composite asset links. Ordinary rows set both units from request unit. Subcontract rows map finished code and quantity but suppress direct item code, name, quantity and expense account. Apply optional requested quantities and service transformation, clearing both prices to null when both are falsy. Set subcontract flag and optional supplier, finalize buying totals, warn on missing services and disable reload after mapping. The mapper also copies other fields with the same name, and the Purchase Order's own item completion may overwrite `stock_uom` with the item's stock unit.

**Conditions**

- Apply optional requested quantities and service transformation, clearing both prices to null when both are falsy.
- Set subcontract flag and optional supplier, finalize buying totals, warn on missing services and disable reload after mapping.

**Steps**

1. Ordinary rows set both units from request unit.
2. Subcontract rows map finished code and quantity but suppress direct item code, name, quantity and expense account.
3. Apply optional requested quantities and service transformation, clearing both prices to null when both are falsy.
4. Set subcontract flag and optional supplier, finalize buying totals, warn on missing services and disable reload after mapping.

**Evidence** [material_request.py L813–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L813-L844) `make_purchase_order`; [material_request.py L832–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L832-L836) `make_purchase_order.postprocess`; [material_request.py L838–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L838-L844) `make_purchase_order.update_requested_item`; [material_request.py L854–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L854-L899) `make_purchase_order`; [material_request.py L854–868](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L854-L868) `make_purchase_order.generate_field_map`; [accounts_controller.py L110–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L110-L120) `<module>`; [mapper.py L205–219](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L205-L219) `<module>`

**Tests cited** `TestMaterialRequest.test_make_subcontracted_purchase_order`, `TestMaterialRequest.test_subcontracted_purchase_order_uses_service_item_expense_account`, `TestMaterialRequest.test_make_purchase_order_sets_supplier`, `TestMaterialRequest.test_make_purchase_orders_by_supplier_fetches_supplier_price`

---

<a id="e-stk-plan-060"></a>

### E-STK-PLAN-060 · Supplier suggestions

`calculation` · trigger `api:erpnext.stock.doctype.material_request.material_request.get_item_default_suppliers` · applies to Material Request · confidence high

Require request read permission. Decode optional child selection and preserve source order, skipping unselected and fully covered rows. Return reference, item code and name, unit, pending units and company default supplier from item then group then brand.

**Conditions**

- Require request read permission.
- Decode optional child selection and preserve source order, skipping unselected and fully covered rows.

**Steps**

1. Decode optional child selection and preserve source order, skipping unselected and fully covered rows.
2. Return reference, item code and name, unit, pending units and company default supplier from item then group then brand.

**Refused when**

- Unreadable requests deny access.

**Formula**

Subtract numeric ordered stock, or received stock if ordered stock is zero, from requested stock. Divide this difference by the numeric conversion factor or unity.

**Evidence** [material_request.py L902–908](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L902-L908) `get_default_supplier_for_item`; [material_request.py L912–939](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L912-L939) `get_item_default_suppliers`; [get_item_details.py L1288–1289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1288-L1289) `<module>`

**Tests cited** `TestMaterialRequest.test_get_item_default_suppliers`

---

<a id="e-stk-plan-061"></a>

### E-STK-PLAN-061 · Supplier split input

`validation` · trigger `api:erpnext.stock.doctype.material_request.material_request.make_purchase_orders_by_supplier` · applies to Material Request · confidence high

On POST decode rows and index current pending items by detail. Check each detail once across all suppliers and use zero availability for unknown details. Group numeric quantities by supplier then detail.

**Conditions**

- On POST decode rows and index current pending items by detail.
- Check each detail once across all suppliers and use zero availability for unknown details.

**Steps**

1. Check each detail once across all suppliers and use zero availability for unknown details.
2. Group numeric quantities by supplier then detail.

**Refused when**

- Empty input requires a selection.
- Repeated detail reports a duplicate order attempt.
- A missing supplier prompts for a supplier.
- Nonpositive or excessive units report the pending maximum and unit.

**Evidence** [material_request.py L943–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L943-L976) `make_purchase_orders_by_supplier`

**Tests cited** `TestMaterialRequest.test_make_purchase_orders_by_supplier_invalid_rows`

---

<a id="e-stk-plan-062"></a>

### E-STK-PLAN-062 · Insert supplier drafts

`automation` · trigger `api:erpnext.stock.doctype.material_request.material_request.make_purchase_orders_by_supplier` · applies to Material Request · confidence high

Map one Purchase Order per supplier in encounter order using that group's child filter and explicit quantities. Set all missing item dates to today and insert each draft. Warn once if dates changed, show links for multiple orders and return inserted names.

**Conditions**

- Warn once if dates changed, show links for multiple orders and return inserted names.

**Steps**

1. Set all missing item dates to today and insert each draft.
2. Warn once if dates changed, show links for multiple orders and return inserted names.

**Evidence** [material_request.py L943–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L943-L945) `make_purchase_orders_by_supplier`; [material_request.py L978–1012](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L978-L1012) `make_purchase_orders_by_supplier`

**Tests cited** `TestMaterialRequest.test_make_purchase_orders_by_supplier`, `TestMaterialRequest.test_make_purchase_orders_by_supplier_sets_schedule_date`, `TestMaterialRequest.test_make_purchase_orders_by_supplier_fetches_supplier_price`

---

<a id="e-stk-plan-063"></a>

### E-STK-PLAN-063 · Quotation invitation

`integration` · trigger `api:erpnext.stock.doctype.material_request.material_request.make_request_for_quotation` · applies to Material Request · confidence high

Map submitted unstopped Purchase requests into Requests for Quotation. Keep only rows whose ordered or fallback received quantity is below stock. Carry request references, project into project name and cost center, converting remaining stock to target units and multiplying back for stock.

**Conditions**

- Map submitted unstopped Purchase requests into Requests for Quotation.
- Keep only rows whose ordered or fallback received quantity is below stock.
- Carry request references, project into project name and cost center, converting remaining stock to target units and multiplying back for stock.

**Steps**

1. Keep only rows whose ordered or fallback received quantity is below stock.
2. Carry request references, project into project name and cost center, converting remaining stock to target units and multiplying back for stock.

**Refused when**

- Stopped, unsubmitted or nonpurchase sources fail.

**Formula**

Quantity equals remaining stock divided by target factor.

**Evidence** [material_request.py L1016–1051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1016-L1051) `make_request_for_quotation`; [material_request.py L1019–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1019-L1022) `make_request_for_quotation.update_item`; [material_request.py L1024–1026](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1024-L1026) `make_request_for_quotation.select_item`

**Tests cited** `TestMaterialRequest.test_make_request_for_quotation_skips_ordered_items`, `TestMaterialRequest.test_mappers_skip_ordered_rows_and_stopped_requests`

---

<a id="e-stk-plan-064"></a>

### E-STK-PLAN-064 · Supplier-specific mapping

`integration` · trigger `api:erpnext.stock.doctype.material_request.material_request.make_purchase_order_based_on_supplier` · applies to Material Request · confidence high

The supplier-based mapping finds items whose default supplier is the given one, then builds a Purchase Order from the named request. It takes rows where `ordered_qty`, a stock-unit figure, is below `qty`, a transaction-unit figure, and applies the usual balance calculation. Afterwards it keeps only rows of those supplier items with a positive quantity, including filtering rows already in the target, sets the supplier, clears a past header date and fills totals. It does not check that the request is submitted, is for purchase or is not Stopped.

**Conditions**

- Map rows where ordered is below transaction quantity, copying request links and unit to both units then applying purchase balance logic.
- Set supplier, clear past header date, retain only positive rows among supplier items and finalize totals.

**Steps**

1. Map rows where ordered is below transaction quantity, copying request links and unit to both units then applying purchase balance logic.
2. Set supplier, clear past header date, retain only positive rows among supplier items and finalize totals.
3. This path declares no submission, type or stop check.

**Edge cases**

- When the units differ, a row can be wrongly skipped or be mapped and then removed for a non-positive quantity.
- The supplier argument is read from `args`, which must be a mapping.

**Open questions**

- No form script call to this method was found, so it appears to be reachable only through the API.

**Evidence** [material_request.py L1055–1094](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1055-L1094) `make_purchase_order_based_on_supplier`; [material_request.py L1060–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1060-L1069) `make_purchase_order_based_on_supplier.postprocess`

---

<a id="e-stk-plan-065"></a>

### E-STK-PLAN-065 · Permitted supplier items

`permission` · trigger `api:erpnext.stock.doctype.material_request.material_request.get_items_based_on_default_supplier` · applies to Material Request · confidence high

Require Item select. Fetch all Item Default parents for supplier and Item parent type without company filter. Return empty without candidates, otherwise intersect with unlimited permission-filtered Item names preserving original duplicates and order.

**Conditions**

- Require Item select.
- Fetch all Item Default parents for supplier and Item parent type without company filter.
- Return empty without candidates, otherwise intersect with unlimited permission-filtered Item names preserving original duplicates and order.

**Steps**

1. Fetch all Item Default parents for supplier and Item parent type without company filter.
2. Return empty without candidates, otherwise intersect with unlimited permission-filtered Item names preserving original duplicates and order.

**Refused when**

- Missing select access denies the lookup.

**Evidence** [material_request.py L1098–1110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1098-L1110) `get_items_based_on_default_supplier`

**Tests cited** `TestMaterialRequest.test_default_supplier_item_permissions`, `TestMaterialRequest.test_default_supplier_items_deny_missing_access`, `TestMaterialRequest.test_default_supplier_items_preserve_order_and_duplicates`

---

<a id="e-stk-plan-066"></a>

### E-STK-PLAN-066 · Request search eligibility

`permission` · trigger `api:erpnext.stock.doctype.material_request.material_request.get_material_requests_based_on_supplier` · applies to Material Request · confidence high

Use permitted supplier items. Restrict to submitted Purchase requests for supplied company outside Stopped with `per_ordered` below 99.99. With request read access constrain child codes directly, otherwise collect distinct matching request parents first using a blank fallback. Apply optional name substring and transaction date interval from filter payload, resolving permitted names without limit or sorting.

**Conditions**

- Restrict to submitted Purchase requests for supplied company outside Stopped with `per_ordered` below 99.99.
- With request read access constrain child codes directly, otherwise collect distinct matching request parents first using a blank fallback.
- Apply optional name substring and transaction date interval from filter payload, resolving permitted names without limit or sorting.

**Steps**

1. Restrict to submitted Purchase requests for supplied company outside Stopped with `per_ordered` below 99.99.
2. With request read access constrain child codes directly, otherwise collect distinct matching request parents first using a blank fallback.
3. Apply optional name substring and transaction date interval from filter payload, resolving permitted names without limit or sorting.

**Refused when**

- No permitted supplier items reports no default items for the supplier.

**Evidence** [material_request.py L1115–1158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1115-L1158) `get_material_requests_based_on_supplier`

**Tests cited** `TestMaterialRequest.test_get_material_requests_based_on_supplier`

---

<a id="e-stk-plan-067"></a>

### E-STK-PLAN-067 · Page supplier matches

`report` · trigger `api:erpnext.stock.doctype.material_request.material_request.get_material_requests_based_on_supplier` · applies to Material Request · confidence high

Return empty when no permitted names survive. Otherwise join request rows for permitted names and supplier items, group by name, transaction date and company and return those columns ordered by lowest matching item code ascending with integer page length and offset.

**Conditions**

- Return empty when no permitted names survive.
- Otherwise join request rows for permitted names and supplier items, group by name, transaction date and company and return those columns ordered by lowest matching item code ascending with integer page length and offset.

**Edge cases**

- Otherwise join request rows for permitted names and supplier items, group by name, transaction date and company and return those columns ordered by lowest matching item code ascending with integer page length and offset.

**Evidence** [material_request.py L1115–1117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1115-L1117) `get_material_requests_based_on_supplier`; [material_request.py L1158–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1158-L1175) `get_material_requests_based_on_supplier`

**Tests cited** `TestMaterialRequest.test_get_material_requests_based_on_supplier`

---

<a id="e-stk-plan-068"></a>

### E-STK-PLAN-068 · Supplier quotation

`integration` · trigger `api:erpnext.stock.doctype.material_request.material_request.make_supplier_quotation` · applies to Material Request · confidence high

Map only submitted unstopped Purchase requests. Include rows with numeric ordered or fallback received below stock, carrying request references and sales order. Finalize buying values and totals and suppress reload, without recalculating partial quantities here.

**Conditions**

- Map only submitted unstopped Purchase requests.
- Finalize buying values and totals and suppress reload, without recalculating partial quantities here.

**Steps**

1. Include rows with numeric ordered or fallback received below stock, carrying request references and sales order.
2. Finalize buying values and totals and suppress reload, without recalculating partial quantities here.

**Refused when**

- Stopped, unsubmitted or nonpurchase requests fail.

**Evidence** [material_request.py L1179–1208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1179-L1208) `make_supplier_quotation`; [material_request.py L1182–1183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1182-L1183) `make_supplier_quotation.postprocess`

**Tests cited** `TestMaterialRequest.test_make_supplier_quotation`, `TestMaterialRequest.test_mappers_skip_ordered_rows_and_stopped_requests`

---

<a id="e-stk-plan-069"></a>

### E-STK-PLAN-069 · Stock movement mapping

`integration` · trigger `api:erpnext.stock.doctype.material_request.material_request.make_stock_entry` · applies to Material Request · confidence high

The Stock Entry mapping is refused for a Stopped or unsubmitted request. It declares Material Transfer, Material Issue and Customer Provided as allowed purposes, but the framework mapper enforces only equality conditions, so the purpose list is not checked on the server. It takes rows whose `ordered_qty` is below `stock_qty`, both rounded at ordered precision, copying request and job card row links, using the request unit as the source for `stock_uom` and omitting `expense_account`. The row warehouse becomes the target for transfer and customer provision and the source for any other purpose; transfer rows also take the row source warehouse, and customer provision rows allow zero valuation.

**Conditions**

- Use row warehouse as target for transfer and customer receipt or source for issue.
- Use row source for transfer and allow zero valuation for customer receipts.

**Steps**

1. Copy request and card detail links and unit into stock unit, omitting expense account.
2. Use row warehouse as target for transfer and customer receipt or source for issue.
3. Use row source for transfer and allow zero valuation for customer receipts.

**Refused when**

- A request that is not submitted fails the mapping condition.
- A stopped request is refused.

**Edge cases**

- Stock already picked on submitted pick lists is not deducted here.

**Open questions**

- Whether the ignored purpose list is intended.

**Formula**

If stock exceeds ordered stock, divide their difference by the target factor. Otherwise use zero. Multiply that quantity by the original source factor for the transfer and replace the target factor with the source factor.

**Evidence** [material_request.py L1212–1237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1212-L1237) `make_stock_entry`; [material_request.py L1215–1237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1215-L1237) `make_stock_entry.update_item`; [material_request.py L1285–1319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1285-L1319) `make_stock_entry`; [mapper.py L178–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L178-L184) `<module>`

**Tests cited** `TestMaterialRequest.test_make_stock_entry`, `TestMaterialRequest.test_material_request_transfer_warehouses`, `TestMaterialRequest.test_material_request_transfer_inventory_dimensions`, `TestMaterialRequest.test_partial_make_stock_entry`, `TestMaterialRequest.test_make_stock_entry_for_material_issue`, `TestMaterialRequest.test_make_stock_entry_material_issue_warehouse_mapping`

---

<a id="e-stk-plan-070"></a>

### E-STK-PLAN-070 · Stock movement header

`defaulting` · trigger `api:erpnext.stock.doctype.material_request.material_request.make_stock_entry` · applies to Material Request · confidence high

The new Stock Entry takes its purpose and warehouses from the request, with the header destination moved to the source for an issue. A job card or work order link sets the purpose to manufacture transfer, and customer provision then overrides it to a material receipt. The entry converts each row to stock units, rounding `transfer_qty`, reads stock at each warehouse, computes rates without failing when a rate is missing, copies the purpose to the entry type and loads job card data. A found job card sets the BOM, output quantity and BOM mode; a found work order overrides the BOM and multi-level flag, and zeroes output only when there is no job card.

**Conditions**

- Default purpose and warehouses from request, moving destination to source and clearing destination for issue.
- A found order overrides BOM and multilevel mode, sets BOM mode and zeros output only without card.

**Steps**

1. Either manufacturing link overrides purpose to manufacture transfer, then customer provision overrides to receipt.
2. Refresh transfer and actual quantities, rates and amounts tolerating missing rates, copy purpose to entry type and load job data.
3. A found card sets BOM, output and BOM mode.
4. A found order overrides BOM and multilevel mode, sets BOM mode and zeros output only without card.

**Refused when**

- A row with zero quantity is refused.
- A row with no conversion factor is refused.
- A row whose stock quantity rounds to zero is refused.

**Formula**

`transfer_qty` = `qty` × `conversion_factor`, rounded at `transfer_qty` precision; `actual_qty` = stock after the last ledger entry before posting time, or zero.

**Evidence** [material_request.py L1239–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1239-L1283) `make_stock_entry.set_missing_values`; [stock_entry.py L1012–1023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1012-L1023) `StockEntry.set_transfer_qty`; [stock_entry.py L2054–2067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2054-L2067) `StockEntry.set_actual_qty`; [stock_entry.py L902–910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L902-L910) `StockEntry.set_job_card_data`

**Tests cited** `TestMaterialRequest.test_make_stock_entry_material_issue_warehouse_mapping`

---

<a id="e-stk-plan-071"></a>

### E-STK-PLAN-071 · Work order availability

`calculation` · trigger `api:erpnext.stock.doctype.material_request.material_request.raise_work_orders` · applies to Material Request · confidence high

On POST require readable submitted Manufacture request outside Stopped. Group draft work order quantities by request detail and skip nonpositive remaining stock after rounding to row stock precision. Require an active default BOM on the item or its template.

**Conditions**

- On POST require readable submitted Manufacture request outside Stopped.
- Group draft work order quantities by request detail and skip nonpositive remaining stock after rounding to row stock precision.
- Require an active default BOM on the item or its template.

**Steps**

1. Group draft work order quantities by request detail and skip nonpositive remaining stock after rounding to row stock precision.
2. Require an active default BOM on the item or its template.

**Refused when**

- Read access is required.
- Unsubmitted requests require submission.
- Wrong purpose fails the type check.
- Stopped requests cannot generate orders.

**Formula**

Pending equals `stock_qty` minus `ordered_qty` minus draft total.

**Evidence** [material_request.py L1323–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1323-L1343) `raise_work_orders`; [material_request.py L692–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L692-L700) `get_draft_work_order_qty`

**Tests cited** `TestMaterialRequest.test_material_request_type_manufacture`, `TestMaterialRequest.test_work_orders_are_raised_once_per_requested_qty`

---

<a id="e-stk-plan-072"></a>

### E-STK-PLAN-072 · Save production drafts

`automation` · trigger `api:erpnext.stock.doctype.material_request.material_request.raise_work_orders` · applies to Material Request · confidence high

For eligible demand create a work order with request and sales links, production item, pending quantity, description, unit, project, request company, row destination and schedule, request date as start and supplied company's default work in progress warehouse. Use item detail BOM, populate operations and materials and save bypassing validation and mandatory checks. Announce created links individually or collectively before checking accumulated failures, otherwise return names. The combined error for rows without a BOM is raised only after the other orders were saved. No commit happens in this method, so in a normal web request the framework rollback would be expected to remove those orders too.

**Conditions**

- For eligible demand create a work order with request and sales links, production item, pending quantity, description, unit, project, request company, row destination and schedule, request date as start and supplied company's default work in progress warehouse.
- Announce created links individually or collectively before checking accumulated failures, otherwise return names.

**Steps**

1. Use item detail BOM, populate operations and materials and save bypassing validation and mandatory checks.
2. Announce created links individually or collectively before checking accumulated failures, otherwise return names.

**Refused when**

- Any qualifying row lacking a BOM raises a combined row and item error after processing.

**Porting notes**

- Draft selection and insertion have no explicit lock here.

**Open questions**

- Confirm that the request-level rollback discards the already saved work orders and their success message.

**Evidence** [material_request.py L1323–1325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1323-L1325) `raise_work_orders`; [material_request.py L1334–1335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1334-L1335) `raise_work_orders`; [material_request.py L1344–1399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1344-L1399) `raise_work_orders`

**Tests cited** `TestMaterialRequest.test_material_request_type_manufacture`, `TestMaterialRequest.test_work_orders_are_raised_once_per_requested_qty`

---

<a id="e-stk-plan-073"></a>

### E-STK-PLAN-073 · Transfer pick remainder

`calculation` · trigger `api:erpnext.stock.doctype.material_request.material_request.create_pick_list` · applies to Material Request · confidence high

For submitted unstopped transfers sum picked less transferred by request detail across submitted lists. Subtract this and ordered stock from requested stock, mapping only positive results at stock precision. Map purpose, detail link and source warehouse, divide remaining stock by target factor and round at row quantity precision. Restore source factor and multiply rounded units by it for stock, then locate automatically unless manual.

**Conditions**

- For submitted unstopped transfers sum picked less transferred by request detail across submitted lists.
- Subtract this and ordered stock from requested stock, mapping only positive results at stock precision.
- Restore source factor and multiply rounded units by it for stock, then locate automatically unless manual.

**Steps**

1. Subtract this and ordered stock from requested stock, mapping only positive results at stock precision.
2. Map purpose, detail link and source warehouse, divide remaining stock by target factor and round at row quantity precision.
3. Restore source factor and multiply rounded units by it for stock, then locate automatically unless manual.

**Refused when**

- Stopped, unsubmitted or nontransfer requests fail.

**Formula**

Pending stock equals `stock_qty` minus `ordered_qty` minus open picks.

**Evidence** [material_request.py L1403–1441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1403-L1441) `create_pick_list`; [material_request.py L1407–1411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1407-L1411) `create_pick_list.update_item`; [material_request.py L668–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L668-L684) `get_open_pick_qty`; [material_request.py L687–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L687-L689) `get_pending_pick_qty`

**Tests cited** `TestMaterialRequest.test_pending_qty_in_pick_list`, `TestMaterialRequest.test_pick_list_maps_only_the_qty_left_to_transfer`, `TestMaterialRequest.test_pick_list_maps_the_qty_left_after_a_transfer_and_an_open_pick`

---

<a id="e-stk-plan-074"></a>

### E-STK-PLAN-074 · Transit destination

`integration` · trigger `api:erpnext.stock.doctype.material_request.material_request.make_in_transit_stock_entry` · applies to Material Request · confidence high

Start with the request stock entry mapping. Enable transit and overwrite the header destination and every target warehouse with the supplied transit warehouse. The method does not check that the chosen warehouse is a transit warehouse, and it does not set a status on the request.

**Evidence** [material_request.py L1444–1453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1444-L1453) `make_in_transit_stock_entry`

**Tests cited** `TestMaterialRequest.test_in_transit_make_stock_entry`

---

<a id="e-stk-plan-075"></a>

### E-STK-PLAN-075 · Submit and reverse pick progress

`state` · trigger `on_submit` · applies to Pick List · confidence high

Submitting a Pick List submits its draft serial and batch bundles, builds bundles from typed serial or batch fields, then updates the list status, Sales Order picked quantities, bundle totals, sales picking status and Work Order picked quantities, and finally the picked quantity on linked request rows. Cancelling ignores links from bundles, reservations and delivery notes, cancels open reservations, repeats the same updates and also cancels submitted bundles, marks them cancelled and clears them from the rows before updating request rows. The request-row update has over-limit checking switched off.

**Conditions**

- Submit existing draft bundles then build legacy bundles on submission.

**Steps**

1. Cancellation ignores links to bundles, reservations and delivery notes and cancels open reservations first.
2. Both paths refresh list status, referenced quantities, bundle totals, sales picking status and work order picks in sequence.
3. Cancellation then detaches bundles.
4. Finally propagate picked stock to request rows via detail references with overflow enforcement disabled.

**Evidence** [pick_list.py L95–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L95-L109) `PickList.__init__`; [pick_list.py L405–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L405-L413) `PickList.on_submit`; [pick_list.py L479–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L479-L493) `PickList.on_cancel`

**Tests cited** `TestPickList.test_material_request_picked_qty_follows_the_picked_qty`, `TestPickList.test_cancelling_a_pick_list_cancels_its_open_reservations`

---

<a id="e-stk-plan-076"></a>

### E-STK-PLAN-076 · Reservation flags

`state` · trigger `onload` · applies to Pick List · confidence high

When a Pick List form loads, two flags are computed for Delivery-purpose lists from rows linked to both a Sales Order and its row. The unreserved flag, meaning picked exceeds reserved, is set only when Stock Settings `enable_stock_reservation` is on. The reserved flag, meaning some quantity is reserved, is set whether or not that setting is on. Both can be set.

**Conditions**

- The purpose is Delivery.
- The row has both `sales_order` and `sales_order_item`.

**Steps**

1. Unreserved means picked exceeds reserved and reserved means positive reserved stock.
2. Both can apply.

**Settings**

- Stock Settings `enable_stock_reservation` gates only the unreserved flag.

**Edge cases**

- Each flag is only set when true.

**Evidence** [pick_list.py L111–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L111-L117) `PickList.onload`; [pick_list.py L1179–1189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1179-L1189) `PickList.has_unreserved_stock`; [pick_list.py L1191–1201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1191-L1201) `PickList.has_reserved_stock`

**Tests cited** `TestStockReservationEntry.test_stock_reservation_from_pick_list`

---

<a id="e-stk-plan-077"></a>

### E-STK-PLAN-077 · Refresh draft context

`defaulting` · trigger `onload` · applies to Pick List · confidence high

Loading a draft Pick List that is not in the middle of a save or submit refreshes each location with the item's stock unit, the row unit or else the stock unit, the Bin `actual_qty` of the row warehouse and the company-wide stock. The conversion factor returned by the lookup is thrown away so the ordered row's factor is kept. The lookup requires Pick List permission.

**Conditions**

- The document is a draft and carries no action marker.

**Refused when**

- A user without Pick List permission cannot load the refreshed details.

**Evidence** [pick_list.py L119–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L119-L126) `PickList.onload`; [pick_list.py L2307–2320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2307-L2320) `get_item_details`

**Tests cited** `TestPickList.test_draft_pick_list_loads_with_the_ordered_conversion_factor`

---

<a id="e-stk-plan-078"></a>

### E-STK-PLAN-078 · Validation order

`validation` · trigger `validate` · applies to Pick List · confidence high

Saving or submitting a Pick List runs `validate`, which first recomputes each row's stock quantity and then refuses fractions of whole-number units for `qty` in `uom` and for `stock_qty` and `picked_qty` in `stock_uom`. It then checks expired batches, the finished goods quantity, stock sufficiency, serial number warehouses and finally that each linked Sales Order belongs to the same company. A failure at any step stops the operation. These checks see the rows as they are before any automatic reallocation, which runs later at save time.

**Conditions**

- The framework runs `validate` for save and submit, not for an update after submit.

**Steps**

1. Derive stock quantities ([E-STK-PLAN-079](/kb/rules/e-stk-plan-1/#e-stk-plan-079)).
2. Check units ([E-STK-PLAN-388](/kb/rules/e-stk-plan-4/#e-stk-plan-388)).
3. Check batches, output quantity, availability and serial numbers.
4. Compare the Sales Order company.

**Refused when**

- A disabled unit or a fractional quantity of a whole-number unit is refused ([E-STK-PLAN-388](/kb/rules/e-stk-plan-4/#e-stk-plan-388)).
- A linked Sales Order of another company fails the reference comparison ([E-STK-PLAN-396](/kb/rules/e-stk-plan-4/#e-stk-plan-396)).

**Evidence** [pick_list.py L128–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L128-L136) `PickList.validate`; [pick_list.py L288–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L288-L298) `PickList.validate_with_previous_doc`; [document.py L1746–1757](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1746-L1757) `Document.run_before_save_methods`

**Tests cited** `TestPickList.test_whole_number_qty_must_not_be_fractional`

---

<a id="e-stk-plan-079"></a>

### E-STK-PLAN-079 · Stock derivation

`calculation` · trigger `validate` · applies to Pick List · confidence high

While the Pick List is a draft, or is being submitted, each row with an `item_code` gets the item's stock unit, and a blank `uom` takes that unit. The factor is 1 when the two units match. Otherwise a row that is not a bundle component takes the factor of its Sales Order Item, or of its Material Request Item when it has no sales row, provided item and unit still match. Failing that it takes the Item's unit conversion table, and if neither matches the existing factor stays. `stock_qty` is then rewritten as quantity times factor.

**Conditions**

- The document is a draft or the current action is submit.
- Rows without an item code are left untouched.

**Steps**

1. Load item unit conversions and the factors of the referenced order rows.
2. Set the units and factor on each row.
3. Compute the stock quantity.

**Edge cases**

- The stock unit on the row is always overwritten from the item.
- In any other state, such as cancelled, nothing is recomputed.

**Formula**

`stock_qty` = `qty` × `conversion_factor`, missing values as zero, rounded at `stock_qty` precision.

**Evidence** [pick_list.py L138–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L138-L161) `PickList.set_stock_qty`; [pick_list.py L163–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L163-L181) `PickList.get_ordered_conversion_factors`; [pick_list.py L1456–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1456-L1467) `get_uom_conversion_factors`

**Tests cited** `TestPickList.test_row_stock_qty_is_derived_on_the_server`, `TestPickList.test_sales_order_pick_list_keeps_the_ordered_conversion_factor`, `TestPickList.test_submit_derives_stock_qty_from_unsaved_changes`

---

<a id="e-stk-plan-080"></a>

### E-STK-PLAN-080 · Save-time location checks

`validation` · trigger `before_save` · applies to Pick List · confidence high

On an ordinary save, not on submit, the Pick List first refreshes its status, then reallocates locations unless `pick_manually` is on. If any location rows remain, it refuses a row whose Sales Order shows exactly 100 percent picked, and then checks warehouses. The percentage test reads a cached value and uses equality, so an order recorded above 100 percent passes it.

**Conditions**

- The action is save; the framework does not run `before_save` when submitting.

**Refused when**

- A row whose Sales Order has `per_picked` equal to 100 is reported with row number and item as already picked.

**Edge cases**

- Because allocation happens after `validate`, newly allocated rows are not rechecked for stock or expiry during this save.

**Evidence** [pick_list.py L183–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L183-L190) `PickList.before_save`; [pick_list.py L300–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L300-L309) `PickList.validate_sales_order_percentage`; [document.py L1752–1757](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1752-L1757) `Document.run_before_save_methods`

**Tests cited** `TestPickList.test_pick_list_validation`

---

<a id="e-stk-plan-081"></a>

### E-STK-PLAN-081 · Stock sufficiency

`validation` · trigger `validate` · applies to Pick List · confidence high

For each row the quantity to verify is `picked_qty` when it is filled, when `scan_mode` is on or while the list is not submitted; otherwise it is `stock_qty`. Zero is skipped. A row with a batch is compared with that batch's available quantity in the warehouse, which excludes disabled and expired batches and deducts stock reservations and POS reservations. Any other row is compared with the Bin `actual_qty`, zero when there is no Bin, with no deduction for reservations. Only a strictly greater quantity is refused. Rows are tested one by one, so two rows drawing on the same stock are not added together.

**Conditions**

- Runs during `validate` on save and submit.

**Steps**

1. Otherwise use required stock.
2. Skip zero.
3. For explicit batch compare only with available item batch stock in that warehouse, otherwise use numeric Bin actual stock defaulting to zero.

**Refused when**

- A batch quantity above availability is refused, naming row, item, batch, warehouse and both quantities.
- A quantity above the Bin stock is refused, naming row, item, warehouse and both quantities.

**Edge cases**

- On submit a blank picked quantity is checked against the required stock quantity.

**Evidence** [pick_list.py L192–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L192-L232) `PickList.validate_stock_qty`; [pick_list.py L234–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L234-L238) `PickList.get_qty_to_pick`; [serial_and_batch_bundle.py L3829–3842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3829-L3842) `get_batch_qty_for_stock`; [serial_and_batch_bundle.py L3866–3890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3866-L3890) `get_auto_batch_nos`; [serial_and_batch_bundle.py L4062–4065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4062-L4065) `get_available_batches`

**Tests cited** `TestPickList.test_manual_rows_without_picked_qty_are_checked_on_submit`, `TestPickList.test_pick_list_validation_for_serial_no`, `TestPickList.test_pick_list_validation_for_batch_no`, `TestPickList.test_pick_list_validation_for_batch_no_and_serial_item`, `TestPickList.test_validate_picked_qty_with_manual_option`

---

<a id="e-stk-plan-082"></a>

### E-STK-PLAN-082 · Warehouse ownership

`validation` · trigger `before_save` · applies to Pick List · confidence high

At save time, after any reallocation, every location row must have a warehouse, and that warehouse's company must equal the list's company. The first offending row stops the save. This check is not repeated at submission.

**Conditions**

- The action is save and the list has location rows.

**Refused when**

- Missing warehouse identifies the row.
- Wrong company reports both companies and requires a replacement warehouse.

**Evidence** [pick_list.py L185–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L185-L190) `PickList.before_save`; [pick_list.py L240–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L240-L263) `PickList.validate_warehouses`

**Tests cited** `TestPickList.test_pick_list_warehouse_validation`

---

<a id="e-stk-plan-083"></a>

### E-STK-PLAN-083 · Serial membership

`validation` · trigger `validate` · applies to Pick List · confidence high

For each row with serial number text, the text is split on commas and new lines and trimmed. Every name must be a Serial No whose current warehouse is the row warehouse; item and status are not filtered. The comparison is a case-sensitive set difference between typed names and names found. The first row with a missing name stops the operation.

**Conditions**

- The row has serial number text.

**Refused when**

- The missing serial numbers are listed with the row number and warehouse.

**Edge cases**

- Serial numbers held only in a bundle, with no text on the row, are not checked here.

**Evidence** [pick_list.py L265–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L265-L286) `PickList.check_serial_no_status`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

**Tests cited** `TestPickList.test_pick_list_validation_for_serial_no`

---

<a id="e-stk-plan-084"></a>

### E-STK-PLAN-084 · Reserved order barrier

`validation` · trigger `before_submit` · applies to Pick List · confidence high

When a Delivery Pick List is submitted, each distinct linked Sales Order is checked for open stock reservations: submitted entries whose delivered quantity is below the reserved quantity, on any order row or bundle component. One such order stops submission. Other purposes skip the step. The same refusal applies earlier, when a Pick List is first created from a Sales Order.

**Conditions**

- The purpose is Delivery, or the list is being created from a Sales Order.

**Refused when**

- The user is told to unreserve the named Sales Order's stock before picking.

**Evidence** [pick_list.py L311–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L311-L315) `PickList.before_submit`; [pick_list.py L353–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L353-L360) `PickList.validate_sales_order`; [pick_list.py L1204–1215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1204-L1215) `validate_no_reserved_stock`; [stock_reservation_entry.py L1069–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1069-L1085) `get_sre_reserved_qty_details_for_voucher`; [sales_order.py L2415–2416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2415-L2416) `create_pick_list`

**Tests cited** `TestPickList.test_picklist_reserved_qty_validation`, `TestStockReservationEntry.test_pick_list_is_blocked_for_reserved_bundle_components`

---

<a id="e-stk-plan-085"></a>

### E-STK-PLAN-085 · Scanning completeness

`validation` · trigger `before_submit` · applies to Pick List · confidence high

After `validate`, submission goes through every row. With `scan_mode` on, a row whose `picked_qty` is below `stock_qty` is refused, compared exactly with no rounding. With scanning off, a zero or blank picked quantity is replaced by the stock quantity and saved; a partly picked row keeps its figure. Picking more than required is not refused here.

**Conditions**

- The list is being submitted.

**Refused when**

- A scan shortfall names the row and the additional stock units still required.

**Edge cases**

- The fill-in happens after the whole-unit and availability checks of `validate`.

**Evidence** [pick_list.py L362–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L362-L374) `PickList.validate_picked_items`; [pick_list.py L311–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L311-L315) `PickList.before_submit`

**Tests cited** `TestPickList.test_manual_rows_without_picked_qty_are_checked_on_submit`, `TestPickList.test_validate_picked_qty_with_manual_option`

---

<a id="e-stk-plan-086"></a>

### E-STK-PLAN-086 · Selected stock match

`validation` · trigger `before_submit` · applies to Pick List · confidence high

Before submission the chosen serial or batch selection must match what was picked. A row's selected quantity is the absolute total of its Serial and Batch Bundle, or, when that is empty or zero, the number of serial numbers typed on the row. A non-zero selection that differs from `picked_qty`, both rounded at the picked quantity precision, stops submission. A row with only a batch number and no bundle has no selection figure and is not checked.

**Conditions**

- The list is being submitted.

**Steps**

1. Use a truthy bundle total else parsed serial count.
2. Compare only nonzero selections with picked stock at picked precision.

**Refused when**

- The selected and picked quantities are reported with the row number.

**Evidence** [pick_list.py L376–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L376-L389) `PickList.validate_picked_serial_and_batch`; [pick_list.py L391–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L391-L403) `PickList.get_bundle_qty`

**Tests cited** `TestPickList.test_short_picked_serial_row_needs_only_the_picked_serial_nos`, `TestPickList.test_short_picked_batch_row_bundle_holds_the_picked_qty`, `TestPickList.test_short_picked_batch_bundle_row_needs_only_the_picked_qty`

---

<a id="e-stk-plan-087"></a>

### E-STK-PLAN-087 · Partition work order demand

`validation` · trigger `before_submit` · applies to Pick List · confidence high

Skip without work order, otherwise lock it. Cache request liveness by name, requiring submitted and unstopped. With live request and detail subtract each picked quantity from cached detail stock less ordered. Aggregate other rows by item for the work order demand check in [E-STK-PLAN-039](/kb/rules/e-stk-plan-1/#e-stk-plan-039).

**Conditions**

- A linked work order is required.
- Only a submitted request outside Stopped with a detail reference uses the request ceiling.
- All other rows contribute their picked quantities to the work order check.

**Steps**

1. Cache request liveness by name, requiring submitted and unstopped.
2. With live request and detail subtract each picked quantity from cached detail stock less ordered.
3. Aggregate other rows by item for the work order demand check in [E-STK-PLAN-039](/kb/rules/e-stk-plan-1/#e-stk-plan-039).

**Refused when**

- A pick exceeding remaining detail demand by a positive amount rounded to six places identifies row and request.

**Edge cases**

- Without a work order nothing is checked; with one the order is locked for the rest of the transaction.
- For rows covered by a live request, the pending figure deducts only what was already ordered; other Pick Lists are not deducted in this branch.
- Rows whose request is stopped, draft or cancelled count towards the work order demand.

**Evidence** [pick_list.py L317–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L317-L351) `PickList.validate_pending_qty_in_work_order`; [pick_list.py L1226–1231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1226-L1231) `is_live_material_request`

**Tests cited** `TestMaterialRequest.test_mr_pick_list_qty_validation`

---

<a id="e-stk-plan-088"></a>

### E-STK-PLAN-088 · Batch expiry

`validation` · trigger `validate` · applies to Pick List · confidence high

During `validate`, on save and on submit, the batches named on rows that have a `picked_qty`, or on every batch row when `pick_manually` is on, are looked up. Any whose `expiry_date` is before today stops the operation; a batch expiring today or with no expiry date passes. Batches held only inside a bundle, with no batch number on the row, are not examined.

**Conditions**

- The row has a batch number and either a picked quantity or manual picking.

**Refused when**

- All expired batch names are listed with a request to restock.

**Evidence** [pick_list.py L415–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L415-L440) `PickList.validate_expired_batches`

**Tests cited** `TestPickList.test_manual_pick_of_an_expired_batch_is_refused_before_picked_qty_is_set`

---

<a id="e-stk-plan-089"></a>

### E-STK-PLAN-089 · Legacy bundle creation

`state` · trigger `on_submit` · applies to Pick List · confidence high

On submission, draft bundles linked to rows are submitted first. Then every row with serial or batch text requires `use_serial_batch_fields`, even if the row already has a bundle; otherwise submission stops. A flagged row without a bundle gets a new outward Serial and Batch Bundle for the picked quantity, built from the parsed serial numbers and, for a batch, the whole picked quantity on that batch. The new bundle is submitted at once and its name is saved on the row. Rows with neither serial nor batch text are skipped.

**Conditions**

- The list is being submitted.

**Steps**

1. Submit linked drafts.
2. Refuse text on rows without the old-fields flag.
3. Create and link missing bundles.

**Refused when**

- Serial or batch text on a row without the old serial and batch fields option asks the user to enable it.

**Edge cases**

- If the builder produces no entries it returns an empty result and the row link is left blank.

**Evidence** [pick_list.py L442–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L442-L470) `PickList.make_bundle_using_old_serial_batch_fields`; [pick_list.py L539–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L539-L544) `PickList.validate_serial_and_batch_bundle`; [serial_batch_bundle.py L1354–1371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1354-L1371) `SerialBatchCreation.make_serial_and_batch_bundle`

**Tests cited** `TestPickList.test_short_picked_batch_row_bundle_holds_the_picked_qty`

---

<a id="e-stk-plan-090"></a>

### E-STK-PLAN-090 · Freeze reserved lists

`validation` · trigger `on_update_after_submit` · applies to Pick List · confidence high

Any update of a submitted Pick List is refused while a Delivery row linked to both a Sales Order and its row has reserved stock. This includes saving after refreshing current stock and changing print grouping. Lists of other purposes, or without reserved stock, pass. The `validate` checks are not run again on such an update.

**Conditions**

- The purpose is Delivery and some linked row has `stock_reserved_qty` above zero.

**Refused when**

- The user is told to cancel the Stock Reservation Entries before updating the list.

**Evidence** [pick_list.py L472–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L472-L477) `PickList.on_update_after_submit`; [pick_list.py L1191–1201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1191-L1201) `PickList.has_reserved_stock`; [document.py L1733–1741](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1733-L1741) `Document.run_before_save_methods`

---

<a id="e-stk-plan-091"></a>

### E-STK-PLAN-091 · Release and detach

`state` · trigger `on_cancel` · applies to Pick List · confidence high

On cancellation the list ignores links from Serial and Batch Bundle, Stock Reservation Entry and Delivery Note. It cancels, without notice, the submitted reservations created from this list whose delivered quantity is still below the reserved quantity. After the status and picked quantity refreshes, each submitted bundle on a row is flagged cancelled, has its voucher number cleared, is cancelled and is removed from the row. Draft or already cancelled bundles are left alone.

**Conditions**

- For each linked submitted bundle mark cancelled and blank its voucher number, then cancel it and persist a null row link.

**Steps**

1. For each linked submitted bundle mark cancelled and blank its voucher number, then cancel it and persist a null row link.
2. Leave other bundle states untouched.

**Edge cases**

- Fully delivered reservation entries are not cancelled.

**Evidence** [pick_list.py L495–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L495-L502) `PickList.cancel_open_stock_reservation_entries`; [pick_list.py L504–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L504-L518) `PickList.delink_serial_and_batch_bundle`; [pick_list.py L479–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L479-L493) `PickList.on_cancel`; [stock_reservation_entry.py L2253–2276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2253-L2276) `cancel_stock_reservation_entries`

**Tests cited** `TestPickList.test_cancelling_a_pick_list_cancels_its_open_reservations`

---

<a id="e-stk-plan-092"></a>

### E-STK-PLAN-092 · Connect bundles

`integration` · trigger `on_update` · applies to Pick List · confidence high

After a Pick List is saved, each row that links a Serial and Batch Bundle has the bundle re-pointed at this list and row, as detailed in [E-STK-PLAN-374](/kb/rules/e-stk-plan-4/#e-stk-plan-374). Rows without a bundle are skipped, and nothing happens without location rows.

**Conditions**

- When locations exist load each referenced bundle and apply its serial and batch values routine with the list and row.
- Skip rows without links.

**Edge cases**

- Skip rows without links.

**Evidence** [pick_list.py L520–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L520-L522) `PickList.on_update`; [pick_list.py L524–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L524-L529) `PickList.linked_serial_and_batch_bundle`

---

<a id="e-stk-plan-093"></a>

### E-STK-PLAN-093 · Delete bundles

`state` · trigger `on_trash` · applies to Pick List · confidence high

Deleting the list requests deletion of each referenced serial and batch bundle without filtering by submission status.

**Conditions**

- Deleting the list requests deletion of each referenced serial and batch bundle without filtering by submission status.

**Evidence** [pick_list.py L531–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L531-L532) `PickList.on_trash`; [pick_list.py L534–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L534-L537) `PickList.remove_serial_and_batch_bundle`

---

<a id="e-stk-plan-094"></a>

### E-STK-PLAN-094 · Pick lifecycle

`state` · trigger `called-by:PickList.before_save` · applies to Pick List · confidence high

Saving, submitting, cancelling or a linked stock movement recomputes `status` and writes it directly. The first matching state wins in this order: Cancelled; Completed for a fully delivered Delivery list; Partly Delivered; Partially Transferred; Completed when fully transferred; Open for a submitted list; otherwise Draft. Transfer progress applies only to non-Delivery lists with a non-zero picked total and a positive transferred total; it is complete when every row has transferred at least its picked quantity.

**Conditions**

- An explicit status passed by a caller is written instead of the computed one.

**Steps**

1. Cancellation wins, then Delivery maps full delivery to Completed and partial to Partly Delivered.
2. For other purposes require nonzero total picked and positive total transferred, returning Completed only when every row transferred at least its pick and Partially Transferred otherwise.
3. Without progress use Open for submitted lists and Draft otherwise.

**Edge cases**

- The delivery states depend only on `delivery_status`, not on the document being submitted.

**Evidence** [pick_list.py L546–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L546-L551) `PickList.update_status`; [pick_list.py L562–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L562-L582) `PickList.get_transfer_status`; [pick_list.py L584–585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L584-L585) `PickList.is_fully_transferred`; [pick_list.py L587–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L587-L588) `PickList.is_partially_transferred`; [status_updater.py L184–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L184-L195) `<module>`; [status_updater.py L260–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L278) `<module>`; [status_updater.py L184–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L184-L196) `<module>`; [status_updater.py L260–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L281) `StatusUpdater.get_status`

**Tests cited** `TestPickList.test_over_transferred_row_keeps_pick_list_open_for_pending_rows`, `TestPickList.test_pick_list_status`, `TestPickList.test_pick_list_partial_transfer_status`

---

<a id="e-stk-plan-095"></a>

### E-STK-PLAN-095 · Movement existence

`state` · trigger `called-by:PickList.stock_entry_exists` · applies to Pick List · confidence high

Only submitted nondelivery lists check for any Stock Entry linked by pick list name. Even drafts and cancelled entries qualify because no status filter is used.

**Conditions**

- Only submitted nondelivery lists check for any Stock Entry linked by pick list name.

**Edge cases**

- Draft and cancelled Stock Entries count because no status filter is used.
- No caller of this method was found in the application; the status rules use the transfer progress instead.

**Evidence** [pick_list.py L553–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L553-L560) `PickList.stock_entry_exists`; [pick_list.py L2365–2366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2365-L2366) `stock_entry_exists`

---

<a id="e-stk-plan-096"></a>

### E-STK-PLAN-096 · Persist order picks

`state` · trigger `called-by:PickList.on_submit` · applies to Pick List · confidence high

Collect packed references preferentially, otherwise sales detail references. For each nonempty set lock and sum submitted pick rows by corresponding reference and order, accumulating stock and picked quantities. Check allowance, then bulk write numeric picked totals to corresponding detail records, zeroing references absent from results and preserving modification timestamps.

**Conditions**

- Collect packed references preferentially, otherwise sales detail references.
- For each nonempty set lock and sum submitted pick rows by corresponding reference and order, accumulating stock and picked quantities.

**Steps**

1. For each nonempty set lock and sum submitted pick rows by corresponding reference and order, accumulating stock and picked quantities.
2. Check allowance, then bulk write numeric picked totals to corresponding detail records, zeroing references absent from results and preserving modification timestamps.

**Porting notes**

- Grouping selects additional nonaggregated columns.

**Evidence** [pick_list.py L590–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L590-L604) `PickList.update_reference_qty`; [pick_list.py L606–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L606-L615) `PickList.update_packed_items_qty`; [pick_list.py L617–626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L617-L626) `PickList.update_sales_order_item_qty`; [pick_list.py L1234–1262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1234-L1262) `get_picked_items_qty`

**Tests cited** `TestPickList.test_sales_order_row_cannot_be_picked_beyond_its_qty`, `TestPickList.test_bundle_with_repeated_component_is_picked_per_packed_row`, `TestPickList.test_bundle_picked_qty_counts_components_picked_across_pick_lists`

---

<a id="e-stk-plan-097"></a>

### E-STK-PLAN-097 · Refresh upstream picking

`state` · trigger `called-by:PickList.on_submit` · applies to Pick List · confidence high

Lock each distinct sales order in first occurrence order and refresh picking status. If linked to a work order, write each required row's untransferred submitted pick total by item excluding live request coverage, defaulting to zero without altering timestamps.

**Conditions**

- Only distinct, nonblank sales links trigger order updates.
- A work order is required for updating manufacturing picks.

**Edge cases**

- If linked to a work order, write each required row's untransferred submitted pick total by item excluding live request coverage, defaulting to zero without altering timestamps.

**Evidence** [pick_list.py L628–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L628-L635) `PickList.update_sales_order_picking_status`; [pick_list.py L637–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L637-L641) `PickList.update_picked_qty_in_work_order`; [work_order.py L2615–2648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2615-L2648) `<module>`

---

<a id="e-stk-plan-098"></a>

### E-STK-PLAN-098 · Reserve picked stock

`automation` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.PickList.create_stock_reservation_entries` · applies to Pick List · confidence high

The whitelisted reserve action needs write access to the Pick List. Rows with a warehouse, a Sales Order and a Sales Order Item are grouped by order; each asks to reserve picked less already reserved stock, against the Packed Item for bundle components, with its bundle. Each order then creates the entries without a Sales Order permission check: ordinary rows go through the sales reservation routine, which requires Stock Settings `enable_stock_reservation` and skips rows it cannot reserve (see the sales reservation rules from [E-STK-PLAN-279](/kb/rules/e-stk-plan-3/#e-stk-plan-279) onward), and component rows are reserved against the order's packed rows. The form offers the button on Delivery lists in status Open where some linked row is picked above its reserved quantity.

**Conditions**

- On POST require list write access.

**Steps**

1. Check write permission.
2. Build the requests per order.
3. Pass each group to the order, keeping the notification choice, which defaults to on.

**Settings**

- Stock Settings `enable_stock_reservation` must be on for ordinary rows.

**Refused when**

- A user without write access to the Pick List is refused.

**Edge cases**

- The method itself does not check that the list is submitted, and does not filter out zero or negative requests; the reservation routines decide.

**Open questions**

- Whether a draft list can reserve through a direct call depends on validation inside Stock Reservation Entry, which was not examined here.

**Formula**

`qty_to_reserve` = `picked_qty` − `stock_reserved_qty`.

**Evidence** [pick_list.py L644–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L644-L673) `PickList.create_stock_reservation_entries`; [sales_order.py L1027–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1027-L1067) `SalesOrder._create_stock_reservation_entries`; [stock_reservation_entry.py L1979–1981](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1979-L1981) `create_stock_reservation_entries_for_so_items`; [stock_reservation_entry.py L898–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L898-L903) `validate_stock_reservation_settings`; [pick_list.js L155–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L155-L162) `<module>`; [pick_list.py L1180–1189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1180-L1189) `PickList.has_unreserved_stock`

**Tests cited** `TestStockReservationEntry.test_item_picked_from_two_warehouses_is_reserved`, `TestStockReservationEntry.test_stock_reservation_from_pick_list`, `TestStockReservationEntry.test_stock_reservation_from_pick_list_for_product_bundle`, `TestStockReservationEntry.test_bundle_component_picked_from_two_warehouses_is_reserved`

---

<a id="e-stk-plan-099"></a>

### E-STK-PLAN-099 · Unreserve list

`permission` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.PickList.cancel_stock_reservation_entries` · applies to Pick List · confidence high

The whitelisted unreserve action needs write access. It cancels every submitted Stock Reservation Entry created from this list whose delivered quantity is below its reserved quantity, oldest first, and shows a notice when something was cancelled and notification is on, which is the default. The form offers the button on Delivery lists in status Open with reserved stock, after a confirmation.

**Conditions**

- On POST require list write access and request cancellation by originating list type and name, forwarding notification preference defaulting true.

**Refused when**

- Missing write access denies release.

**Evidence** [pick_list.py L676–686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L676-L686) `PickList.cancel_stock_reservation_entries`; [stock_reservation_entry.py L2253–2279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2253-L2279) `cancel_stock_reservation_entries`; [pick_list.js L164–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L164-L175) `<module>`

**Tests cited** `TestStockReservationEntryValidation.test_read_only_users_cannot_reserve_stock`

---

<a id="e-stk-plan-100"></a>

### E-STK-PLAN-100 · Picking tolerance

`validation` · trigger `called-by:PickList.update_packed_items_qty` · applies to Pick List · confidence high

Fetch referenced quantities by name using packed quantity for components and sales stock for ordinary rows. Skip missing or zero ordered quantities and compare aggregate picked and permitted stock rounded separately to six places.

**Conditions**

- Fetch referenced quantities by name using packed quantity for components and sales stock for ordinary rows.
- Skip missing or zero ordered quantities and compare aggregate picked and permitted stock rounded separately to six places.

**Settings**

- Stock Settings `over_picking_allowance` expands the ceiling.

**Refused when**

- An excess identifies order and item and suggests checking other lists.

**Edge cases**

- Skip missing or zero ordered quantities and compare aggregate picked and permitted stock rounded separately to six places.

**Formula**

Maximum equals ordered quantity × (1 + `over_picking_allowance` / 100).

**Evidence** [pick_list.py L688–708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L688-L708) `PickList.validate_picked_qty`

**Tests cited** `TestPickList.test_sales_order_row_cannot_be_picked_beyond_its_qty`, `TestPickList.test_over_allowance_picking`

---

<a id="e-stk-plan-101"></a>

### E-STK-PLAN-101 · Location scope

`permission` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.PickList.set_item_locations` · applies to Pick List · confidence high

Location allocation first requires write access when a Pick List of this name already exists in the database, then applies the finished goods quantity check. Sources are the `parent_warehouse` and its descendants; without one, a work order list uses a company group warehouse that has no parent, and its descendants; otherwise no warehouse restriction list is built. For work order lists each item's source warehouse is read from the order's requirement rows, the last row winning. Company Transit warehouses, and the work order's work in progress warehouse, are excluded.

**Conditions**

- On POST require write access if a named list actually exists.
- Include parent warehouse and descendants or for work orders use a company root group without parent and descendants.

**Steps**

1. Check output and aggregate demand and holds.
2. Include parent warehouse and descendants or for work orders use a company root group without parent and descendants.
3. Index work order sources by item, last result winning.
4. Exclude company transit warehouses and any linked work in progress warehouse.

**Refused when**

- A saved list cannot be reallocated without write access.

**Evidence** [pick_list.py L711–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L711-L743) `PickList.set_item_locations`; [pick_list.py L841–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L841-L852) `PickList.get_excluded_warehouses`

**Tests cited** `TestPickList.test_delivery_pick_prefers_the_order_warehouse_and_skips_transit`, `TestPickList.test_work_order_pick_leaves_out_the_wip_warehouse`, `TestPickList.test_pick_list_warehouse_for_work_order`

---

<a id="e-stk-plan-102"></a>

### E-STK-PLAN-102 · Reuse item availability

`automation` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.PickList.set_item_locations` · applies to Pick List · confidence high

Allocation groups the outstanding requirement rows ([E-STK-PLAN-104](/kb/rules/e-stk-plan-1/#e-stk-plan-104)), then removes every row with no picked quantity and renumbers the rest. For each requirement the preferred source is its row warehouse, or for work orders the item's source warehouse with descendants, which is also added in front of the shared search list and stays there for later items. Availability is fetched once per item code, using that item's total demand, existing holds, the rejected-warehouse option, the exclusions and the list's own sales and work orders; all candidates are kept when the first row's unit is whole-number. Later rows of the item consume what earlier rows left.

**Conditions**

- Remove only rows whose picked quantity is falsy, retaining even a negative pick.
- Prefer row warehouse outside work orders, otherwise prepend the order item source and descendants to the shared search scope with deduplication.
- Fetch locations once per item using aggregate demand, holds, rejection preference and exclusions, keeping all candidates for whole units.

**Steps**

1. Remove only rows whose picked quantity is falsy, retaining even a negative pick.
2. Prefer row warehouse outside work orders, otherwise prepend the order item source and descendants to the shared search scope with deduplication.
3. Fetch locations once per item using aggregate demand, holds, rejection preference and exclusions, keeping all candidates for whole units.
4. Consume that shared list across rows.

**Edge cases**

- A row with a negative picked quantity is retained.

**Evidence** [pick_list.py L745–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L745-L787) `PickList.set_item_locations`; [pick_list.py L932–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L932-L938) `PickList.get_own_vouchers`

**Tests cited** `TestPickList.test_delivery_pick_prefers_the_order_warehouse_and_skips_transit`, `TestPickList.test_work_order_pick_uses_serials_reserved_for_it`, `TestPickList.test_rows_of_the_same_serialized_item_get_different_serial_nos`, `TestPickList.test_pick_counts_serial_nos_reserved_by_other_pick_list_once`

---

<a id="e-stk-plan-103"></a>

### E-STK-PLAN-103 · Merge location results

`state` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.PickList.set_item_locations` · applies to Pick List · confidence high

Each allocated piece is a copy of its requirement row with the allocated quantity, stock quantity, warehouse, batch and serial text, and `use_serial_batch_fields` set on. Pieces with the same item, warehouse, unit, batch, serial text, order or request row and packed row are added together. A picked quantity above the stock quantity is cut to it, and the pieces are appended after the retained rows. If a submitted list ends up empty, the code tries to restore the earlier rows with zero quantities and warns the user to restock or cancel; the saved reference is the live row list itself, so nothing is actually restored. The list is saved only when the caller asks.

**Conditions**

- Cap picked at stock and append consecutively after retained rows.
- If submitted output is empty attempt to reappend captured rows with stock and picked zero and warn to replenish or cancel.
- Save only on request.

**Steps**

1. Combine by item, warehouse, unit, batch, serial text, sales detail or fallback request detail and packed reference, adding quantity and stock.
2. Cap picked at stock and append consecutively after retained rows.
3. If submitted output is empty attempt to reappend captured rows with stock and picked zero and warn to replenish or cancel.
4. Save only on request.

**Edge cases**

- The framework returns the child list itself, so removing and appending rows also changes the supposed copy.

**Porting notes**

- The captured list may alias the collection modified by removal.

**Open questions**

- The ineffective restore is read from the code and was not run.

**Evidence** [pick_list.py L789–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L789-L839) `PickList.set_item_locations`; [pick_list.py L745–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L745-L756) `PickList.set_item_locations`; [document.py L2459–2464](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2459-L2464) `Document.get`; [pick_list.py L1317–1323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1317-L1323) `get_items_with_location_and_quantity`

**Tests cited** `TestPickList.test_pick_list_splits_row_according_to_warehouse_availability`, `TestPickList.test_pick_list_for_items_with_multiple_UOM`

---

<a id="e-stk-plan-104"></a>

### E-STK-PLAN-104 · Group outstanding requirements

`calculation` · trigger `called-by:PickList.set_item_locations` · applies to Pick List · confidence high

Requirement rows are rows without a picked quantity. An item that is neither a stock item nor has an enabled Product Bundle is left out. Rows are grouped by item, unit, warehouse, batch, sales row or else request row, and packed row, in first-seen order. The first row of a group absorbs later quantities; later stock quantities are rounded before adding, the first row's is not. The total demand per item is the sum of each row's rounded stock quantity.

**Conditions**

- Skip picked rows and nonstock items without an enabled Product Bundle.

**Steps**

1. Clear index and name and group in encounter order by item, unit, warehouse, batch, sales or fallback request detail and packed reference.
2. Keep first row and add subsequent raw quantities and individually precision-rounded stock.
3. Also total individually rounded stock per item.

**Refused when**

- A missing item on an unpicked row requires an item code.

**Edge cases**

- Skip picked rows and nonstock items without an enabled Product Bundle.

**Formula**

Item demand = sum of `stock_qty`, each rounded at its precision.

**Evidence** [pick_list.py L854–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L854-L885) `PickList.aggregate_item_qty`

**Tests cited** `TestPickList.test_pick_list_for_items_with_multiple_UOM`, `TestPickList.test_bundle_with_repeated_component_is_picked_per_packed_row`

---

<a id="e-stk-plan-105"></a>

### E-STK-PLAN-105 · Manufacturing output

`validation` · trigger `validate` · applies to Pick List · confidence high

For the purpose Material Transfer for Manufacture, a blank or exactly zero `for_qty` is refused, both when validating and before locations are allocated. Negative values pass this test.

**Conditions**

- For Material Transfer for Manufacture reject absent or exactly zero output.

**Refused when**

- Missing or zero `for_qty` prompts for positive finished quantity.

**Edge cases**

- A negative value is outside this particular condition.

**Evidence** [pick_list.py L887–891](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L887-L891) `PickList.validate_for_qty`; [pick_list.py L716–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L716-L716) `PickList.set_item_locations`; [pick_list.py L133–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L133-L133) `PickList.validate`

---

<a id="e-stk-plan-106"></a>

### E-STK-PLAN-106 · Grouped pick print

`report` · trigger `before_print` · applies to Pick List · confidence high

Only with `group_same_items` combine by item, warehouse, unit and batch with blank fallback. Preserve first row metadata and sum numeric transaction, stock and picked amounts. Replace rows and renumber from one.

**Conditions**

- Only with `group_same_items` combine by item, warehouse, unit and batch with blank fallback.

**Steps**

1. Preserve first row metadata and sum numeric transaction, stock and picked amounts.
2. Replace rows and renumber from one.

**Edge cases**

- Grouping happens only with `group_same_items` and changes the document in memory for printing.
- Rows of different orders with the same key are merged, keeping the first row's references.

**Evidence** [pick_list.py L893–895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L893-L895) `PickList.before_print`; [pick_list.py L897–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L897-L912) `PickList.group_similar_items`

**Tests cited** `TestPickList.test_pick_list_grouping_before_print`, `TestPickList.test_grouped_print_keeps_different_uoms_apart`

---

<a id="e-stk-plan-107"></a>

### E-STK-PLAN-107 · Bundle requirements

`calculation` · trigger `called-by:PickList.update_bundle_picked_qty` · applies to Pick List · confidence high

Keep existing order details linked through components once in location order. Join packed rows in index order, retaining stock components only. Cache component definitions per parent, consuming first matching packed row per occurrence. Multiply component units by conversion factor or unity. If rounded product with order stock differs from recorded packed quantity and the original ratio is truthy, retain that ratio instead.

**Conditions**

- Join packed rows in index order, retaining stock components only.
- If rounded product with order stock differs from recorded packed quantity and the original ratio is truthy, retain that ratio instead.

**Steps**

1. Join packed rows in index order, retaining stock components only.
2. Cache component definitions per parent, consuming first matching packed row per occurrence.
3. Multiply component units by conversion factor or unity.
4. If rounded product with order stock differs from recorded packed quantity and the original ratio is truthy, retain that ratio instead.

**Edge cases**

- If rounded product with order stock differs from recorded packed quantity and the original ratio is truthy, retain that ratio instead.

**Formula**

Original ratio equals packed units divided by order stock, or zero without order stock.

**Evidence** [pick_list.py L1054–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1054-L1065) `PickList._get_product_bundles`; [pick_list.py L1067–1096](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1067-L1096) `PickList._get_product_bundle_qty_map`; [packed_item.py L409–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L409-L433) `<module>`; [packed_item.py L504–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L504-L544) `<module>`

**Tests cited** `TestPickList.test_bundle_picked_qty_converts_component_uom`, `TestPickList.test_bundle_delivery_keeps_order_qty_after_component_uom_change`, `TestPickList.test_bundle_with_repeated_component_is_picked_per_packed_row`, `TestPickList.test_bundle_picked_qty_skips_non_stock_and_pools_repeated_components`

---

<a id="e-stk-plan-108"></a>

### E-STK-PLAN-108 · Whole bundle fit

`calculation` · trigger `called-by:PickList._compute_picked_qty_for_bundle` · applies to Pick List · confidence high

Round available component stock to packed quantity precision. Start with truncated stock divided by total requirement per bundle. Increment while the next bundle count fits, then decrement while nonzero and excessive, rounding each occurrence separately before summing.

**Conditions**

- Increment while the next bundle count fits, then decrement while nonzero and excessive, rounding each occurrence separately before summing.

**Steps**

1. Start with truncated stock divided by total requirement per bundle.
2. Increment while the next bundle count fits, then decrement while nonzero and excessive, rounding each occurrence separately before summing.

**Edge cases**

- The quantity is first rounded to Packed Item `qty` precision.
- A component whose per-bundle quantities sum to zero would cause a division by zero.

**Formula**

Required stock equals sum of individually rounded products of count and occurrence requirement.

**Evidence** [pick_list.py L1270–1281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1270-L1281) `get_whole_bundle_count`; [pick_list.py L1284–1285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1284-L1285) `get_packed_bundle_qty`

**Tests cited** `TestPickList.test_bundle_picked_qty_counts_component_qty_a_delivery_packs`, `TestPickList.test_no_delivery_note_when_less_than_one_bundle_is_picked`

---

<a id="e-stk-plan-109"></a>

### E-STK-PLAN-109 · Bundle bottleneck

`calculation` · trigger `called-by:PickList.on_submit` · applies to Pick List · confidence high

On submission and cancellation, for each sales row of a bundle picked on this list, the picked quantity of its stock components is read from the order's Packed Item rows, which total all submitted Pick Lists, and summed per component code. The smallest number of whole bundles that any component supports is written to the Sales Order Item `picked_qty`, or zero when there are no stock components. Delivery mapping applies the same count to this list's own rows, optionally net of delivered quantity.

**Conditions**

- For list-only counts pool matching locations instead, subtracting delivered stock only in pending mode.

**Formula**

Bundle quantity equals minimum supported count across stock component codes.

**Evidence** [pick_list.py L914–930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L914-L930) `PickList.update_bundle_picked_qty`; [pick_list.py L1098–1110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1098-L1110) `PickList._compute_picked_qty_for_bundle`; [pick_list.py L409–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L409-L411) `PickList.on_submit`; [pick_list.py L488–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L488-L490) `PickList.on_cancel`

**Tests cited** `TestPickList.test_bundle_picked_qty_counts_components_picked_across_pick_lists`, `TestPickList.test_bundle_picked_qty_skips_non_stock_and_pools_repeated_components`, `TestPickList.test_picklist_with_partial_bundles`

---

<a id="e-stk-plan-110"></a>

### E-STK-PLAN-110 · Distribute component deliveries

`calculation` · trigger `called-by:update_pick_list_status` · applies to Pick List · confidence high

Group component locations by order detail, code, warehouse and batch or blank. Without groups return. Assign counts of distinct lowercased picked serials intersecting delivered serials first. Distribute remaining nonnegative delivered stock in row order up to picked less assigned per row. Round at delivered precision and bulk persist only changes without timestamp updates, then refresh delivery progress.

**Conditions**

- Without groups return.
- Round at delivered precision and bulk persist only changes without timestamp updates, then refresh delivery progress.

**Steps**

1. Without groups return.
2. Assign counts of distinct lowercased picked serials intersecting delivered serials first.
3. Distribute remaining nonnegative delivered stock in row order up to picked less assigned per row.
4. Round at delivered precision and bulk persist only changes without timestamp updates, then refresh delivery progress.

**Edge cases**

- Without groups return.

**Formula**

Residual equals maximum of zero and delivered less serial matches.

**Evidence** [pick_list.py L1112–1148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1112-L1148) `PickList.update_bundle_delivered_qty`; [pick_list.py L1151–1165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1151-L1165) `PickList._get_bundle_location_delivered_qty`

**Tests cited** `TestPickList.test_serialized_bundle_is_delivered_partly_from_pick_list`, `TestPickList.test_next_bundle_delivery_takes_the_component_warehouse_not_delivered_yet`, `TestPickList.test_bundle_delivered_with_unpicked_serial_no_counts_on_pick_list`, `TestPickList.test_partial_bundle_delivery_with_split_pick_list_rows`

---

<a id="e-stk-plan-111"></a>

### E-STK-PLAN-111 · Delivery percentage

`state` · trigger `called-by:PickList.update_bundle_delivered_qty` · applies to Pick List · confidence high

Divide summed absolute deliveries capped per row at absolute picks by total absolute picks, zero without picks. Persist percentage rounded nearest even to six places and delivery state without changing modified time. Below 0.001 is Not Delivered, at least 99.999999 is Fully Delivered and intermediate is Partly Delivered.

**Conditions**

- Divide summed absolute deliveries capped per row at absolute picks by total absolute picks, zero without picks.
- Persist percentage rounded nearest even to six places and delivery state without changing modified time.

**Steps**

1. Persist percentage rounded nearest even to six places and delivery state without changing modified time.
2. Below 0.001 is Not Delivered, at least 99.999999 is Fully Delivered and intermediate is Partly Delivered.

**Edge cases**

- This routine runs only for lists with bundle component rows.
- With no picked quantity the percentage is zero and the status is Not Delivered.

**Formula**

`per_delivered` equals capped fraction times 100.

**Evidence** [pick_list.py L1167–1177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1167-L1177) `PickList._set_delivery_status_from_items`; [status_updater.py L11–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L11-L12) `<module>`; [status_updater.py L729–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L729-L767) `<module>`

**Tests cited** `TestPickList.test_delivery_note_and_sales_invoice_both_count_as_delivered`, `TestPickList.test_pick_list_status`

---

<a id="e-stk-plan-112"></a>

### E-STK-PLAN-112 · Linked movement refresh

`state` · trigger `called-by:SellingController.update_pick_list_status` · applies to Pick List · confidence high

A linked Delivery Note, Sales Invoice or Stock Entry passes a Pick List name here. The list is reloaded, bundle component deliveries are recalculated, the status is recomputed and work order picked quantities are refreshed, in that order. A blank name does nothing. Lists without bundle rows skip the delivery recalculation.

**Conditions**

- For a provided list name reload the list and recalculate component deliveries, run status update and refresh work order picking in sequence.

**Evidence** [pick_list.py L1218–1223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1218-L1223) `update_pick_list_status`; [pick_list.py L1125–1126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1125-L1126) `PickList.update_bundle_delivered_qty`

**Tests cited** `TestPickList.test_delivery_note_and_sales_invoice_both_count_as_delivered`, `TestPickList.test_pick_list_partial_transfer_status`

---

<a id="e-stk-plan-113"></a>

### E-STK-PLAN-113 · Index competing holds

`calculation` · trigger `called-by:PickList.set_item_locations` · applies to Pick List · confidence high

Without demand return empty. Index other holds by item then warehouse with batch if present. Split nonempty serial lines or fetch bundle serials if missing. For a bundle without explicit batch or serials add absolute batch quantities separately per warehouse and batch instead of the row hold. Otherwise accumulate held stock and extend serial lists, then incorporate current picks.

**Conditions**

- Without demand return empty.
- Index other holds by item then warehouse with batch if present.
- Split nonempty serial lines or fetch bundle serials if missing.
- For a bundle without explicit batch or serials add absolute batch quantities separately per warehouse and batch instead of the row hold.
- Otherwise accumulate held stock and extend serial lists, then incorporate current picks.

**Steps**

1. Index other holds by item then warehouse with batch if present.
2. Split nonempty serial lines or fetch bundle serials if missing.
3. For a bundle without explicit batch or serials add absolute batch quantities separately per warehouse and batch instead of the row hold.
4. Otherwise accumulate held stock and extend serial lists, then incorporate current picks.

**Edge cases**

- Without demand return empty.
- Otherwise accumulate held stock and extend serial lists, then incorporate current picks.

**Formula**

Batch holds sum absolute bundle batch totals.

**Evidence** [pick_list.py L940–986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L940-L986) `PickList.get_picked_items_details`

**Tests cited** `TestPickList.test_picklist_deducts_quantities_from_multiple_bundle_batches`

---

<a id="e-stk-plan-114"></a>

### E-STK-PLAN-114 · Current list holds

`calculation` · trigger `called-by:PickList.get_picked_items_details` · applies to Pick List · confidence high

Only rows with positive picked quantity contribute current holds. Group by item and warehouse plus explicit batch if any. Accumulate stock quantity when truthy else picked quantity and collect nonempty newline serial entries.

**Conditions**

- Only rows with positive picked quantity contribute current holds.
- Group by item and warehouse plus explicit batch if any.
- Accumulate stock quantity when truthy else picked quantity and collect nonempty newline serial entries.

**Steps**

1. Group by item and warehouse plus explicit batch if any.
2. Accumulate stock quantity when truthy else picked quantity and collect nonempty newline serial entries.

**Edge cases**

- Only rows with positive picked quantity contribute current holds.

**Formula**

Current hold equals sum of stock or fallback picked units.

**Evidence** [pick_list.py L988–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L988-L1008) `PickList.update_picked_item_from_current_pick_list`

**Tests cited** `TestPickList.test_rows_of_the_same_serialized_item_get_different_serial_nos`

---

<a id="e-stk-plan-115"></a>

### E-STK-PLAN-115 · Competing list query

`calculation` · trigger `called-by:PickList.get_picked_items_details` · applies to Pick List · confidence high

Competing holds come from rows of other Pick Lists, including drafts, for the demanded items, where the list is neither Completed nor Cancelled and the row is not cancelled and has a positive picked or stock quantity. A submitted row with a picked quantity holds picked less delivered and transferred, never below zero; any other row holds its stock quantity. Rows of a fully delivered or closed sales row, or of a fully ordered or stopped request row, are ignored. The rows are locked, read oldest list first, and no company or warehouse filter applies. They are then capped, and only rows still holding stock, or reduced by the cap, are returned.

**Conditions**

- Exclude closed or fully delivered sales rows and stopped or fully ordered request rows using database rounding at ordered precision for requests.
- After capping retain nonzero or reduced rows.

**Steps**

1. Exclude current named list, completed or cancelled parents, cancelled details and rows lacking positive stock or pick.
2. Exclude closed or fully delivered sales rows and stopped or fully ordered request rows using database rounding at ordered precision for requests.
3. Submitted positive picks hold positive picked less delivered and transferred, floored at zero.
4. Others hold stock quantity.
5. After capping retain nonzero or reduced rows.

**Formula**

Pending equals `picked_qty` less `delivered_qty` and `transferred_qty`.

**Evidence** [pick_list.py L1010–1052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1010-L1052) `PickList._get_pick_list_items`; [pick_list.py L1343–1356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1343-L1356) `get_settled_sales_order_item_query`; [pick_list.py L1359–1376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1359-L1376) `get_settled_material_request_item_query`

**Tests cited** `TestPickList.test_closed_sales_order_releases_the_stock_its_pick_list_holds`, `TestPickList.test_settled_material_request_releases_the_stock_its_pick_list_holds`, `TestPickList.test_pick_list_stops_holding_rows_delivered_without_it`, `TestPickList.test_transferred_qty_is_no_longer_held_by_the_pick_list`

---

<a id="e-stk-plan-116"></a>

### E-STK-PLAN-116 · Single-location cap

`calculation` · trigger `called-by:PickList._get_pick_list_items` · applies to Pick List · confidence high

Group only noncomponent sales details with a single distinct warehouse and batch pair. Exclude groups with batch-tracked bundled rows lacking explicit batch. For groups over their ceiling assign oldest rows first up to remaining ceiling rounded at pick stock precision, flag reductions even to zero and subtract assigned amounts.

**Conditions**

- Group only noncomponent sales details with a single distinct warehouse and batch pair.
- For groups over their ceiling assign oldest rows first up to remaining ceiling rounded at pick stock precision, flag reductions even to zero and subtract assigned amounts.

**Steps**

1. Exclude groups with batch-tracked bundled rows lacking explicit batch.
2. For groups over their ceiling assign oldest rows first up to remaining ceiling rounded at pick stock precision, flag reductions even to zero and subtract assigned amounts.

**Formula**

Held quantity equals rounded minimum of current hold and remaining ceiling.

**Evidence** [pick_list.py L1379–1392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1379-L1392) `cap_holds_to_pending_order_qty`; [pick_list.py L1395–1415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1395-L1415) `get_rows_picked_at_one_location`

**Tests cited** `TestPickList.test_partly_delivered_split_pick_keeps_its_holds`, `TestPickList.test_reduced_hold_keeps_its_picked_serials_away_from_other_picks`

---

<a id="e-stk-plan-117"></a>

### E-STK-PLAN-117 · Sales hold ceiling

`calculation` · trigger `called-by:cap_holds_to_pending_order_qty` · applies to Pick List · confidence high

Ignore empty groups and missing orders. Round stock less delivered transaction units times factor at sales stock precision. Add allowance on full ordered stock and clamp to zero. Only cap when summed holds rounded at pick stock precision exceed that ceiling rounded at the same precision.

**Conditions**

- Add allowance on full ordered stock and clamp to zero.
- Only cap when summed holds rounded at pick stock precision exceed that ceiling rounded at the same precision.

**Steps**

1. Round stock less delivered transaction units times factor at sales stock precision.
2. Add allowance on full ordered stock and clamp to zero.
3. Only cap when summed holds rounded at pick stock precision exceed that ceiling rounded at the same precision.

**Settings**

- Stock Settings `over_picking_allowance` protects extra picks.

**Edge cases**

- Only cap when summed holds rounded at pick stock precision exceed that ceiling rounded at the same precision.

**Formula**

Ceiling equals pending stock plus ordered stock × `over_picking_allowance` / 100 before clamping.

**Evidence** [pick_list.py L1418–1437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1418-L1437) `get_qty_to_hold`; [pick_list.py L1440–1453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1440-L1453) `get_order_stock_qty`

**Tests cited** `TestPickList.test_pick_list_holds_only_what_a_partly_delivered_order_row_still_needs`, `TestPickList.test_pick_made_after_a_partial_delivery_keeps_its_hold`, `TestPickList.test_over_picked_qty_stays_held`

---

<a id="e-stk-plan-118"></a>

### E-STK-PLAN-118 · Allocate stock and serials

`calculation` · trigger `called-by:PickList.set_item_locations` · applies to Pick List · confidence high

Allocation takes the required stock quantity, or the transaction quantity for a submitted row whose stock quantity is zero. While the remainder is above zero at quantity precision, the next location supplies the smaller of the remainder and its stock, and the quantity is that stock divided by the row factor. For a whole-number unit the quantity is rounded down and the stock recomputed; a location that cannot supply one whole unit is dropped from the list kept for that item and is not offered to later rows. Serial numbers are the first integer count of the location's list. Unused stock and serial numbers go back to the front for later rows.

**Conditions**

- Use required stock, substituting transaction quantity for submitted zero-stock rows.
- While positive at quantity precision pop locations in order and divide lesser of demand and supply by factor or unity.
- For whole units floor and recompute stock with row factor, discarding zero fits.

**Steps**

1. While positive at quantity precision pop locations in order and divide lesser of demand and supply by factor or unity.
2. For whole units floor and recompute stock with row factor, discarding zero fits.
3. Emit warehouse, batch, legacy mode and newline serial prefix of integer stock length.
4. Subtract stock and prepend any unused location remainder with consumed serials removed, updating shared availability.

**Edge cases**

- The fallback quantity for a zero-stock submitted row is used as stock quantity without conversion.
- Demand that cannot be met is simply left unallocated here.

**Formula**

Remaining equals initial demand less allocated stock.

**Evidence** [pick_list.py L1288–1340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1288-L1340) `get_items_with_location_and_quantity`

**Tests cited** `TestPickList.test_get_items_with_location_trims_allocated_serial_nos`, `TestPickList.test_whole_number_uom_moves_past_a_location_too_small_for_one_unit`, `TestPickList.test_rows_of_the_same_serialized_item_get_the_oldest_serial_nos_in_a_fractional_uom`

---

<a id="e-stk-plan-119"></a>

### E-STK-PLAN-119 · Availability pipeline

`automation` · trigger `called-by:PickList.set_item_locations; called-by:_get_transfer_locations (production planning)` · applies to Pick List, Production Plan · confidence high

To find where an item can be picked, the system chooses the candidate source from the cached item flags: both serial and batch tracked, serial only, batch only, or neither. It then, in this order, drops excluded warehouses, deducts the holds of other picks, removes serial numbers reserved for other vouchers (serial items only), orders or trims the result, and, unless validation is switched off, warns about a shortage.

**Conditions**

- Excluded warehouses, holds, priority warehouses, rejected-warehouse choice and own vouchers are whatever the caller passes.
- The Pick List caller loads an item once and keeps all locations when the row unit (`uom`) requires whole numbers; it takes priority from the row warehouse, or from the work order source warehouse and its children.
- The production plan caller skips items whose required stock quantity is not positive, passes no holds, priorities or own vouchers, keeps all locations and switches validation off.

**Steps**

1. Select the candidate query from `has_serial_no` and `has_batch_no`.
2. Remove warehouses listed in `exclude_warehouses`.
3. Apply holds when hold details are given.
4. Remove reserved serial numbers when the item has serial numbers.
5. If locations remain: reorder by priority when all are kept, otherwise trim to the required quantity.
6. Unless `ignore_validation` is set, run the shortage check.

**Evidence** [pick_list.py L1470–1536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1470-L1536) `get_available_item_locations`; [pick_list.py L760–785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L760-L785) `PickList.set_item_locations`; [production_plan.py L2841–2858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2841-L2858) `_get_transfer_locations`

**Tests cited** `TestPickList.test_delivery_pick_prefers_the_order_warehouse_and_skips_transit`, `TestPickList.test_work_order_pick_leaves_out_the_wip_warehouse`

---

<a id="e-stk-plan-120"></a>

### E-STK-PLAN-120 · Prioritize warehouses

`calculation` · trigger `called-by:get_available_item_locations` · applies to Pick List · confidence high

Priority warehouses are moved to the front of the candidate list; within the priority group and within the rest the original candidate order is kept, so the order of the priority list itself has no effect. When the list is also trimmed, locations are taken in that order until one holds at least the remaining demand; that one is cut to the remaining demand and all later ones are dropped. When the caller keeps all locations, nothing is cut.

**Conditions**

- Ordering and trimming run only when at least one candidate location exists.
- Without priority warehouses the candidate order is unchanged.

**Steps**

1. Split candidates into priority and other warehouses and concatenate them.
2. For each location: if its quantity is greater than or equal to the remaining demand, set its quantity to the remaining demand, keep it and stop.
3. Otherwise subtract its quantity from the demand and keep it.

**Edge cases**

- No rounding is applied to the running demand.
- Trimming changes only the quantity; any serial number list on the location is left at full length here.
- If supply is short, every location is kept unchanged.

**Formula**

remaining demand(next) = remaining demand - location quantity

**Evidence** [pick_list.py L1528–1531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1528-L1531) `get_available_item_locations`; [pick_list.py L1539–1545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1539-L1545) `prioritize_locations`; [pick_list.py L1548–1560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1548-L1560) `get_locations_based_on_required_qty`

**Tests cited** `TestPickList.test_delivery_pick_prefers_the_order_warehouse_and_skips_transit`

---
