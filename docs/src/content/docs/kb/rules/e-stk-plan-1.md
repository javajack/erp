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

Validation first searches by item and warehouse alone, including disabled rules. It permits the same record to be edited.

**Conditions**

- A different matching rule blocks saving as a duplicate.

**Refused when**

- A different matching rule blocks saving as a duplicate.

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

Before checking capacity even on disabled rules, set the item stock unit and default the rule unit to it. Resolve the factor from the first matching unit conversion for the item or its template with identical stock unit, nonvariants first. Fall back to general unit conversion on no match and unity on missing factor, absent item or stock unit match. Allocation also defaults to unity without both item and unit.

**Conditions**

- Before checking capacity even on disabled rules, set the item stock unit and default the rule unit to it.
- Resolve the factor from the first matching unit conversion for the item or its template with identical stock unit, nonvariants first.
- Fall back to general unit conversion on no match and unity on missing factor, absent item or stock unit match.
- Allocation also defaults to unity without both item and unit.

**Steps**

1. Resolve the factor from the first matching unit conversion for the item or its template with identical stock unit, nonvariants first.
2. Fall back to general unit conversion on no match and unity on missing factor, absent item or stock unit match.
3. Allocation also defaults to unity without both item and unit.

**Refused when**

- Strict conversion callers can reject a stock item missing its unit factor, but this call uses permissive lookup.

**Formula**

`stock_capacity` = `capacity` × `conversion_factor`

**Evidence** [putaway_rule.py L44–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L44-L49) `PutawayRule.validate`; [putaway_rule.py L108–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L108-L112) `PutawayRule.set_stock_capacity`; [putaway_rule.py L165–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L165-L169) `get_row_conversion_factor`; [get_item_details.py L1883–1916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1916) `<module>`

**Tests cited** `TestPutawayRule.test_putaway_rule_resolves_a_missing_conversion_factor`, `TestPutawayRule.test_putaway_rule_capacity_is_set_before_it_is_checked`

---

<a id="e-stk-plan-004"></a>

### E-STK-PLAN-004 · Capacity lower bound

`validation` · trigger `validate` · applies to Putaway Rule · confidence high

Skip disabled rules. Compare numeric stock capacity against today's balance, allowing equality, then require truthy entered capacity. There is no independent negative sign test.

**Conditions**

- Skip disabled rules.
- Compare numeric stock capacity against today's balance, allowing equality, then require truthy entered capacity.

**Steps**

1. Compare numeric stock capacity against today's balance, allowing equality, then require truthy entered capacity.
2. There is no independent negative sign test.

**Refused when**

- A smaller capacity reports current stock and unit as the minimum.
- Zero or missing capacity prompts a positive capacity requirement.

**Edge cases**

- Skip disabled rules.

**Evidence** [putaway_rule.py L90–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L90-L106) `PutawayRule.validate_capacity`

**Tests cited** `TestPutawayRule.test_putaway_rule_capacity_is_set_before_it_is_checked`, `TestPutawayRule.test_putaway_rule_can_be_disabled_when_stock_exceeds_its_capacity`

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

`calculation` · trigger `api:erpnext.stock.doctype.putaway_rule.putaway_rule.get_available_putaway_capacity` · applies to Putaway Rule · confidence high

The public lookup checks read access to the named rule. Read its item, warehouse and stock capacity even if disabled, then subtract the previous stock ledger balance as of today at current time, using zero without a ledger row. Clamp negative space to zero.

**Conditions**

- Read its item, warehouse and stock capacity even if disabled, then subtract the previous stock ledger balance as of today at current time, using zero without a ledger row.

**Steps**

1. Read its item, warehouse and stock capacity even if disabled, then subtract the previous stock ledger balance as of today at current time, using zero without a ledger row.
2. Clamp negative space to zero.

**Refused when**

- Missing rule read access denies lookup.
- The balance lookup denies users without Item read access.
- The shared balance helper rejects invalid inventory dimension keys when supplied, though this call supplies none.

**Formula**

`free_space` = max(`stock_capacity` − `balance_qty`, 0)

**Evidence** [putaway_rule.py L116–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L116-L119) `get_available_putaway_capacity`; [putaway_rule.py L122–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L122-L128) `_get_available_putaway_capacity`; [utils.py L136–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L136-L209) `<module>`

**Tests cited** `TestPutawayRule.test_warehouse_capacity_dashbord`

---

<a id="e-stk-plan-007"></a>

### E-STK-PLAN-007 · Preview authorization

`permission` · trigger `api:erpnext.stock.doctype.putaway_rule.putaway_rule.apply_putaway_rule` · applies to Putaway Rule · confidence high

Allow write-capable callers on Purchase Receipt or Stock Entry within applicable Company user restrictions. Without Item read access return nothing. Decode rows and require an unlimited permission-filtered name lookup to cover every distinct selected bundle before allocating.

**Conditions**

- Allow write-capable callers on Purchase Receipt or Stock Entry within applicable Company user restrictions.
- Without Item read access return nothing.
- Decode rows and require an unlimited permission-filtered name lookup to cover every distinct selected bundle before allocating.

**Steps**

1. Without Item read access return nothing.
2. Decode rows and require an unlimited permission-filtered name lookup to cover every distinct selected bundle before allocating.

**Refused when**

- Other voucher types are denied.
- Missing voucher write permission denies preview.
- A company outside a nonempty allowed set is denied.
- Any missing or unreadable bundle denies preview.

**Edge cases**

- Without Item read access return nothing.

**Evidence** [putaway_rule.py L132–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L132-L162) `apply_putaway_rule`

**Tests cited** `TestPutawayRule.test_putaway_rule_preview_refuses_a_bundle_the_user_cannot_read`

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

While either balance remains positive at its precision, take the smaller of pending stock and nonzero space. Divide by factor and for whole units floor the result and recompute stock, skipping zero allocations. Append a row per allocation, preserving rejects only on the first, accumulate individually rounded stock and subtract unrounded allocations from both balances and shared space. Record residual demand without appending it.

**Conditions**

- While either balance remains positive at its precision, take the smaller of pending stock and nonzero space.
- Divide by factor and for whole units floor the result and recompute stock, skipping zero allocations.
- Append a row per allocation, preserving rejects only on the first, accumulate individually rounded stock and subtract unrounded allocations from both balances and shared space.
- Record residual demand without appending it.

**Steps**

1. Divide by factor and for whole units floor the result and recompute stock, skipping zero allocations.
2. Append a row per allocation, preserving rejects only on the first, accumulate individually rounded stock and subtract unrounded allocations from both balances and shared space.
3. Record residual demand without appending it.

**Formula**

Allocated stock equals allocated transaction units times the factor.

**Evidence** [putaway_rule.py L247–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L247-L283) `_apply_putaway_rule`

**Tests cited** `TestPutawayRule.test_putaway_rules_with_insufficient_capacity`, `TestPutawayRule.test_putaway_rules_multi_uom`, `TestPutawayRule.test_putaway_rules_multi_uom_whole_uom`, `TestPutawayRule.test_putaway_rules_skip_undersized_whole_uom_rule`, `TestPutawayRule.test_putaway_rule_on_stock_entry_material_transfer_reoccuring_item`

---

<a id="e-stk-plan-013"></a>

### E-STK-PLAN-013 · Prevent split loss

`validation` · trigger `called-by:_apply_putaway_rule` · applies to Putaway Rule · confidence high

Only after pending balances clear, compare rounded accumulated allocations against original stock. For each allocation and the original, round receipt quantity to row precision before conversion but use raw Stock Entry quantity, then round the product to stock precision. Round the sum again to stock precision.

**Conditions**

- Only after pending balances clear, compare rounded accumulated allocations against original stock.
- For each allocation and the original, round receipt quantity to row precision before conversion but use raw Stock Entry quantity, then round the product to stock precision.

**Steps**

1. For each allocation and the original, round receipt quantity to row precision before conversion but use raw Stock Entry quantity, then round the product to stock precision.
2. Round the sum again to stock precision.

**Refused when**

- If allocated stock falls short, identify the row, item and both totals and suggest changing quantity or disabling allocation.

**Edge cases**

- Only after pending balances clear, compare rounded accumulated allocations against original stock.

**Formula**

Stock equivalent equals rounded product of applicable quantity and factor.

**Evidence** [putaway_rule.py L194–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L194-L208) `_apply_putaway_rule`; [putaway_rule.py L200–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L200-L202) `_apply_putaway_rule.is_pending`; [putaway_rule.py L204–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L204-L208) `_apply_putaway_rule.get_row_stock_qty`; [putaway_rule.py L284–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L284-L289) `_apply_putaway_rule`; [putaway_rule.py L304–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L304-L312) `validate_rounding_shortfall`

**Tests cited** `TestPutawayRule.test_submit_a_fractional_qty_split_across_rules`, `TestPutawayRule.test_split_is_refused_when_its_rounded_rows_add_up_to_less`

---

<a id="e-stk-plan-014"></a>

### E-STK-PLAN-014 · Handle incomplete allocation

`state` · trigger `called-by:_apply_putaway_rule` · applies to Putaway Rule · confidence high

List unassigned item links and amounts as a warning outside submission. If a nonempty replacement differs, split bundles, replace the original list in place and alert the caller. Leave the list intact for empty or equivalent output. Return rows only for sync requests.

**Conditions**

- If a nonempty replacement differs, split bundles, replace the original list in place and alert the caller.
- Leave the list intact for empty or equivalent output.
- Return rows only for sync requests.

**Steps**

1. If a nonempty replacement differs, split bundles, replace the original list in place and alert the caller.
2. Leave the list intact for empty or equivalent output.
3. Return rows only for sync requests.

**Refused when**

- With strict submission enabled any unassigned quantity blocks submission with the shortage list.

**Edge cases**

- If a nonempty replacement differs, split bundles, replace the original list in place and alert the caller.
- Leave the list intact for empty or equivalent output.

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

Skip if no enabled rule exists anywhere. Sum voucher movements with warehouses per item and warehouse and keep only positive nets rounded at stock capacity precision. Fetch enabled rules matching both sets and discard cross-pairs absent from the result, skipping empty input. Compare each net with available space rounded to the same precision.

**Conditions**

- Skip if no enabled rule exists anywhere.
- Sum voucher movements with warehouses per item and warehouse and keep only positive nets rounded at stock capacity precision.
- Fetch enabled rules matching both sets and discard cross-pairs absent from the result, skipping empty input.

**Steps**

1. Sum voucher movements with warehouses per item and warehouse and keep only positive nets rounded at stock capacity precision.
2. Fetch enabled rules matching both sets and discard cross-pairs absent from the result, skipping empty input.
3. Compare each net with available space rounded to the same precision.

**Refused when**

- Excess receipts identify item, warehouse, net and free space and ask for quantity or rule adjustment.

**Edge cases**

- Skip if no enabled rule exists anywhere.

**Porting notes**

- There is no explicit capacity lock in this check.

**Formula**

Net receipt equals rounded sum of signed movements.

**Evidence** [putaway_rule.py L533–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L533-L551) `validate_putaway_capacity`; [putaway_rule.py L554–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L554-L565) `get_enabled_putaway_rules`; [putaway_rule.py L568–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L568-L578) `_prepare_over_receipt_message`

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

### E-STK-PLAN-023 · Order consistency

`validation` · trigger `validate` · applies to Material Request · confidence high

After type cleanup and inherited validation, check scheduling and amounts and screen linked Sales Orders for hold or closure. Compare nonblank order company and detail item, unit and factor as specified in [E-STK-PLAN-396](/kb/rules/e-stk-plan-4/#e-stk-plan-396), allowing repeated references. Enforce whole quantities separately for transaction and stock units.

**Conditions**

- After type cleanup and inherited validation, check scheduling and amounts and screen linked Sales Orders for hold or closure.
- Compare nonblank order company and detail item, unit and factor as specified in [E-STK-PLAN-396](/kb/rules/e-stk-plan-4/#e-stk-plan-396), allowing repeated references.
- Enforce whole quantities separately for transaction and stock units.

**Steps**

1. Compare nonblank order company and detail item, unit and factor as specified in [E-STK-PLAN-396](/kb/rules/e-stk-plan-4/#e-stk-plan-396), allowing repeated references.
2. Enforce whole quantities separately for transaction and stock units.

**Refused when**

- A linked order on hold or closed blocks processing with the order name and status.
- A mismatched reference identifies inconsistent fields.
- Fractional amounts in whole units are invalid.

**Evidence** [material_request.py L130–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L130-L144) `MaterialRequest.validate_with_previous_doc`; [material_request.py L188–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L188-L198) `MaterialRequest.validate`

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

For each request item copy numeric projected stock from the item and warehouse Bin and reset ordered and received amounts to zero where fields exist. Check master existence, warehouse and item lifetime. Compare nonempty item codes together with receipt, purchase order, request and supplier quotation references.

**Conditions**

- For each request item copy numeric projected stock from the item and warehouse Bin and reset ordered and received amounts to zero where fields exist.

**Steps**

1. Check master existence, warehouse and item lifetime.
2. Compare nonempty item codes together with receipt, purchase order, request and supplier quotation references.

**Settings**

- Buying Settings `allow_multiple_items` permits repeated tuples.

**Refused when**

- Repeated tuples fail when Buying Settings `allow_multiple_items` is off.
- A missing Item identifies the offending row.
- A stock item with nonzero quantity requires a warehouse unless supplier delivered.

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

### E-STK-PLAN-031 · Buying list fallback

`defaulting` · trigger `validate` · applies to Material Request · confidence high

Retain a supplied enabled buying list. Otherwise clear it and use the defaults buying list only if enabled for buying and readable, leaving it empty on failure. The enabled test requires both a nonempty name and a truthy cached `enabled` flag before the buying flag is read.

**Conditions**

- Otherwise clear it and use the defaults buying list only if enabled for buying and readable, leaving it empty on failure.

**Edge cases**

- Otherwise clear it and use the defaults buying list only if enabled for buying and readable, leaving it empty on failure.

**Evidence** [material_request.py L232–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L232-L232) `MaterialRequest.validate`; [material_request.py L234–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L234-L245) `MaterialRequest.set_buying_price_list`; [material_request.py L703–704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L703-L704) `is_valid_buying_price_list`; [price_list.py L144–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L144-L145) `<module>`

---

<a id="e-stk-plan-032"></a>

### E-STK-PLAN-032 · Selective repricing

`calculation` · trigger `on_update` · applies to Material Request · confidence high

Only an existing request changed to a nonempty buying list triggers rate refresh. Query item prices by item, list, row unit and transaction date without party. With prices and truthy quantity take the first unrestricted pack or exact nonzero multiple, falling back to stock unit when no row-unit prices exist and units differ. Multiply a different-unit price by factor only when `price_not_uom_dependent` is false. Persist each non-null rate as both list and row rate with rounded amount and alert after processing even if none matched.

**Conditions**

- Only an existing request changed to a nonempty buying list triggers rate refresh.
- Query item prices by item, list, row unit and transaction date without party.
- With prices and truthy quantity take the first unrestricted pack or exact nonzero multiple, falling back to stock unit when no row-unit prices exist and units differ.
- Multiply a different-unit price by factor only when `price_not_uom_dependent` is false.
- Persist each non-null rate as both list and row rate with rounded amount and alert after processing even if none matched.

**Steps**

1. Query item prices by item, list, row unit and transaction date without party.
2. With prices and truthy quantity take the first unrestricted pack or exact nonzero multiple, falling back to stock unit when no row-unit prices exist and units differ.
3. Multiply a different-unit price by factor only when `price_not_uom_dependent` is false.
4. Persist each non-null rate as both list and row rate with rounded amount and alert after processing even if none matched.

**Settings**

- Price List `price_not_uom_dependent` suppresses factor multiplication.

**Edge cases**

- Only an existing request changed to a nonempty buying list triggers rate refresh.

**Formula**

Amount equals new rate times quantity rounded to child amount precision.

**Evidence** [material_request.py L247–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L247-L253) `MaterialRequest.on_update`; [material_request.py L255–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L255-L289) `MaterialRequest.update_item_rates`; [get_item_details.py L1611–1664](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1611-L1664) `<module>`; [get_item_details.py L1691–1699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1691-L1699) `<module>`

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

Lock a linked Job Card and skip its ceiling if Manufacturing Settings `job_card_excess_transfer` is enabled. Group incoming stock by card detail and compare only matching card rows with required minus summed submitted unstopped request stock linked to the card detail.

**Conditions**

- Lock a linked Job Card and skip its ceiling if Manufacturing Settings `job_card_excess_transfer` is enabled.
- Group incoming stock by card detail and compare only matching card rows with required minus summed submitted unstopped request stock linked to the card detail.

**Settings**

- Manufacturing Settings `job_card_excess_transfer` bypasses this limit.

**Refused when**

- A positive excess rounded at required quantity precision reports the nonnegative pending amount and unit.

**Formula**

Excess equals incoming minus required plus requested.

**Evidence** [material_request.py L393–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L393-L396) `MaterialRequest.before_submit`; [material_request.py L398–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L398-L401) `MaterialRequest.validate_pending_qty_in_job_card`; [job_card.py L1679–1716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1679-L1716) `<module>`

---

<a id="e-stk-plan-039"></a>

### E-STK-PLAN-039 · Work order demand

`validation` · trigger `before_submit` · applies to Material Request · confidence high

Only for Material Transfer with work order and no job card, lock the order and sum incoming stock by item. Ignore items outside requirements. At Work Order Item required precision compare rounded incoming with rounded sum of transfer allowances for matching requirements less nonreturn transfers, pending requests and pending picks.

**Conditions**

- Only for Material Transfer with work order and no job card, lock the order and sum incoming stock by item.
- At Work Order Item required precision compare rounded incoming with rounded sum of transfer allowances for matching requirements less nonreturn transfers, pending requests and pending picks.

**Steps**

1. Ignore items outside requirements.
2. At Work Order Item required precision compare rounded incoming with rounded sum of transfer allowances for matching requirements less nonreturn transfers, pending requests and pending picks.

**Refused when**

- Excess identifies item, work order and pending stock floored at zero.

**Edge cases**

- Only for Material Transfer with work order and no job card, lock the order and sum incoming stock by item.

**Formula**

Pending equals aggregate allowed less transferred, requested and picked.

**Evidence** [material_request.py L393–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L393-L396) `MaterialRequest.before_submit`; [material_request.py L403–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L403-L413) `MaterialRequest.validate_pending_qty_in_work_order`; [work_order.py L2554–2587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2554-L2587) `<module>`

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

Read the persisted request state before invoking status computation with Cancelled. A stopped request is outside this specific prohibition.

**Conditions**

- Read the persisted request state before invoking status computation with Cancelled.

**Refused when**

- Closed or On Hold requests fail with their current state.

**Evidence** [material_request.py L415–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L415-L419) `MaterialRequest.before_cancel`; [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `<module>`

**Tests cited** `TestMaterialRequest.test_mr_changes_from_pending_to_cancelled_after_cancel`

---

<a id="e-stk-plan-042"></a>

### E-STK-PLAN-042 · Manual status write

`permission` · trigger `api:erpnext.stock.doctype.material_request.material_request.update_status` · applies to Material Request · confidence high

Require write access on the loaded request. Before transition checks use database time difference between stored and supplied modification timestamps. After setting status refresh bins, job card and work order counters in order.

**Conditions**

- Require write access on the loaded request.
- Before transition checks use database time difference between stored and supplied modification timestamps.
- After setting status refresh bins, job card and work order counters in order.

**Steps**

1. Before transition checks use database time difference between stored and supplied modification timestamps.
2. After setting status refresh bins, job card and work order counters in order.

**Refused when**

- Missing write permission denies the change.
- A nonzero database time difference requires a refresh.

**Evidence** [material_request.py L806–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L806-L809) `update_status`; [material_request.py L421–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L421-L426) `MaterialRequest.check_modified_date`; [material_request.py L428–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L428-L434) `MaterialRequest.update_status`

**Tests cited** `TestMaterialRequest.test_mr_changes_from_stopped_to_pending_after_reopen`, `TestMaterialRequest.test_stopped_mr_changes_to_pending_after_reopen`, `TestMaterialRequest.test_pending_mr_changes_to_stopped_after_stop`

---

<a id="e-stk-plan-043"></a>

### E-STK-PLAN-043 · Transition restrictions

`validation` · trigger `called-by:MaterialRequest.update_status` · applies to Material Request · confidence high

A cancelled request can only retain its status. A draft accepts only Pending as its proposed status. Other current statuses have no local transition restriction.

**Conditions**

- A cancelled request can only retain its status.
- A draft accepts only Pending as its proposed status.

**Steps**

1. A draft accepts only Pending as its proposed status.
2. Other current statuses have no local transition restriction.

**Refused when**

- Changing Cancelled fails because cancellation is final.
- Other draft transitions fail because submission is required.

**Evidence** [material_request.py L436–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L436-L458) `MaterialRequest.status_can_change`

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

For manufacture write summed work order demand after checking increases at ordered precision. Equal or reduced totals bypass both stop and ceiling tests, even if still excessive. A Work Order with both request and detail links refreshes only that detail. Persist the ordered total, refresh the percentage and then refresh work order counters.

**Conditions**

- For manufacture write summed work order demand after checking increases at ordered precision.
- Equal or reduced totals bypass both stop and ceiling tests, even if still excessive.
- The order caller needs both request links, and the request must be for manufacture for this branch to apply.

**Settings**

- Stock Settings `mr_qty_allowance` increases the order ceiling by a percentage of requested stock.

**Refused when**

- An increase on a stopped request reports the stop.
- An increase beyond the rounded stock allowance reports the permitted total.

**Formula**

Round `stock_qty` × (1 + numeric `mr_qty_allowance` / 100) at `ordered_qty` precision.

**Evidence** [material_request.py L538–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L538-L546) `MaterialRequest.update_completed_qty`; [material_request.py L574–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L574-L588) `MaterialRequest.validate_work_order_qty`; [work_order.py L1881–1885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1881-L1885) `<module>`; [material_request.py L502–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L502-L514) `MaterialRequest.update_completed_qty`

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

Only linked transfer requests refresh work order rows. Write per-item positive pending stock from submitted unstopped transfers without job cards. Separately write positive picked less transferred amounts from submitted lists for this order only when request detail is blank or request is unsubmitted, cancelled or stopped. Both default to zero and preserve modification times.

**Conditions**

- Only linked transfer requests refresh work order rows.
- Write per-item positive pending stock from submitted unstopped transfers without job cards.
- Separately write positive picked less transferred amounts from submitted lists for this order only when request detail is blank or request is unsubmitted, cancelled or stopped.

**Steps**

1. Write per-item positive pending stock from submitted unstopped transfers without job cards.
2. Separately write positive picked less transferred amounts from submitted lists for this order only when request detail is blank or request is unsubmitted, cancelled or stopped.
3. Both default to zero and preserve modification times.

**Edge cases**

- Only linked transfer requests refresh work order rows.

**Evidence** [material_request.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L561-L568) `MaterialRequest.update_requested_qty_in_work_order`; [work_order.py L2589–2648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2589-L2648) `<module>`

---

<a id="e-stk-plan-049"></a>

### E-STK-PLAN-049 · Job card coverage

`calculation` · trigger `called-by:MaterialRequest.on_submit` · applies to Material Request · confidence high

Only refresh a linked card. Sum stock on submitted unstopped requests per card detail. Take the minimum requested fraction among positive requirements or zero if none, multiply by card output and persist rounded at requested precision.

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

`requested_qty` = minimum coverage × `for_quantity`

**Evidence** [material_request.py L570–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L570-L572) `MaterialRequest.update_requested_qty_in_job_card`; [job_card.py L1679–1692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1679-L1692) `<module>`; [job_card.py L1718–1726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1718-L1726) `<module>`

---

<a id="e-stk-plan-050"></a>

### E-STK-PLAN-050 · Rebuild requested stock

`calculation` · trigger `called-by:MaterialRequest.on_submit` · applies to Material Request · confidence high

For rows with warehouse, optionally restricted by a nonempty name selection, deduplicate item and warehouse pairs. Skip nonstock items. Set bin `indented_qty` from submitted unstopped requests with stock above ordered, counting Purchase, Manufacture, Customer Provided, Material Transfer and Subcontracting positively and Material Issue negatively.

**Conditions**

- For rows with warehouse, optionally restricted by a nonempty name selection, deduplicate item and warehouse pairs.
- Skip nonstock items.

**Steps**

1. Skip nonstock items.
2. Set bin `indented_qty` from submitted unstopped requests with stock above ordered, counting Purchase, Manufacture, Customer Provided, Material Transfer and Subcontracting positively and Material Issue negatively.

**Edge cases**

- Skip nonstock items.

**Formula**

Sum signed differences of `stock_qty` and `ordered_qty` or zero without demand.

**Evidence** [material_request.py L590–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L590-L621) `MaterialRequest.update_requested_qty`; [stock_balance.py L155–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L155-L181) `<module>`

**Tests cited** `TestMaterialRequest.test_requested_qty_multi_uom`, `TestMaterialRequest.test_subcontracting_request_is_counted_in_indented_qty`

---

<a id="e-stk-plan-051"></a>

### E-STK-PLAN-051 · Rebuild plan progress

`state` · trigger `called-by:MaterialRequest.on_submit` · applies to Material Request · confidence high

Use only rows linked to both plan and detail. For distinct referenced details left join submitted request rows and persist summed stock with missing values zero divided by plan conversion factor or unity. Recompute and persist each distinct plan status ignoring permissions. The cancellation argument does not change this query.

**Conditions**

- Use only rows linked to both plan and detail.
- For distinct referenced details left join submitted request rows and persist summed stock with missing values zero divided by plan conversion factor or unity.

**Steps**

1. For distinct referenced details left join submitted request rows and persist summed stock with missing values zero divided by plan conversion factor or unity.
2. Recompute and persist each distinct plan status ignoring permissions.
3. The cancellation argument does not change this query.

**Evidence** [material_request.py L623–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L623-L629) `MaterialRequest.update_requested_qty_in_production_plan`; [material_request.py L632–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L632-L637) `update_production_plan_status`; [material_request.py L640–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L640-L656) `update_plan_item_requested_qty`

**Tests cited** `TestMaterialRequest.test_production_plan_requested_qty_follows_the_stock_qty`, `TestMaterialRequest.test_production_plan_requested_qty_is_rebuilt_from_submitted_requests`

---

<a id="e-stk-plan-052"></a>

### E-STK-PLAN-052 · Stopped source gate

`validation` · trigger `called-by:make_purchase_order` · applies to Material Request · confidence high

Read the request status by name before mapping. Only Stopped triggers this shared refusal.

**Conditions**

- Read the request status by name before mapping.
- Only Stopped triggers this shared refusal.

**Refused when**

- A stopped source reports that the request is stopped.

**Edge cases**

- Only Stopped triggers this shared refusal.

**Evidence** [material_request.py L663–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L663-L665) `validate_request_not_stopped`

**Tests cited** `TestMaterialRequest.test_mappers_skip_ordered_rows_and_stopped_requests`

---

<a id="e-stk-plan-053"></a>

### E-STK-PLAN-053 · Stock Entry event

`automation` · trigger `on_submit` · applies to Material Request, Stock Entry, Stock Entry · confidence high

On both Stock Entry submission and cancellation group rows with request references by request, retaining their detail names. Load each request, refresh completed amounts first and then bin demand for those rows. Other voucher types do nothing.

**Conditions**

- On both Stock Entry submission and cancellation group rows with request references by request, retaining their detail names.
- Load each request, refresh completed amounts first and then bin demand for those rows.

**Steps**

1. Load each request, refresh completed amounts first and then bin demand for those rows.
2. Other voucher types do nothing.

**Refused when**

- Stopped or cancelled requests block the event as inactive.

**Evidence** [material_request.py L707–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L707-L726) `update_completed_and_requested_qty`; [hooks.py L447–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L447-L450) `<module>`

**Tests cited** `TestMaterialRequest.test_completed_qty_for_transfer`, `TestMaterialRequest.test_completed_qty_for_issue`

---

<a id="e-stk-plan-054"></a>

### E-STK-PLAN-054 · Buying document finalization

`defaulting` · trigger `called-by:make_purchase_order` · applies to Material Request · confidence medium

Clear a past header schedule only for Purchase Order. Run the target's missing-value routine followed by tax and total computation.

**Conditions**

- Clear a past header schedule only for Purchase Order.

**Open questions**

- Which prices and tax rows are supplied by each external target controller?

**Evidence** [material_request.py L729–733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L729-L733) `set_missing_values`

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

### E-STK-PLAN-057 · Portal request list

`integration` · trigger `called-by:get_list_context` · applies to Material Request · confidence high

Extend contact list context with visible sidebar and search, hidden breadcrumbs, the request title and the standard included list template.

**Evidence** [material_request.py L788–802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L788-L802) `get_list_context`

---

<a id="e-stk-plan-058"></a>

### E-STK-PLAN-058 · Purchase mapping eligibility

`integration` · trigger `api:erpnext.stock.doctype.material_request.material_request.make_purchase_order` · applies to Material Request · confidence high

Reject stopped requests and require submitted Purchase or Subcontracting. Use supplied arguments or request flags if absent, decoding strings. Sum stock already mapped by request detail in the supplied target, including unsaved rows. Map only rows in any nonempty child selection where ordered or fallback received plus already mapped is below requested stock. Already mapped quantity affects selection but does not reduce the row formula.

**Conditions**

- Reject stopped requests and require submitted Purchase or Subcontracting.
- Use supplied arguments or request flags if absent, decoding strings.
- Map only rows in any nonempty child selection where ordered or fallback received plus already mapped is below requested stock.

**Steps**

1. Use supplied arguments or request flags if absent, decoding strings.
2. Sum stock already mapped by request detail in the supplied target, including unsaved rows.
3. Map only rows in any nonempty child selection where ordered or fallback received plus already mapped is below requested stock.
4. Already mapped quantity affects selection but does not reduce the row formula.

**Refused when**

- An invalid submission state or request type fails mapping.
- Stopped sources cannot be mapped.

**Evidence** [material_request.py L813–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L813-L852) `make_purchase_order`; [material_request.py L832–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L832-L836) `make_purchase_order.postprocess`; [material_request.py L838–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L838-L844) `make_purchase_order.update_requested_item`; [material_request.py L846–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L846-L852) `make_purchase_order.select_item`; [material_request.py L870–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L870-L893) `make_purchase_order`; [mapper.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/mapper.py#L8-L25) `<module>`

**Tests cited** `TestMaterialRequest.test_make_purchase_order`, `TestMaterialRequest.test_mappers_skip_ordered_rows_and_stopped_requests`

---

<a id="e-stk-plan-059"></a>

### E-STK-PLAN-059 · Purchase order fields

`integration` · trigger `api:erpnext.stock.doctype.material_request.material_request.make_purchase_order` · applies to Material Request · confidence high

Map request and detail, sales order and detail and composite asset links. Ordinary rows set both units from request unit. Subcontract rows map finished code and quantity but suppress direct item code, name, quantity and expense account. Apply optional requested quantities and service transformation, clearing both prices to null when both are falsy. Set subcontract flag and optional supplier, finalize buying totals, warn on missing services and disable reload after mapping.

**Conditions**

- Apply optional requested quantities and service transformation, clearing both prices to null when both are falsy.
- Set subcontract flag and optional supplier, finalize buying totals, warn on missing services and disable reload after mapping.

**Steps**

1. Ordinary rows set both units from request unit.
2. Subcontract rows map finished code and quantity but suppress direct item code, name, quantity and expense account.
3. Apply optional requested quantities and service transformation, clearing both prices to null when both are falsy.
4. Set subcontract flag and optional supplier, finalize buying totals, warn on missing services and disable reload after mapping.

**Evidence** [material_request.py L813–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L813-L844) `make_purchase_order`; [material_request.py L832–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L832-L836) `make_purchase_order.postprocess`; [material_request.py L838–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L838-L844) `make_purchase_order.update_requested_item`; [material_request.py L854–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L854-L899) `make_purchase_order`; [material_request.py L854–868](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L854-L868) `make_purchase_order.generate_field_map`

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

Resolve permitted supplier items first. Map rows where ordered is below transaction quantity, copying request links and unit to both units then applying purchase balance logic. Set supplier, clear past header date, retain only positive rows among supplier items and finalize totals. This path declares no submission, type or stop check.

**Conditions**

- Map rows where ordered is below transaction quantity, copying request links and unit to both units then applying purchase balance logic.
- Set supplier, clear past header date, retain only positive rows among supplier items and finalize totals.

**Steps**

1. Map rows where ordered is below transaction quantity, copying request links and unit to both units then applying purchase balance logic.
2. Set supplier, clear past header date, retain only positive rows among supplier items and finalize totals.
3. This path declares no submission, type or stop check.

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

Map submitted unstopped transfer, issue and customer provision rows with ordered below stock at ordered precision. Copy request and card detail links and unit into stock unit, omitting expense account. Use row warehouse as target for transfer and customer receipt or source for issue. Use row source for transfer and allow zero valuation for customer receipts.

**Conditions**

- Use row warehouse as target for transfer and customer receipt or source for issue.
- Use row source for transfer and allow zero valuation for customer receipts.

**Steps**

1. Copy request and card detail links and unit into stock unit, omitting expense account.
2. Use row warehouse as target for transfer and customer receipt or source for issue.
3. Use row source for transfer and allow zero valuation for customer receipts.

**Refused when**

- Other types, stopped or unsubmitted requests fail.

**Formula**

If stock exceeds ordered stock, divide their difference by the target factor. Otherwise use zero. Multiply that quantity by the original source factor for the transfer and replace the target factor with the source factor.

**Evidence** [material_request.py L1212–1237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1212-L1237) `make_stock_entry`; [material_request.py L1215–1237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1215-L1237) `make_stock_entry.update_item`; [material_request.py L1285–1319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1285-L1319) `make_stock_entry`

**Tests cited** `TestMaterialRequest.test_make_stock_entry`, `TestMaterialRequest.test_material_request_transfer_warehouses`, `TestMaterialRequest.test_material_request_transfer_inventory_dimensions`, `TestMaterialRequest.test_partial_make_stock_entry`, `TestMaterialRequest.test_make_stock_entry_for_material_issue`, `TestMaterialRequest.test_make_stock_entry_material_issue_warehouse_mapping`

---

<a id="e-stk-plan-070"></a>

### E-STK-PLAN-070 · Stock movement header

`defaulting` · trigger `api:erpnext.stock.doctype.material_request.material_request.make_stock_entry` · applies to Material Request · confidence high

Default purpose and warehouses from request, moving destination to source and clearing destination for issue. Either manufacturing link overrides purpose to manufacture transfer, then customer provision overrides to receipt. Refresh transfer and actual quantities, rates and amounts tolerating missing rates, copy purpose to entry type and load job data. A found card sets BOM, output and BOM mode. A found order overrides BOM and multilevel mode, sets BOM mode and zeros output only without card.

**Conditions**

- Default purpose and warehouses from request, moving destination to source and clearing destination for issue.
- A found order overrides BOM and multilevel mode, sets BOM mode and zeros output only without card.

**Steps**

1. Either manufacturing link overrides purpose to manufacture transfer, then customer provision overrides to receipt.
2. Refresh transfer and actual quantities, rates and amounts tolerating missing rates, copy purpose to entry type and load job data.
3. A found card sets BOM, output and BOM mode.
4. A found order overrides BOM and multilevel mode, sets BOM mode and zeros output only without card.

**Evidence** [material_request.py L1212–1213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1212-L1213) `make_stock_entry`; [material_request.py L1239–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1239-L1283) `make_stock_entry`; [material_request.py L1239–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1239-L1283) `make_stock_entry.set_missing_values`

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

For eligible demand create a work order with request and sales links, production item, pending quantity, description, unit, project, request company, row destination and schedule, request date as start and supplied company's default work in progress warehouse. Use item detail BOM, populate operations and materials and save bypassing validation and mandatory checks. Announce created links individually or collectively before checking accumulated failures, otherwise return names.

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

Start with the request stock entry mapping. Enable transit and overwrite the header destination and every target warehouse with the supplied transit warehouse.

**Evidence** [material_request.py L1445–1453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1445-L1453) `make_in_transit_stock_entry`

**Tests cited** `TestMaterialRequest.test_in_transit_make_stock_entry`

---

<a id="e-stk-plan-075"></a>

### E-STK-PLAN-075 · Submit and reverse pick progress

`state` · trigger `on_submit` · applies to Pick List · confidence high

Submit existing draft bundles then build legacy bundles on submission. Cancellation ignores links to bundles, reservations and delivery notes and cancels open reservations first. Both paths refresh list status, referenced quantities, bundle totals, sales picking status and work order picks in sequence. Cancellation then detaches bundles. Finally propagate picked stock to request rows via detail references with overflow enforcement disabled.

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

Only with stock reservation enabled, expose independent positive flags for Delivery rows linked to both sales order and detail. Unreserved means picked exceeds reserved and reserved means positive reserved stock. Both can apply.

**Conditions**

- Only with stock reservation enabled, expose independent positive flags for Delivery rows linked to both sales order and detail.

**Steps**

1. Unreserved means picked exceeds reserved and reserved means positive reserved stock.
2. Both can apply.

**Settings**

- Stock Settings `enable_stock_reservation` controls loading these flags.

**Edge cases**

- Only with stock reservation enabled, expose independent positive flags for Delivery rows linked to both sales order and detail.

**Evidence** [pick_list.py L111–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L111-L117) `PickList.onload`; [pick_list.py L1179–1189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1179-L1189) `PickList.has_unreserved_stock`; [pick_list.py L1191–1201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1191-L1201) `PickList.has_reserved_stock`

**Tests cited** `TestStockReservationEntry.test_stock_reservation_from_pick_list`

---

<a id="e-stk-plan-077"></a>

### E-STK-PLAN-077 · Refresh draft context

`defaulting` · trigger `onload` · applies to Pick List · confidence high

For a draft without an action attribute, refresh each location from item, unit, warehouse and company details. Discard the returned conversion factor to preserve the ordered value.

**Conditions**

- For a draft without an action attribute, refresh each location from item, unit, warehouse and company details.

**Evidence** [pick_list.py L119–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L119-L126) `PickList.onload`

**Tests cited** `TestPickList.test_draft_pick_list_loads_with_the_ordered_conversion_factor`

---

<a id="e-stk-plan-078"></a>

### E-STK-PLAN-078 · Validation order

`validation` · trigger `validate` · applies to Pick List · confidence high

Derive stock before enforcing whole transaction quantities and whole stock and picked quantities in their respective units. Check expired batches, manufacturing output, available stock, serial location and finally equality of linked Sales Order company.

**Conditions**

- Derive stock before enforcing whole transaction quantities and whole stock and picked quantities in their respective units.

**Refused when**

- Fractional values fail for whole units.
- Sales Order company mismatch fails the reference check.

**Evidence** [pick_list.py L128–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L128-L136) `PickList.validate`; [pick_list.py L288–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L288-L298) `PickList.validate_with_previous_doc`

**Tests cited** `TestPickList.test_whole_number_qty_must_not_be_fractional`

---

<a id="e-stk-plan-079"></a>

### E-STK-PLAN-079 · Stock derivation

`calculation` · trigger `validate` · applies to Pick List · confidence high

Run only in draft or submit action and ignore blank items. Set stock unit from Item and default transaction unit to it. Use unity for equal units, otherwise prefer the referenced Sales Order Item then request reference as fallback identifier for noncomponents, matching name, code and unit. Next use numeric Item conversion detail keyed by code and unit, retaining current factor if unmatched. For each coded row, write `stock_qty` as the product of numeric quantity and factor rounded at row stock precision.

**Conditions**

- Run only in draft or submit action and ignore blank items.
- Use unity for equal units, otherwise prefer the referenced Sales Order Item then request reference as fallback identifier for noncomponents, matching name, code and unit.
- Next use numeric Item conversion detail keyed by code and unit, retaining current factor if unmatched.

**Steps**

1. Set stock unit from Item and default transaction unit to it.
2. Use unity for equal units, otherwise prefer the referenced Sales Order Item then request reference as fallback identifier for noncomponents, matching name, code and unit.
3. Next use numeric Item conversion detail keyed by code and unit, retaining current factor if unmatched.

**Formula**

`stock_qty` equals numeric qty times numeric `conversion_factor` rounded to row stock precision.

**Evidence** [pick_list.py L138–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L138-L161) `PickList.set_stock_qty`; [pick_list.py L163–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L163-L181) `PickList.get_ordered_conversion_factors`; [pick_list.py L1456–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1456-L1467) `get_uom_conversion_factors`

**Tests cited** `TestPickList.test_row_stock_qty_is_derived_on_the_server`, `TestPickList.test_sales_order_pick_list_keeps_the_ordered_conversion_factor`, `TestPickList.test_submit_derives_stock_qty_from_unsaved_changes`

---

<a id="e-stk-plan-080"></a>

### E-STK-PLAN-080 · Save-time location checks

`validation` · trigger `before_save` · applies to Pick List · confidence high

Always refresh status before saving. Allocate locations only when manual picking is off. With remaining locations check linked cached order percentages before warehouse checks.

**Conditions**

- Always refresh status before saving. Allocate locations only when manual picking is off.
- With remaining locations check linked cached order percentages before warehouse checks.

**Refused when**

- Exactly 100 percent picked reports the row as already picked.

**Evidence** [pick_list.py L183–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L183-L190) `PickList.before_save`; [pick_list.py L300–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L300-L309) `PickList.validate_sales_order_percentage`

**Tests cited** `TestPickList.test_pick_list_validation`

---

<a id="e-stk-plan-081"></a>

### E-STK-PLAN-081 · Stock sufficiency

`validation` · trigger `validate` · applies to Pick List · confidence high

Use numeric picked quantity if nonzero, scanning or outside submitted state. Otherwise use required stock. Skip zero. For explicit batch compare only with available item batch stock in that warehouse, otherwise use numeric Bin actual stock defaulting to zero.

**Conditions**

- Use numeric picked quantity if nonzero, scanning or outside submitted state.
- Otherwise use required stock.
- Skip zero.
- For explicit batch compare only with available item batch stock in that warehouse, otherwise use numeric Bin actual stock defaulting to zero.

**Steps**

1. Otherwise use required stock.
2. Skip zero.
3. For explicit batch compare only with available item batch stock in that warehouse, otherwise use numeric Bin actual stock defaulting to zero.

**Refused when**

- A batch excess identifies row, stock, batch and warehouse and requests replenishment.
- A bin excess identifies requested and available quantities by row and warehouse.

**Edge cases**

- Otherwise use required stock.
- Skip zero.

**Evidence** [pick_list.py L192–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L192-L232) `PickList.validate_stock_qty`; [pick_list.py L234–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L234-L238) `PickList.get_qty_to_pick`

**Tests cited** `TestPickList.test_manual_rows_without_picked_qty_are_checked_on_submit`, `TestPickList.test_pick_list_validation_for_serial_no`, `TestPickList.test_pick_list_validation_for_batch_no`, `TestPickList.test_pick_list_validation_for_batch_no_and_serial_item`, `TestPickList.test_validate_picked_qty_with_manual_option`

---

<a id="e-stk-plan-082"></a>

### E-STK-PLAN-082 · Warehouse ownership

`validation` · trigger `before_save` · applies to Pick List · confidence high

Require a warehouse on each remaining location and compare its cached company against the list company.

**Conditions**

- Require a warehouse on each remaining location and compare its cached company against the list company.

**Refused when**

- Missing warehouse identifies the row.
- Wrong company reports both companies and requires a replacement warehouse.

**Evidence** [pick_list.py L240–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L240-L263) `PickList.validate_warehouses`

**Tests cited** `TestPickList.test_pick_list_warehouse_validation`

---

<a id="e-stk-plan-083"></a>

### E-STK-PLAN-083 · Serial membership

`validation` · trigger `validate` · applies to Pick List · confidence high

For each nonempty serial field split on commas or newlines and trim blanks. Compare the set with Serial No names found in the row warehouse without additional item or status filters.

**Conditions**

- For each nonempty serial field split on commas or newlines and trim blanks.
- Compare the set with Serial No names found in the row warehouse without additional item or status filters.

**Refused when**

- Missing names are listed against row and warehouse.

**Evidence** [pick_list.py L265–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L265-L286) `PickList.check_serial_no_status`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `<module>`

**Tests cited** `TestPickList.test_pick_list_validation_for_serial_no`

---

<a id="e-stk-plan-084"></a>

### E-STK-PLAN-084 · Reserved order barrier

`validation` · trigger `before_submit` · applies to Pick List · confidence high

Before checking quantities on Delivery, check each distinct linked order for any reservation detail, including component coverage. Other purposes skip this step.

**Conditions**

- Before checking quantities on Delivery, check each distinct linked order for any reservation detail, including component coverage.
- Other purposes skip this step.

**Refused when**

- Any reserved order requires release before picking.

**Evidence** [pick_list.py L311–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L311-L315) `PickList.before_submit`; [pick_list.py L353–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L353-L360) `PickList.validate_sales_order`; [pick_list.py L1204–1215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1204-L1215) `validate_no_reserved_stock`

**Tests cited** `TestPickList.test_picklist_reserved_qty_validation`, `TestStockReservationEntry.test_pick_list_is_blocked_for_reserved_bundle_components`

---

<a id="e-stk-plan-085"></a>

### E-STK-PLAN-085 · Scanning completeness

`validation` · trigger `before_submit` · applies to Pick List · confidence high

Scanning requires picked stock at least equal to row stock. Outside scanning replace falsy picked quantities with stock quantity, retaining partial entries.

**Conditions**

- Scanning requires picked stock at least equal to row stock.

**Refused when**

- A scan shortfall reports row and additional units required.

**Edge cases**

- Outside scanning replace falsy picked quantities with stock quantity, retaining partial entries.

**Evidence** [pick_list.py L362–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L362-L374) `PickList.validate_picked_items`

**Tests cited** `TestPickList.test_manual_rows_without_picked_qty_are_checked_on_submit`, `TestPickList.test_validate_picked_qty_with_manual_option`

---

<a id="e-stk-plan-086"></a>

### E-STK-PLAN-086 · Selected stock match

`validation` · trigger `before_submit` · applies to Pick List · confidence high

Fetch absolute totals for referenced bundles, skipping lookup if none. Use a truthy bundle total else parsed serial count. Compare only nonzero selections with picked stock at picked precision.

**Conditions**

- Fetch absolute totals for referenced bundles, skipping lookup if none.
- Compare only nonzero selections with picked stock at picked precision.

**Steps**

1. Use a truthy bundle total else parsed serial count.
2. Compare only nonzero selections with picked stock at picked precision.

**Refused when**

- A mismatch reports selected and picked totals and requests a matching selection.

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

- Skip without work order, otherwise lock it.

**Evidence** [pick_list.py L317–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L317-L351) `PickList.validate_pending_qty_in_work_order`; [pick_list.py L1226–1231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1226-L1231) `is_live_material_request`

**Tests cited** `TestMaterialRequest.test_mr_pick_list_qty_validation`

---

<a id="e-stk-plan-088"></a>

### E-STK-PLAN-088 · Batch expiry

`validation` · trigger `validate` · applies to Pick List · confidence high

Query only explicit batches where picked quantity is truthy or picking is manual. Ignore missing expiry and dates on or after today.

**Conditions**

- Query only explicit batches where picked quantity is truthy or picking is manual.
- Ignore missing expiry and dates on or after today.

**Refused when**

- List all earlier-expiring batches and require restocking.

**Evidence** [pick_list.py L415–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L415-L440) `PickList.validate_expired_batches`

**Tests cited** `TestPickList.test_manual_pick_of_an_expired_batch_is_refused_before_picked_qty_is_set`

---

<a id="e-stk-plan-089"></a>

### E-STK-PLAN-089 · Legacy bundle creation

`state` · trigger `on_submit` · applies to Pick List · confidence high

Submit referenced draft bundles first. Skip rows without serial or batch text. In legacy mode without a bundle create an outward bundle for list, row, company, item and warehouse using picked stock, parsed serials and any single batch assigned the full picked stock. Persist the resulting link.

**Conditions**

- Skip rows without serial or batch text.
- In legacy mode without a bundle create an outward bundle for list, row, company, item and warehouse using picked stock, parsed serials and any single batch assigned the full picked stock.

**Steps**

1. Skip rows without serial or batch text.
2. In legacy mode without a bundle create an outward bundle for list, row, company, item and warehouse using picked stock, parsed serials and any single batch assigned the full picked stock.
3. Persist the resulting link.

**Refused when**

- Text provided outside legacy mode requires enabling it.

**Edge cases**

- Skip rows without serial or batch text.

**Evidence** [pick_list.py L442–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L442-L470) `PickList.make_bundle_using_old_serial_batch_fields`; [pick_list.py L539–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L539-L544) `PickList.validate_serial_and_batch_bundle`

**Tests cited** `TestPickList.test_short_picked_batch_row_bundle_holds_the_picked_qty`

---

<a id="e-stk-plan-090"></a>

### E-STK-PLAN-090 · Freeze reserved lists

`validation` · trigger `on_update_after_submit` · applies to Pick List · confidence high

A Delivery row with both order links and positive reserved stock prevents post-submit changes. Other lists pass this gate.

**Conditions**

- Release existing reservations before editing.

**Refused when**

- Release existing reservations before editing.

**Evidence** [pick_list.py L472–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L472-L477) `PickList.on_update_after_submit`; [pick_list.py L1191–1201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1191-L1201) `PickList.has_reserved_stock`

---

<a id="e-stk-plan-091"></a>

### E-STK-PLAN-091 · Release and detach

`state` · trigger `on_cancel` · applies to Pick List · confidence high

Cancel reservations by originating Pick List type and name silently. For each linked submitted bundle mark cancelled and blank its voucher number, then cancel it and persist a null row link. Leave other bundle states untouched.

**Conditions**

- For each linked submitted bundle mark cancelled and blank its voucher number, then cancel it and persist a null row link.

**Steps**

1. For each linked submitted bundle mark cancelled and blank its voucher number, then cancel it and persist a null row link.
2. Leave other bundle states untouched.

**Edge cases**

- Leave other bundle states untouched.

**Evidence** [pick_list.py L495–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L495-L502) `PickList.cancel_open_stock_reservation_entries`; [pick_list.py L504–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L504-L518) `PickList.delink_serial_and_batch_bundle`

**Tests cited** `TestPickList.test_cancelling_a_pick_list_cancels_its_open_reservations`

---

<a id="e-stk-plan-092"></a>

### E-STK-PLAN-092 · Connect bundles

`integration` · trigger `on_update` · applies to Pick List · confidence high

When locations exist load each referenced bundle and apply its serial and batch values routine with the list and row. Skip rows without links.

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

Persist an explicit truthy status or derive one, ignoring the modification argument. Cancellation wins, then Delivery maps full delivery to Completed and partial to Partly Delivered. For other purposes require nonzero total picked and positive total transferred, returning Completed only when every row transferred at least its pick and Partially Transferred otherwise. Without progress use Open for submitted lists and Draft otherwise.

**Conditions**

- For other purposes require nonzero total picked and positive total transferred, returning Completed only when every row transferred at least its pick and Partially Transferred otherwise.
- Without progress use Open for submitted lists and Draft otherwise.

**Steps**

1. Cancellation wins, then Delivery maps full delivery to Completed and partial to Partly Delivered.
2. For other purposes require nonzero total picked and positive total transferred, returning Completed only when every row transferred at least its pick and Partially Transferred otherwise.
3. Without progress use Open for submitted lists and Draft otherwise.

**Edge cases**

- Without progress use Open for submitted lists and Draft otherwise.

**Evidence** [pick_list.py L546–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L546-L551) `PickList.update_status`; [pick_list.py L562–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L562-L582) `PickList.get_transfer_status`; [pick_list.py L584–585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L584-L585) `PickList.is_fully_transferred`; [pick_list.py L587–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L587-L588) `PickList.is_partially_transferred`; [status_updater.py L184–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L184-L195) `<module>`; [status_updater.py L260–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L278) `<module>`

**Tests cited** `TestPickList.test_over_transferred_row_keeps_pick_list_open_for_pending_rows`, `TestPickList.test_pick_list_status`, `TestPickList.test_pick_list_partial_transfer_status`

---

<a id="e-stk-plan-095"></a>

### E-STK-PLAN-095 · Movement existence

`state` · trigger `called-by:PickList.stock_entry_exists` · applies to Pick List · confidence high

Only submitted nondelivery lists check for any Stock Entry linked by pick list name. Even drafts and cancelled entries qualify because no status filter is used.

**Conditions**

- Only submitted nondelivery lists check for any Stock Entry linked by pick list name.

**Edge cases**

- Only submitted nondelivery lists check for any Stock Entry linked by pick list name.
- Even drafts and cancelled entries qualify because no status filter is used.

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

On POST require list write access. Group locations with warehouse and both sales links by order. Send item, warehouse, originating list and row, selected bundle and picked less already reserved to each order's reservation routine, preferring packed detail over sales detail and forwarding notification choice defaulting true. No positive filter is applied here.

**Conditions**

- On POST require list write access.

**Steps**

1. Group locations with warehouse and both sales links by order.
2. Send item, warehouse, originating list and row, selected bundle and picked less already reserved to each order's reservation routine, preferring packed detail over sales detail and forwarding notification choice defaulting true.
3. No positive filter is applied here.

**Refused when**

- Missing write permission denies reservation.

**Edge cases**

- No positive filter is applied here.

**Formula**

`qty_to_reserve` equals `picked_qty` less `stock_reserved_qty`.

**Evidence** [pick_list.py L644–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L644-L673) `PickList.create_stock_reservation_entries`

**Tests cited** `TestStockReservationEntry.test_item_picked_from_two_warehouses_is_reserved`, `TestStockReservationEntry.test_stock_reservation_from_pick_list`, `TestStockReservationEntry.test_stock_reservation_from_pick_list_for_product_bundle`, `TestStockReservationEntry.test_bundle_component_picked_from_two_warehouses_is_reserved`

---

<a id="e-stk-plan-099"></a>

### E-STK-PLAN-099 · Unreserve list

`permission` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.PickList.cancel_stock_reservation_entries` · applies to Pick List · confidence high

On POST require list write access and request cancellation by originating list type and name, forwarding notification preference defaulting true.

**Conditions**

- On POST require list write access and request cancellation by originating list type and name, forwarding notification preference defaulting true.

**Refused when**

- Missing write access denies release.

**Evidence** [pick_list.py L676–686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L676-L686) `PickList.cancel_stock_reservation_entries`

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

On POST require write access if a named list actually exists. Check output and aggregate demand and holds. Include parent warehouse and descendants or for work orders use a company root group without parent and descendants. Index work order sources by item, last result winning. Exclude company transit warehouses and any linked work in progress warehouse.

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

Capture current rows and own vouchers consisting of linked sales orders and work order. Remove only rows whose picked quantity is falsy, retaining even a negative pick. Prefer row warehouse outside work orders, otherwise prepend the order item source and descendants to the shared search scope with deduplication. Fetch locations once per item using aggregate demand, holds, rejection preference and exclusions, keeping all candidates for whole units. Consume that shared list across rows.

**Conditions**

- Remove only rows whose picked quantity is falsy, retaining even a negative pick.
- Prefer row warehouse outside work orders, otherwise prepend the order item source and descendants to the shared search scope with deduplication.
- Fetch locations once per item using aggregate demand, holds, rejection preference and exclusions, keeping all candidates for whole units.

**Steps**

1. Remove only rows whose picked quantity is falsy, retaining even a negative pick.
2. Prefer row warehouse outside work orders, otherwise prepend the order item source and descendants to the shared search scope with deduplication.
3. Fetch locations once per item using aggregate demand, holds, rejection preference and exclusions, keeping all candidates for whole units.
4. Consume that shared list across rows.

**Evidence** [pick_list.py L745–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L745-L787) `PickList.set_item_locations`; [pick_list.py L932–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L932-L938) `PickList.get_own_vouchers`

**Tests cited** `TestPickList.test_delivery_pick_prefers_the_order_warehouse_and_skips_transit`, `TestPickList.test_work_order_pick_uses_serials_reserved_for_it`, `TestPickList.test_rows_of_the_same_serialized_item_get_different_serial_nos`, `TestPickList.test_pick_counts_serial_nos_reserved_by_other_pick_list_once`

---

<a id="e-stk-plan-103"></a>

### E-STK-PLAN-103 · Merge location results

`state` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.PickList.set_item_locations` · applies to Pick List · confidence high

Clear each source row's name and index, copy its fields and overlay the assigned location data. Combine by item, warehouse, unit, batch, serial text, sales detail or fallback request detail and packed reference, adding quantity and stock. Cap picked at stock and append consecutively after retained rows. If submitted output is empty attempt to reappend captured rows with stock and picked zero and warn to replenish or cancel. Save only on request.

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

- If submitted output is empty attempt to reappend captured rows with stock and picked zero and warn to replenish or cancel.

**Porting notes**

- The captured list may alias the collection modified by removal.

**Evidence** [pick_list.py L789–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L789-L839) `PickList.set_item_locations`

**Tests cited** `TestPickList.test_pick_list_splits_row_according_to_warehouse_availability`, `TestPickList.test_pick_list_for_items_with_multiple_UOM`

---

<a id="e-stk-plan-104"></a>

### E-STK-PLAN-104 · Group outstanding requirements

`calculation` · trigger `called-by:PickList.set_item_locations` · applies to Pick List · confidence high

Skip picked rows and nonstock items without an enabled Product Bundle. Clear index and name and group in encounter order by item, unit, warehouse, batch, sales or fallback request detail and packed reference. Keep first row and add subsequent raw quantities and individually precision-rounded stock. Also total individually rounded stock per item.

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

Item demand equals sum of `stock_qty` rounded per row.

**Evidence** [pick_list.py L854–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L854-L885) `PickList.aggregate_item_qty`

**Tests cited** `TestPickList.test_pick_list_for_items_with_multiple_UOM`, `TestPickList.test_bundle_with_repeated_component_is_picked_per_packed_row`

---

<a id="e-stk-plan-105"></a>

### E-STK-PLAN-105 · Manufacturing output

`validation` · trigger `validate` · applies to Pick List · confidence high

For Material Transfer for Manufacture reject absent or exactly zero output. A negative value is outside this particular condition.

**Conditions**

- For Material Transfer for Manufacture reject absent or exactly zero output.

**Refused when**

- Missing or zero `for_qty` prompts for positive finished quantity.

**Edge cases**

- A negative value is outside this particular condition.

**Evidence** [pick_list.py L887–891](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L887-L891) `PickList.validate_for_qty`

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

- Only with `group_same_items` combine by item, warehouse, unit and batch with blank fallback.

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

**Formula**

Required stock equals sum of individually rounded products of count and occurrence requirement.

**Evidence** [pick_list.py L1270–1281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1270-L1281) `get_whole_bundle_count`; [pick_list.py L1284–1285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1284-L1285) `get_packed_bundle_qty`

**Tests cited** `TestPickList.test_bundle_picked_qty_counts_component_qty_a_delivery_packs`, `TestPickList.test_no_delivery_note_when_less_than_one_bundle_is_picked`

---

<a id="e-stk-plan-109"></a>

### E-STK-PLAN-109 · Bundle bottleneck

`calculation` · trigger `called-by:PickList.on_submit` · applies to Pick List · confidence high

Pool picked quantities by component code across packed rows of each order detail and write the minimum whole bundle fit to its Sales Order Item, defaulting to zero. For list-only counts pool matching locations instead, subtracting delivered stock only in pending mode.

**Conditions**

- For list-only counts pool matching locations instead, subtracting delivered stock only in pending mode.

**Formula**

Bundle quantity equals minimum supported count across stock component codes.

**Evidence** [pick_list.py L914–930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L914-L930) `PickList.update_bundle_picked_qty`; [pick_list.py L1098–1110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1098-L1110) `PickList._compute_picked_qty_for_bundle`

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

**Formula**

`per_delivered` equals capped fraction times 100.

**Evidence** [pick_list.py L1167–1177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1167-L1177) `PickList._set_delivery_status_from_items`; [status_updater.py L11–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L11-L12) `<module>`; [status_updater.py L729–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L729-L767) `<module>`

**Tests cited** `TestPickList.test_delivery_note_and_sales_invoice_both_count_as_delivered`, `TestPickList.test_pick_list_status`

---

<a id="e-stk-plan-112"></a>

### E-STK-PLAN-112 · Linked movement refresh

`state` · trigger `called-by:SellingController.update_pick_list_status` · applies to Pick List · confidence high

For a provided list name reload the list and recalculate component deliveries, run status update and refresh work order picking in sequence. Blank references do nothing.

**Conditions**

- For a provided list name reload the list and recalculate component deliveries, run status update and refresh work order picking in sequence.

**Evidence** [pick_list.py L1218–1223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1218-L1223) `update_pick_list_status`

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

Lock matching item rows ordered by parent creation then index. Exclude current named list, completed or cancelled parents, cancelled details and rows lacking positive stock or pick. Exclude closed or fully delivered sales rows and stopped or fully ordered request rows using database rounding at ordered precision for requests. Submitted positive picks hold positive picked less delivered and transferred, floored at zero. Others hold stock quantity. After capping retain nonzero or reduced rows.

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

Use required stock, substituting transaction quantity for submitted zero-stock rows. While positive at quantity precision pop locations in order and divide lesser of demand and supply by factor or unity. For whole units floor and recompute stock with row factor, discarding zero fits. Emit warehouse, batch, legacy mode and newline serial prefix of integer stock length. Subtract stock and prepend any unused location remainder with consumed serials removed, updating shared availability.

**Conditions**

- Use required stock, substituting transaction quantity for submitted zero-stock rows.
- While positive at quantity precision pop locations in order and divide lesser of demand and supply by factor or unity.
- For whole units floor and recompute stock with row factor, discarding zero fits.

**Steps**

1. While positive at quantity precision pop locations in order and divide lesser of demand and supply by factor or unity.
2. For whole units floor and recompute stock with row factor, discarding zero fits.
3. Emit warehouse, batch, legacy mode and newline serial prefix of integer stock length.
4. Subtract stock and prepend any unused location remainder with consumed serials removed, updating shared availability.

**Formula**

Remaining equals initial demand less allocated stock.

**Evidence** [pick_list.py L1288–1340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1288-L1340) `get_items_with_location_and_quantity`

**Tests cited** `TestPickList.test_get_items_with_location_trims_allocated_serial_nos`, `TestPickList.test_whole_number_uom_moves_past_a_location_too_small_for_one_unit`, `TestPickList.test_rows_of_the_same_serialized_item_get_the_oldest_serial_nos_in_a_fractional_uom`

---

<a id="e-stk-plan-119"></a>

### E-STK-PLAN-119 · Availability pipeline

`automation` · trigger `called-by:PickList.set_item_locations` · applies to Pick List · confidence high

Choose both-tracked, serial, batch or ordinary lookup by cached flags. Remove excluded warehouses, consume holds then remove other vouchers' reserved serials only for serial items. Prioritize all remaining locations when requested or trim to demand. Unless validation is ignored check shortages.

**Conditions**

- Remove excluded warehouses, consume holds then remove other vouchers' reserved serials only for serial items.
- Prioritize all remaining locations when requested or trim to demand.
- Unless validation is ignored check shortages.

**Steps**

1. Remove excluded warehouses, consume holds then remove other vouchers' reserved serials only for serial items.
2. Prioritize all remaining locations when requested or trim to demand.
3. Unless validation is ignored check shortages.

**Edge cases**

- Unless validation is ignored check shortages.

**Evidence** [pick_list.py L1470–1536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1470-L1536) `get_available_item_locations`

**Tests cited** `TestPickList.test_pick_list_picks_warehouse_for_each_item`, `TestPickList.test_pick_list_splits_row_according_to_warehouse_availability`, `TestPickList.test_pick_list_for_batched_and_serialised_item`, `TestPickList.test_pick_counts_serial_nos_reserved_by_other_pick_list_once`

---

<a id="e-stk-plan-120"></a>

### E-STK-PLAN-120 · Prioritize warehouses

`calculation` · trigger `called-by:get_available_item_locations` · applies to Pick List · confidence high

Stable-partition priority members ahead of others regardless of priority list order. In trimming mode subtract each insufficient location from demand and truncate the first sufficient location to remaining demand, dropping later entries.

**Conditions**

- Without priority warehouses, keep the original order.
- The trimming pass ends at the first location sufficient for the remaining demand.

**Formula**

Remaining demand decreases by each included location quantity.

**Evidence** [pick_list.py L1539–1545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1539-L1545) `prioritize_locations`; [pick_list.py L1548–1560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1548-L1560) `get_locations_based_on_required_qty`

**Tests cited** `TestPickList.test_delivery_pick_prefers_the_order_warehouse_and_skips_transit`

---
