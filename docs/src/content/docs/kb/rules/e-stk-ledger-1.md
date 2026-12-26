---
title: "E-STK-LEDGER: rules 001 to 120"
description: "Rule catalogue for Stock ledger, valuation, bins, reposting and stock closing, part 1 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 5 for [Stock ledger, valuation, bins, reposting and stock closing](/kb/inventory/e-stk-ledger/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-ledger-001"></a>

### E-STK-LEDGER-001 · Install roles and groups

`defaulting` · trigger `called-by:install_docs` · applies to Role, Item Group · confidence high

The stock installation list defines Stock Manager, Item Manager, Stock User and Quality Manager. It places a leaf named Default under the group All Item Groups.

**Evidence** [__init__.py L4–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L4-L16) `<module>`

---

<a id="e-stk-ledger-002"></a>

### E-STK-LEDGER-002 · Resolve warehouse map

`integration` · trigger `called-by:get_warehouse_account_map` · applies to Stock Ledger Entry · confidence high

When the company map or its container is empty, or during tests, scan warehouses in ascending left then right tree order, restricting by company if supplied. Prefetch stock accounts per company with missing assignments. Resolve missing accounts without raising, omit unresolved warehouses and add cached account currency to each retained record. Store and return a company submap for scoped calls or replace the entire flag with a flat map for unscoped calls. An unscoped call always rebuilds. Each retained record includes name, resolved account, parent, company, group flag and currency. Rules [E-STK-LEDGER-003](/kb/rules/e-stk-ledger-1/#e-stk-ledger-003) and [E-STK-LEDGER-004](/kb/rules/e-stk-ledger-1/#e-stk-ledger-004) specify the account search.

**Conditions**

- A populated company map is reused outside tests.

**Porting notes**

- The two call shapes share the same request flag.

**Evidence** [__init__.py L19–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L19-L64) `get_warehouse_account_map`; [__init__.py L111–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L111-L114) `get_company_stock_accounts`

---

<a id="e-stk-ledger-003"></a>

### E-STK-LEDGER-003 · Inherit a warehouse account

`defaulting` · trigger `called-by:get_warehouse_account` · applies to Stock Ledger Entry · confidence high

Use the warehouse account directly when present. For a blank account with a parent and a nonempty supplied map, look only at the immediate parent in that map. Without a populated map, select the nonempty account of the same-company enclosing tree node with greatest left boundary.

**Conditions**

- Inheritance requires a parent and no own account.

**Evidence** [__init__.py L67–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L87) `get_warehouse_account`

---

<a id="e-stk-ledger-004"></a>

### E-STK-LEDGER-004 · Resolve the final inventory account

`validation` · trigger `called-by:get_warehouse_account` · applies to Stock Ledger Entry · confidence high

If the account is still missing and a company exists, try its cached default, then use a supplied list or fetch non-group Stock accounts for that company. Use a stock account only if the list contains exactly one. An unresolved group, companyless warehouse or nonraising request can return empty.

**Conditions**

- The fallback requires a company and an unresolved account.

**Settings**

- Company `default_inventory_account` takes priority over unique account inference.

**Refused when**

- When `raise_error` is enabled by default and a company leaf still lacks an account, require a warehouse or company inventory assignment.

**Evidence** [__init__.py L88–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L88-L104) `get_warehouse_account`; [__init__.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L107-L108) `get_company_default_inventory_account`; [__init__.py L111–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L111-L114) `get_company_stock_accounts`

---

<a id="e-stk-ledger-005"></a>

### E-STK-LEDGER-005 · Recalculate from saved data

`permission` · trigger `api:erpnext.stock.doctype.bin.bin.Bin.recalculate_values` · applies to Bin · confidence high

The POST method requires write access to Repost Item Valuation. Reload the saved bin before deriving ledger, pending, reserved and projected figures. Send the rate, value and projection inputs as floats to the column updater, ignoring submitted edits to other fields. The updater writes the modification time and projection atomically and clears the bin cache.

**Conditions**

- The caller must pass the write permission check.

**Steps**

1. Check the caller’s permission to write repost requests and reload the bin from storage.
2. Recompute the pair’s movement balances and commitments using the saved identity.
3. Pass only floating valuation and projection inputs to the database updater.

**Refused when**

- Without write access the permission check stops recalculation.

**Evidence** [bin.py L52–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L52-L61) `Bin.recalculate_values`; [bin.py L51–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L51-L51) `<module>`; [bin.py L12–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L12-L19) `<module>`; [bin.py L241–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L241-L249) `update_bin_columns`; [bin.py L252–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L252-L263) `get_projected_qty_term`; [bin.py L253–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L253-L254) `get_projected_qty_term.qty`

**Tests cited** `TestBin.test_stock_manager_can_recalculate_values`, `TestBin.test_recalculate_values_ignores_client_supplied_fields`

---

<a id="e-stk-ledger-006"></a>

### E-STK-LEDGER-006 · Latest bin amounts

`defaulting` · trigger `called-by:get_last_sle_values` · applies to Bin · confidence high

For the item and warehouse, exclude cancelled rows and take the first entry in descending posting timestamp then creation order. Return its balance quantity, valuation rate and stock value. If absent, return zero for all three.

**Conditions**

- Only rows with `is_cancelled` equal to zero qualify.

**Evidence** [bin.py L322–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L322-L338) `get_last_sle_values`

**Tests cited** `TestBin.test_recalculate_values_without_sle`, `TestBin.test_cancelling_last_entry_resets_bin`, `TestBin.test_deleting_last_voucher_resets_bin`

---

<a id="e-stk-ledger-007"></a>

### E-STK-LEDGER-007 · Restore bin valuation

`calculation` · trigger `called-by:Bin.set_stock_values_from_ledger` · applies to Bin · confidence high

The bin refresh takes quantity, rate and value from the latest noncancelled movement for this item and warehouse. With Standard Cost the bin keeps that recorded rate but recalculates stock value using the latest submitted item cost for the company effective by today, breaking ties by newest creation. Other methods keep the recorded value. With no history all three ledger inputs are zero. A missing standard rate also multiplies as zero.

**Conditions**

- The override requires Standard Cost.

**Formula**

Standard value = `actual_qty` × standard rate.

**Evidence** [bin.py L63–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L63-L76) `Bin.set_stock_values_from_ledger`; [bin.py L322–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L322-L338) `get_last_sle_values`; [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`

**Tests cited** `TestBin.test_recalculate_values_without_sle`

---

<a id="e-stk-ledger-008"></a>

### E-STK-LEDGER-008 · Reload commitments

`state` · trigger `called-by:Bin.set_pending_and_reserved_qty` · applies to Bin · confidence high

For the bin’s item and warehouse, replace planned, requested, ordered and sales-reserved units with balances from the respective source documents. Obtain production reservations from work orders. Recompute subcontract and production plan commitments with individual writes disabled and defer the plan’s projection refresh. Rules [E-STK-LEDGER-020](/kb/rules/e-stk-ledger-1/#e-stk-ledger-020) through [E-STK-LEDGER-025](/kb/rules/e-stk-ledger-1/#e-stk-ledger-025) give the order calculations. Apply [E-STK-LEDGER-391](/kb/rules/e-stk-ledger-4/#e-stk-ledger-391) for production, [E-STK-LEDGER-012](/kb/rules/e-stk-ledger-1/#e-stk-ledger-012) with Subcontracting Order for supplied materials and [E-STK-LEDGER-010](/kb/rules/e-stk-ledger-1/#e-stk-ledger-010) with [E-STK-LEDGER-392](/kb/rules/e-stk-ledger-4/#e-stk-ledger-392) for plans.

**Evidence** [bin.py L78–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L78-L93) `Bin.set_pending_and_reserved_qty`

---

<a id="e-stk-ledger-009"></a>

### E-STK-LEDGER-009 · Project availability before save

`calculation` · trigger `before_save` · applies to Bin · confidence high

For a new bin or missing unit, copy the cached item stock unit. Always recompute projected quantity with floating inputs. Explicit stock reservations are separate from this formula.

**Conditions**

- The unit changes only on local creation or when empty.

**Formula**

`projected_qty` = `actual_qty` + `ordered_qty` + `indented_qty` + `planned_qty` − `reserved_qty` − `reserved_qty_for_production` − `reserved_qty_for_sub_contract` − `reserved_qty_for_production_plan`.

**Evidence** [bin.py L95–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L95-L98) `Bin.before_save`; [bin.py L100–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L100-L110) `Bin.set_projected_qty`

**Tests cited** `TestBin.test_repost_recomputes_projected_qty`

---

<a id="e-stk-ledger-010"></a>

### E-STK-LEDGER-010 · Refresh production plan demand

`state` · trigger `called-by:Bin.update_reserved_qty_for_production_plan` · applies to Bin · confidence high

Read the plan reservation for this pair, including subassemblies. If it is absent and the stored quantity is already falsy, do nothing. Otherwise assign its float value and persist it when `update_qty` is enabled. Independently recompute and persist projection unless `skip_project_qty_update` is set. Both writes update modification time.

**Conditions**

- If the provider returns null and the stored plan quantity is falsy, leave the bin untouched.
- The quantity write defaults on and requires `update_qty`. The projection refresh defaults on and requires `skip_project_qty_update` to be off.

**Steps**

1. Read plan demand including subassemblies. Stop only if the result is null and the stored quantity is falsy.
2. Assign the new quantity and write it when requested.
3. Unless projection refresh was suppressed, recalculate and save the projection.

**Porting notes**

- The old subassembly method forwards here.

**Evidence** [bin.py L112–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L112-L137) `Bin.update_reserved_qty_for_production_plan`; [bin.py L145–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L145-L146) `Bin.update_reserved_qty_for_for_sub_assembly`; [bin.py L139–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L139-L144) `<module>`; [production_plan.py L2992–3004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2992-L3004) `get_reserved_qty_for_production_plan`; [production_plan.py L3022–3025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3022-L3025) `_get_plan_reservations`; [production_plan.py L3045–3063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3045-L3063) `_get_sub_assembly_plan_query`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-011"></a>

### E-STK-LEDGER-011 · Refresh manufacturing demand

`state` · trigger `called-by:Bin.update_reserved_qty_for_production` · applies to Bin · confidence high

Write the work order reservation as a float, then refresh plan reservations with the projection update suppressed. Recompute and persist the projection once, updating modification time.

**Steps**

1. Persist the work order reservation.
2. Refresh production plan demand without recomputing projected units.
3. Write projected units once using the resulting commitments.

**Evidence** [bin.py L148–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L148-L162) `Bin.update_reserved_qty_for_production`

---

<a id="e-stk-ledger-012"></a>

### E-STK-LEDGER-012 · Reserve subcontract components

`calculation` · trigger `called-by:Bin.update_reserved_qty_for_sub_contracting` · applies to Bin · confidence high

Match raw material and reserve warehouse on supplied rows of submitted orders below 100 percent received that are not Closed. Use Subcontracting Order by default. For Purchase Order use its supplied rows and require the old subcontract flow. Group by order before flooring shortfalls, treating null quantities as zero. Assign the total and, unless `update_qty` is disabled, write it and the refreshed projection with modification times.

**Conditions**

- The supplied component and reserve warehouse match the bin.
- The parent is submitted, below 100 percent received and outside Closed.
- A Purchase Order must use the old subcontract flow. Otherwise the default source is Subcontracting Order.
- Writing quantities and projection requires `update_qty`.

**Steps**

1. Match the component, warehouse, parent status and order flow.
2. Total required and supplied units within each order before discarding negative shortfalls.
3. Combine the remaining shortfalls and update the bin and projection when requested.

**Formula**

Reservation = sum over orders of max(sum(`required_qty`) − sum(`total_supplied_qty`), 0).

**Evidence** [bin.py L164–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L164-L205) `Bin.update_reserved_qty_for_sub_contracting`

---

<a id="e-stk-ledger-013"></a>

### E-STK-LEDGER-013 · Synchronize explicit reservations

`state` · trigger `called-by:Bin.update_reserved_stock` · applies to Bin · confidence high

When reservation entries change, obtain the reservation provider’s item and warehouse total. Write its float value to `reserved_stock` with a modification timestamp and leave the projection untouched. Use the first grouped floating sum of reserved units less deliveries, transfers and consumption from submitted entries with deliveries below reservations, defaulting to zero.

**Evidence** [bin.py L207–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L207-L216) `Bin.update_reserved_stock`; [stock_reservation_entry.py L1008–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1008-L1028) `get_sre_reserved_qty_for_item_and_warehouse`

---

<a id="e-stk-ledger-014"></a>

### E-STK-LEDGER-014 · Enforce a unique pair

`data-model` · trigger `on_doctype_update` · applies to Bin · confidence high

Schema update adds a unique constraint on the combination of item and warehouse in Bin. Duplicate pairs cannot coexist.

**Evidence** [bin.py L219–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L219-L220) `on_doctype_update`

**Tests cited** `TestBin.test_concurrent_inserts`, `TestBin.test_index_exists`

---

<a id="e-stk-ledger-015"></a>

### E-STK-LEDGER-015 · Project from current columns

`calculation` · trigger `called-by:update_bin_columns` · applies to Bin · confidence high

Update the named bin and modification time in one database statement. For each projection term use the supplied float if present and otherwise the current database column with null treated as zero. Clear the document cache afterwards.

**Steps**

1. Build the projection using the incoming amounts for changed columns and stored amounts for the rest.
2. Write the changes, projection and timestamp together for the named bin.
3. Invalidate its document cache after the database update.

**Porting notes**

- Using current columns preserves concurrent changes to omitted quantities.

**Formula**

Projection = `actual_qty` + `ordered_qty` + `indented_qty` + `planned_qty` − `reserved_qty` − `reserved_qty_for_production` − `reserved_qty_for_sub_contract` − `reserved_qty_for_production_plan`.

**Evidence** [bin.py L241–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L241-L249) `update_bin_columns`; [bin.py L252–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L252-L263) `get_projected_qty_term`; [bin.py L253–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L253-L254) `get_projected_qty_term.qty`; [bin.py L12–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L12-L18) `<module>`

**Tests cited** `TestBin.test_update_bin_qty_keeps_stock_movement_after_read`, `TestBin.test_bin_column_update_clears_cached_bin`

---

<a id="e-stk-ledger-016"></a>

### E-STK-LEDGER-016 · Apply bin deltas

`calculation` · trigger `called-by:update_qty` · applies to Bin · confidence high

Start from the bin’s actual quantity or zero. Replace it from the latest ledger balance on cancellation or when future entries exist. Add floating deltas to ordered, reserved, requested and planned quantities while retaining manufacturing and subcontract deductions. Prepare the new quantities and projection for persistence. A refreshed balance comes from the first active pair row by descending posting instant then descending creation, or zero. Missing deltas count as zero. See [E-STK-LEDGER-417](/kb/rules/e-stk-ledger-4/#e-stk-ledger-417) for future detection.

**Conditions**

- A future entry or `is_cancelled` forces the balance lookup.

**Steps**

1. Choose the balance already maintained by the current voucher or refresh from ledger history for cancellation and backdating.
2. Add the supplied commitment changes to their previous amounts.
3. Recalculate projected stock with the existing production, subcontract and plan deductions.

**Formula**

Projection = `actual_qty` + `ordered_qty` + `indented_qty` + `planned_qty` − `reserved_qty` − `reserved_qty_for_production` − `reserved_qty_for_sub_contract` − `reserved_qty_for_production_plan`.

**Evidence** [bin.py L266–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L266-L302) `update_qty`; [bin.py L223–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L223-L238) `get_bin_details`; [bin.py L318–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L318-L319) `get_actual_qty`; [bin.py L322–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L322-L338) `get_last_sle_values`

**Tests cited** `TestBin.test_cancelling_last_entry_resets_bin`, `TestBin.test_cancelling_transfer_restores_bin_stock_value`

---

<a id="e-stk-ledger-017"></a>

### E-STK-LEDGER-017 · Write incremental bin balances

`state` · trigger `called-by:update_qty` · applies to Bin · confidence high

For Standard Cost add a stock value calculated at the company standard rate to the pending bin changes. Other methods leave value out. Write the changes to the named bin with modification time. Use the latest submitted cost effective through today for that item and company, newest creation first on ties. A missing cost yields zero value.

**Conditions**

- Only Standard Cost computes a replacement value.

**Formula**

`stock_value` = `actual_qty` × standard rate.

**Evidence** [bin.py L304–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L304-L315) `update_qty`; [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`

---

<a id="e-stk-ledger-018"></a>

### E-STK-LEDGER-018 · Rebuild every pair

`automation` · trigger `called-by:repost` · applies to Bin · confidence high

Enable automatic commits for large write counts. If requested, save and temporarily enable negative stock globally. Process each distinct item and warehouse from the union of bins and ledger rows, passing all options through. Commit each success outside tests, roll back each exception and continue. Restore the changed setting and disable automatic commits at the end.

**Conditions**

- The options default off. Only the requested global override changes the negative stock setting.
- The routine commits successful pairs outside tests and rolls back the failed pair after an exception.

**Steps**

1. Enable automatic commits and save the old negative-stock choice if an override was requested.
2. Visit each distinct pair and pass the selected scope and pricing controls to the rebuild.
3. Roll back an exception for that pair and continue with the next pair. Commit a successful pair outside tests.
4. Restore the setting if overridden and disable automatic commits.

**Settings**

- Stock Settings `allow_negative_stock` is changed only for the requested override.

**Porting notes**

- This changes shared configuration and restoration is outside a finally block.

**Evidence** [stock_balance.py L13–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L13-L42) `repost`

---

<a id="e-stk-ledger-019"></a>

### E-STK-LEDGER-019 · Select rebuild scope

`state` · trigger `called-by:repost_stock` · applies to Bin · confidence high

Unless `only_bin` is set, request item and warehouse reposting from 1900-01-01 at 00:01 with the supplied negative and zero rate options. With both keys present and `only_actual` off, refresh sales reservations, requested, ordered and planned amounts. In bin-only mode also take actual quantity from the newest noncancelled balance by posting timestamp then creation, or zero if absent. The request builder omits negative permission and validation enables it regardless of the argument. Changed bin values go through [E-STK-LEDGER-026](/kb/rules/e-stk-ledger-1/#e-stk-ledger-026).

**Conditions**

- Both scope flags default off. Enabling both skips both branches.

**Evidence** [stock_balance.py L45–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L45-L66) `repost_stock`; [stock_balance.py L69–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L69-L79) `repost_actual_qty`; [stock_balance.py L82–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L82-L91) `get_balance_qty_from_sle`; [stock_controller.py L3315–3334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3315-L3334) `create_repost_item_valuation_entry`; [repost_item_valuation.py L361–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L361-L366) `RepostItemValuation.reset_field_values`

**Tests cited** `TestBin.test_repost_recomputes_projected_qty`, `TestBin.test_repost_resets_bin_without_sle`

---

<a id="e-stk-ledger-020"></a>

### E-STK-LEDGER-020 · Sales order reservations

`calculation` · trigger `called-by:get_reserved_qty` · applies to Bin · confidence high

Union distinct matching stock order lines and packed component rows differing from their parent item for submitted orders outside On Hold and Closed. Direct lines allow null or false supplier delivery. Packed rows use parent detail quantities, allowing null supplier delivery for ordered quantity but requiring false for delivered and returned quantities. Ignore rows delivered above ordered quantity. Scale direct stock quantity or packed quantity by the remaining share and return the floating sum or zero.

**Conditions**

- The parent Sales Order is submitted and its status is neither On Hold nor Closed.
- The requested item and warehouse match, and delivered units do not exceed ordered units.
- Direct lines allow an unset or false supplier delivery flag. Packed components must differ from the parent item. Their delivered and returned quantities require a false flag.
- Only the enabled return setting deducts returned units from the reservation.

**Settings**

- Selling Settings `dont_reserve_sales_order_qty_on_sales_return` also subtracts returned units when enabled.

**Edge cases**

- There is no explicit zero denominator guard.

**Formula**

Contribution = component or stock quantity × max(ordered − delivered − applicable returns, 0) / ordered.

**Evidence** [stock_balance.py L94–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L94-L152) `get_reserved_qty`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-021"></a>

### E-STK-LEDGER-021 · Net material requests

`calculation` · trigger `called-by:get_indented_qty` · applies to Bin · confidence high

Include submitted, non-Stopped requests with stock quantity above ordered quantity for the pair. Add pending Purchase, Manufacture, Customer Provided, Material Transfer and Subcontracting amounts. Subtract pending Material Issue amounts. Other types contribute zero and an empty result gives zero.

**Conditions**

- The matching Material Request is submitted, its status differs from Stopped and the row’s stock quantity exceeds ordered quantity.
- The request type determines whether to add, subtract or omit the shortfall.

**Formula**

Net requested = inward sum of (`stock_qty` − `ordered_qty`) − issue sum of (`stock_qty` − `ordered_qty`).

**Evidence** [stock_balance.py L155–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L155-L181) `get_indented_qty`

---

<a id="e-stk-ledger-022"></a>

### E-STK-LEDGER-022 · Combine outstanding orders

`calculation` · trigger `called-by:get_ordered_qty` · applies to Bin · confidence high

If the cached item stock unit exists and requires whole numbers, pass the Bin ordered quantity precision to both order calculators. Otherwise pass no precision. Add both results as floats.

**Conditions**

- Only a whole-number stock unit activates rounding.

**Settings**

- UOM `must_be_whole_number` selects `ordered_qty` precision.

**Formula**

Ordered quantity = purchase balance + subcontracting balance.

**Evidence** [stock_balance.py L184–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L184-L192) `get_ordered_qty`; [stock_balance.py L195–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L195-L198) `get_whole_number_qty_precision`

---

<a id="e-stk-ledger-023"></a>

### E-STK-LEDGER-023 · Outstanding purchase receipts

`calculation` · trigger `called-by:get_purchase_order_qty` · applies to Bin · confidence high

For the pair use submitted orders outside Closed and Delivered, excluding supplier deliveries and allowing a null supplier flag. Include only quantities above receipts. Round each converted difference in the database if precision was supplied and sum the results. Database rounding includes precision zero. Return the first aggregate unchanged, including null, or zero if there is no row. The ordered quantity caller converts a null aggregate to floating zero.

**Conditions**

- The item and warehouse match and qty exceeds `received_qty`.
- The Purchase Order is submitted and outside Closed and Delivered. Supplier delivery is false or unset.
- Round each converted amount only if a precision is supplied.

**Formula**

Pending per row = (qty − `received_qty`) × `conversion_factor` before optional rounding.

**Evidence** [stock_balance.py L201–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L201-L227) `get_purchase_order_qty`; [stock_balance.py L184–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L184-L192) `get_ordered_qty`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-024"></a>

### E-STK-LEDGER-024 · Outstanding subcontract receipts

`calculation` · trigger `called-by:get_subcontracting_order_qty` · applies to Bin · confidence high

For the pair use submitted orders outside Closed and Completed with quantities above receipts. Round each converted shortfall before summing only when a precision is supplied. Database rounding includes precision zero. Return the first aggregate unchanged, including null, or zero if there is no row. The ordered quantity caller converts a null aggregate to floating zero.

**Conditions**

- The item and warehouse match and qty exceeds `received_qty`.
- The Subcontracting Order is submitted and outside Closed and Completed.
- Round each converted amount only with a supplied precision.

**Formula**

Pending per row = (qty − `received_qty`) × `conversion_factor` before optional rounding.

**Evidence** [stock_balance.py L230–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L230-L255) `get_subcontracting_order_qty`; [stock_balance.py L184–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L184-L192) `get_ordered_qty`

---

<a id="e-stk-ledger-025"></a>

### E-STK-LEDGER-025 · Remaining production

`calculation` · trigger `called-by:get_planned_qty` · applies to Bin · confidence high

For each submitted Work Order matching the production item and finished goods warehouse, exclude Stopped, Completed and Closed orders. Subtract produced units from the target. Also subtract process loss unless completion is based on Manufactured Qty. Sum strictly positive remainders only and return the floating result or zero.

**Conditions**

- The work order is submitted and outside Stopped, Completed and Closed.
- The production item and finished goods warehouse match the requested pair and pending units exceed zero.
- The loss deduction is zero for Manufactured Qty and equals the order’s process loss otherwise.

**Formula**

Planned units = sum of positive values of `qty` − `produced_qty` − applicable `process_loss_qty`.

**Evidence** [stock_balance.py L258–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L258-L276) `get_planned_qty`; [work_order.py L3978–3979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3978-L3979) `counted_process_loss_qty`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-026"></a>

### E-STK-LEDGER-026 · Write changed bin fields

`state` · trigger `called-by:update_bin_qty` · applies to Bin · confidence high

Read the bin for the pair and compare each proposed float with the corresponding bin float. Send only changed values to the column updater and skip the write entirely for an empty difference. Bin resolution can create a missing bin. The column updater recalculates projection and clears the cache.

**Conditions**

- A quantity mapping is expected even though the argument defaults to null.

**Evidence** [stock_balance.py L279–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L279-L289) `update_bin_qty`; [bin.py L241–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L241-L249) `update_bin_columns`; [bin.py L252–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L252-L263) `get_projected_qty_term`; [bin.py L253–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L253-L254) `get_projected_qty_term.qty`; [bin.py L12–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L12-L18) `<module>`

**Tests cited** `TestBin.test_update_bin_qty_keeps_stock_movement_after_read`

---

<a id="e-stk-ledger-027"></a>

### E-STK-LEDGER-027 · Reconcile serial counts

`calculation` · trigger `called-by:set_stock_balance_as_per_serial_no` · applies to Bin · confidence high

Scan bins of serialized items, optionally restricted to one item. Count serial records with document status below 2 per pair. Select company and rate from the latest noncancelled entry ordered by posting date alone. Use that rate only for an increase and otherwise zero. Missing history gives zero company and rate.

**Conditions**

- The item has serial tracking.

**Edge cases**

- Ties on posting date have no secondary order.

**Formula**

`actual_qty` = serial count − current bin quantity.

**Evidence** [stock_balance.py L292–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L292-L339) `set_stock_balance_as_per_serial_no`

---

<a id="e-stk-ledger-028"></a>

### E-STK-LEDGER-028 · Insert manual count corrections

`posting` · trigger `called-by:set_stock_balance_as_per_serial_no` · applies to Bin · confidence high

Default missing posting date and time independently to now. Insert a manual stock reconciliation ledger record using today as transaction date, the stock unit and blank voucher, detail, serial and batch references. Bypass validation and links and request reposting for the pair from that posting instant, even for a zero difference. The supplied fiscal year is unused. A copy receives the inserted entry identifier but the repost request receives only pair and posting date and time.

**Conditions**

- Each scanned bin produces an insert.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Quantity increase | Quantity decrease | Serial count difference with incoming rate only for an increase | No reversal is issued here. |

**Evidence** [stock_balance.py L292–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L292-L300) `set_stock_balance_as_per_serial_no`; [stock_balance.py L323–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L323-L356) `set_stock_balance_as_per_serial_no`; [stock_balance.py L301–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L301-L322) `set_stock_balance_as_per_serial_no`

---

<a id="e-stk-ledger-029"></a>

### E-STK-LEDGER-029 · Normalize parallel settings

`defaulting` · trigger `before_save` · applies to Stock Reposting Settings · confidence high

Before save disable parallel processing when item-based processing is off. If parallel processing remains enabled and its worker count is falsy, set it to 4. Otherwise preserve the count.

**Conditions**

- Turning off item-based reposting disables parallel processing.
- The worker count defaults only when parallel processing remains enabled and the count is falsy.

**Settings**

- Stock Reposting Settings `item_based_reposting` controls `enable_parallel_reposting` and the default for `no_of_parallel_reposting`.

**Evidence** [stock_reposting_settings.py L37–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.py#L37-L38) `StockRepostingSettings.before_save`; [stock_reposting_settings.py L40–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.py#L40-L45) `StockRepostingSettings.reset_parallel_reposting_settings`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-030"></a>

### E-STK-LEDGER-030 · Widen short execution windows

`validation` · trigger `validate` · applies to Stock Reposting Settings · confidence high

When time limits are active, parse both times and move the end to the next day only if start exceeds end. For a difference strictly below 10 hours, store the time of day ten hours after start in padded hour, minute and second format. Equal endpoints are widened too. Longer windows remain unchanged.

**Conditions**

- Time limits must be active.

**Settings**

- Stock Reposting Settings `limit_reposting_timeslot` activates normalization of `start_time` and `end_time`.

**Evidence** [stock_reposting_settings.py L34–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.py#L34-L35) `StockRepostingSettings.validate`; [stock_reposting_settings.py L47–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.py#L47-L61) `StockRepostingSettings.set_minimum_reposting_time_slot`

**Tests cited** `TestStockRepostingSettings.test_widened_overnight_timeslot_runs_past_midnight`

---

<a id="e-stk-ledger-031"></a>

### E-STK-LEDGER-031 · Convert queued work to item scope

`automation` · trigger `api:erpnext.stock.doctype.stock_reposting_settings.stock_reposting_settings.StockRepostingSettings.convert_to_item_wh_reposting` · applies to Stock Reposting Settings · confidence high

On POST require settings write permission. Select submitted Transaction requests in Queued or In Progress. Read ledger rows by voucher number alone, without cancellation or voucher type restrictions. Keep the earliest posting date per item and warehouse and create one replacement per pair. Mark all selected originals Skipped even without matches, enable item-based processing and notify the user.

**Conditions**

- The caller uses POST with settings write permission.
- Only submitted Transaction requests that are Queued or In Progress enter the conversion.
- A replacement requires a matching ledger pair. The original status update does not require a match.

**Steps**

1. Authorize settings changes and load eligible transaction requests.
2. Group ledger matches by item and warehouse and retain the minimum posting date.
3. Submit the replacement requests, mark the selected transaction requests Skipped and activate item-based processing.

**Refused when**

- The conversion is denied without settings write access.

**Evidence** [stock_reposting_settings.py L64–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.py#L64-L90) `StockRepostingSettings.convert_to_item_wh_reposting`; [stock_reposting_settings.py L63–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.py#L63-L63) `<module>`; [stock_reposting_settings.py L93–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.py#L93-L98) `get_reposting_entries`; [stock_reposting_settings.py L101–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.py#L101-L106) `get_stock_ledgers`

---

<a id="e-stk-ledger-032"></a>

### E-STK-LEDGER-032 · Seed converted requests

`defaulting` · trigger `called-by:create_repost_item_valuation` · applies to Stock Reposting Settings · confidence high

Submit each item and warehouse request as Queued with company from the cached warehouse, the chosen date and time 00:00:01. Explicitly allow negative stock.

**Evidence** [stock_reposting_settings.py L109–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.py#L109-L122) `create_repost_item_valuation`

---

<a id="e-stk-ledger-033"></a>

### E-STK-LEDGER-033 · Override legacy naming

`naming` · trigger `autoname` · applies to Stock Ledger Entry · confidence high

If metadata specifies anything except hash naming, generate a hash name explicitly. Otherwise leave naming to the configured mechanism.

**Conditions**

- Metadata differs from hash.

**Porting notes**

- This avoids a shared series counter lock.

**Evidence** [stock_ledger_entry.py L87–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L87-L90) `StockLedgerEntry.autoname`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-034"></a>

### E-STK-LEDGER-034 · Sequence ledger validation

`state` · trigger `validate` · applies to Stock Ledger Entry · confidence high

Suppress submission comments and combine date and time before checking required fields, batch expiry and warehouse availability and company. Only then replace missing time or `00:0` with midnight. Resolve fiscal year, check group warehouse, posting order and later adjustments, then validate dimension quantities and serial dimensions.

**Conditions**

- The validation sequence runs for the ledger document. Only a missing posting time or the sentinel `00:0` activates time replacement.

**Steps**

1. Set the submission comment flag and derive the posting timestamp.
2. Validate required data, batch eligibility and the warehouse’s availability and company.
3. Normalize the time, resolve fiscal year and check warehouse type and posting order.
4. Check later adjustments before dimension balances and serial assignments.

**Evidence** [stock_ledger_entry.py L92–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L92-L107) `StockLedgerEntry.validate`; [stock_ledger_entry.py L109–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L109-L112) `StockLedgerEntry.set_posting_datetime`; [stock_ledger_entry.py L371–373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L371-L373) `StockLedgerEntry.scrub_posting_time`; [stock_ledger_entry.py L399–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L399-L402) `StockLedgerEntry.block_transactions_against_group_warehouse`

---

<a id="e-stk-ledger-035"></a>

### E-STK-LEDGER-035 · Require movement references

`validation` · trigger `validate` · applies to Stock Ledger Entry · confidence high

Every ledger movement requires a warehouse, posting date, voucher type, voucher number and company. The validator visits those fields in that order and stops at the first falsy value.

**Conditions**

- Any listed field is missing.

**Refused when**

- A missing warehouse stops validation and identifies the warehouse field.
- If the posting date is missing, validation stops and identifies the posting date field.
- If the voucher type is missing, validation stops and identifies the voucher type field.
- If the voucher number is missing, validation stops and identifies the voucher number field.
- If the company is missing, validation stops and identifies the company field.

**Evidence** [stock_ledger_entry.py L319–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L319-L324) `StockLedgerEntry.validate_mandatory`

---

<a id="e-stk-ledger-036"></a>

### E-STK-LEDGER-036 · Require movement quantity

`validation` · trigger `validate` · applies to Stock Ledger Entry · confidence high

A falsy movement quantity is acceptable only for Stock Reconciliation. Other voucher types require a nonzero movement.

**Conditions**

- The voucher is not Stock Reconciliation and `actual_qty` is falsy.

**Refused when**

- A zero or missing quantity on any voucher other than Stock Reconciliation is refused with a request for a movement quantity.

**Evidence** [stock_ledger_entry.py L325–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L325-L326) `StockLedgerEntry.validate_mandatory`

---

<a id="e-stk-ledger-037"></a>

### E-STK-LEDGER-037 · Respect batch expiry

`validation` · trigger `validate` · applies to Stock Ledger Entry · confidence high

Check a supplied batch outside Stock Entry. Exempt negative Purchase Receipt and Purchase Invoice movements and positive Delivery Note and Sales Invoice movements. A missing expiry or posting on expiry day passes.

**Conditions**

- A nonexempt batch has an expiry before the posting date.

**Refused when**

- For a nonexempt posting later than expiry, identify both the expired batch and the affected item and refuse the movement.

**Evidence** [stock_ledger_entry.py L375–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L375-L387) `StockLedgerEntry.validate_batch`

---

<a id="e-stk-ledger-038"></a>

### E-STK-LEDGER-038 · Select fiscal year

`defaulting` · trigger `validate` · applies to Stock Ledger Entry · confidence high

Resolve an enabled fiscal year for the posting date and company even if a year was supplied. From the company cache or a fresh query, prefer explicitly assigned years over unrestricted ones and then newest start first. Take the first inclusive date match. Set an absent year directly, otherwise validate with the posting date label and the entry, overwriting a mismatch and retaining a match.

**Conditions**

- The posting date and company are required. Supplied and absent years both require an eligible period.

**Refused when**

- If the posting date has no eligible fiscal year, report the date and company and raise `FiscalYearError`.
- A missing warehouse stops validation and identifies the warehouse field.
- If the posting date is missing, validation stops and identifies the posting date field.
- If the voucher type is missing, validation stops and identifies the voucher type field.
- If the voucher number is missing, validation stops and identifies the voucher number field.
- If the company is missing, validation stops and identifies the company field.

**Evidence** [stock_ledger_entry.py L389–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L389-L397) `StockLedgerEntry.validate_and_set_fiscal_year`; [utils.py L86–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L86-L96) `get_fiscal_year`; [utils.py L115–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L115-L144) `get_fiscal_years`; [utils.py L147–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L147-L170) `_get_fiscal_years`; [utils.py L191–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L191-L195) `validate_fiscal_year`; [stock_ledger_entry.py L319–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L319-L324) `StockLedgerEntry.validate_mandatory`

**Audit** round 1: inaccurate, then corrected

---

<a id="e-stk-ledger-039"></a>

### E-STK-LEDGER-039 · Gate backdating by user

`permission` · trigger `validate` · applies to Stock Ledger Entry · confidence high

For a configured role with a nonempty user list, restrict users outside that list. Compare posting date and time, defaulting time to midnight, against the maximum combined date and time among submitted noncancelled entries for the pair. Equal or later times and missing history pass. The user list consists of User parents assigned that role, without an enabled-user restriction.

**Conditions**

- The role is set, has users and excludes the current user.
- Refusal requires a posting instant strictly before the latest submitted noncancelled posting for the same item and warehouse.

**Settings**

- Stock Settings `role_allowed_to_create_edit_back_dated_transactions` supplies the exempt users.

**Refused when**

- For an earlier time reject creation or editing, give the last time and pair, and list authorized contacts.

**Evidence** [stock_ledger_entry.py L404–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L404-L440) `StockLedgerEntry.validate_with_last_transaction_posting_time`; [role.py L155–159](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L155-L159) `get_users`

**Tests cited** `TestStockLedgerEntry.test_back_dated_entry_not_allowed`

---

<a id="e-stk-ledger-040"></a>

### E-STK-LEDGER-040 · Match checked dimensions

`data-model` · trigger `called-by:StockLedgerEntry._get_inventory_dimensions` · applies to Stock Ledger Entry · confidence high

Keep the first definition per field that enables negative stock validation and has a truthy entry value. Match all those field values together on noncancelled entries of the same item, warehouse and company. Read distinct dimension metadata in creation order, taking each target field as the ledger key.

**Conditions**

- Ignore unpopulated and unchecked fields.

**Settings**

- Inventory dimension `validate_negative_stock` enables the field filter.

**Evidence** [stock_ledger_entry.py L205–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L205-L215) `StockLedgerEntry._get_inventory_dimensions`; [stock_ledger_entry.py L173–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L173-L184) `StockLedgerEntry.get_dimension_sle_query`; [inventory_dimension.py L484–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L484-L496) `get_inventory_dimensions`

---

<a id="e-stk-ledger-041"></a>

### E-STK-LEDGER-041 · Prevent current dimension shortages

`validation` · trigger `validate` · applies to Stock Ledger Entry · confidence high

For an uncancelled issue with checked dimensions, sum matching movements through the posting instant inclusive or use zero. Add the current movement and round at integer float precision or 2. Invoke the shortage error for a negative result. Otherwise check future balances immediately unless deferred. Match the active item, warehouse and company with every populated dimension enabled for negative validation. Apply the system rounding choice in [E-STK-LEDGER-422](/kb/rules/e-stk-ledger-4/#e-stk-ledger-422).

**Conditions**

- The entry is active, `actual_qty` is negative and dimensions are present.

**Settings**

- The `float_precision` default controls balance rounding.

**Refused when**

- A rounded deficit stops the issue with a dimension shortage.

**Formula**

Closing quantity = rounded(available + movement).

**Evidence** [stock_ledger_entry.py L114–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L114-L130) `StockLedgerEntry.validate_inventory_dimension_negative_stock`; [stock_ledger_entry.py L150–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L150-L159) `StockLedgerEntry.get_available_qty_after_prev_transaction`; [stock_ledger_entry.py L205–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L205-L215) `StockLedgerEntry._get_inventory_dimensions`; [stock_ledger_entry.py L173–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L173-L184) `StockLedgerEntry.get_dimension_sle_query`; [inventory_dimension.py L484–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L484-L496) `get_inventory_dimensions`

---

<a id="e-stk-ledger-042"></a>

### E-STK-LEDGER-042 · Check later dimension balances

`validation` · trigger `called-by:StockLedgerEntry.validate_future_dimension_balance_after_voucher` · applies to Stock Ledger Entry · confidence high

After a voucher, restart at the matching sum through its timestamp rounded at float precision or 2, without adding the movement again. In either forward check, group strictly later movements by timestamp, voucher type and number. Visit groups by timestamp then earliest creation and round after each addition. Match the active item, warehouse and company with every populated dimension enabled for negative validation. Apply the system rounding choice in [E-STK-LEDGER-422](/kb/rules/e-stk-ledger-4/#e-stk-ledger-422).

**Conditions**

- The post-voucher pass requires an uncancelled negative movement with checked dimensions.

**Steps**

1. For a deferred check, initialize from the posted total without applying the current movement again.
2. Combine subsequent rows by time and voucher identity and order the groups by timestamp and first creation.
3. Round after each group and stop at the first deficit.

**Refused when**

- Stop at the first negative rounded group balance and report a dimension shortage.

**Formula**

Next balance = rounded(previous balance + group quantity).

**Evidence** [stock_ledger_entry.py L132–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L132-L142) `StockLedgerEntry.validate_future_dimension_balance_after_voucher`; [stock_ledger_entry.py L144–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L144-L148) `StockLedgerEntry.validate_future_inventory_dimension_balance`; [stock_ledger_entry.py L161–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L161-L171) `StockLedgerEntry.get_future_dimension_qty`; [stock_ledger_entry.py L205–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L205-L215) `StockLedgerEntry._get_inventory_dimensions`; [stock_ledger_entry.py L173–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L173-L184) `StockLedgerEntry.get_dimension_sle_query`; [inventory_dimension.py L484–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L484-L496) `get_inventory_dimensions`; [stock_ledger_entry.py L150–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L150-L159) `StockLedgerEntry.get_available_qty_after_prev_transaction`

---

<a id="e-stk-ledger-043"></a>

### E-STK-LEDGER-043 · Describe dimension shortage

`validation` · trigger `called-by:StockLedgerEntry.throw_validation_error` · applies to Stock Ledger Entry · confidence high

Reject a dimension shortage with the absolute deficit, linked item and warehouse, each dimension and value, current posting date and time and linked voucher.

**Conditions**

- The caller detected a negative dimension balance.

**Refused when**

- A negative checked dimension balance raises `InventoryDimensionNegativeStockError` with the missing units and transaction context.

**Evidence** [stock_ledger_entry.py L186–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L186-L203) `StockLedgerEntry.throw_validation_error`

---

<a id="e-stk-ledger-044"></a>

### E-STK-LEDGER-044 · Verify serial dimensions

`validation` · trigger `validate` · applies to Stock Ledger Entry · confidence high

For active serialized issues with configured dimensions, obtain serials from the bundle or parse legacy text if that yields none. Skip empty lists and serials without a returned inward row. Compare every dimension with that row, treating all falsy values as unset. Use bundle child serials in row-index order where the serial is set. For legacy lists retain the list, otherwise split commas and newlines, strip whitespace and discard empty parts.

**Conditions**

- The movement is negative, uncancelled and serial tracked. Dimensions and serials exist.
- Use legacy text only when the bundle supplies no serials. Compare only serials with an inward result.

**Refused when**

- For the first mismatched serial, list all differing dimensions with expected and actual values and refuse the issue.

**Evidence** [stock_ledger_entry.py L217–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L217-L255) `StockLedgerEntry.validate_serial_no_inventory_dimension`; [serial_batch_bundle.py L705–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L705-L718) `get_serial_nos`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [inventory_dimension.py L484–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L484-L496) `get_inventory_dimensions`

**Tests cited** `TestStockLedgerEntry.test_last_inward_dimensions_with_many_serial_nos`

---

<a id="e-stk-ledger-045"></a>

### E-STK-LEDGER-045 · Find the latest serial receipt

`integration` · trigger `called-by:StockLedgerEntry.get_last_inward_dimensions` · applies to Stock Ledger Entry · confidence high

Join bundle children by parent, also allowing delimited legacy serial matches only for absent or blank bundles. Require the item, positive quantity, no cancellation and posting at or before the entry instant. Scan newest posting then newest creation first. Keep the first row for each requested serial from the child or parsed legacy list. For legacy matching pad nonempty text with newlines and test groups of serial patterns between commas or newlines allowing adjacent whitespace. Split and trim legacy values before intersecting with requested serials.

**Conditions**

- The lookup imposes no warehouse or company filter.

**Evidence** [stock_ledger_entry.py L257–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L257-L296) `StockLedgerEntry.get_last_inward_dimensions`; [serial_and_batch_bundle.py L4366–4371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4366-L4371) `get_legacy_serial_no_condition`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

**Tests cited** `TestStockLedgerEntry.test_last_inward_dimensions_with_many_serial_nos`

---

<a id="e-stk-ledger-046"></a>

### E-STK-LEDGER-046 · Submit through tracking controls

`integration` · trigger `on_submit` · applies to Stock Ledger Entry · confidence high

Check stock freeze first. Skip bundle work for tests with the ignore flag and for adjustments without bundles. Otherwise invoke bundle processing with the entry, item, warehouse and company unless via landed cost, then validate tracking even for landed costs.

**Conditions**

- Stock freeze is checked before any early return.
- The bundle path is bypassed for the specified test override or an adjustment without a bundle.
- Landed cost bypasses bundle processing while retaining validation.

**Steps**

1. Apply the stock freeze before examining the tracking exemptions.
2. Return for an exempt test or an adjustment that has no bundle.
3. Unless posting via landed cost, invoke the tracking processor. Then validate tracking on the resulting entry.

**Evidence** [stock_ledger_entry.py L298–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L298-L317) `StockLedgerEntry.on_submit`; [stock_ledger_entry.py L368–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L368-L369) `StockLedgerEntry.check_stock_frozen_date`

---

<a id="e-stk-ledger-047"></a>

### E-STK-LEDGER-047 · Align tracking flags

`state` · trigger `on_submit` · applies to Stock Ledger Entry · confidence high

Skip cancelled entries marked 1. For other entries read cached item data, compare serial and batch flags separately and write only differences. No write occurs when both match.

**Conditions**

- The entry is not marked cancelled.

**Evidence** [stock_ledger_entry.py L328–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L328-L347) `StockLedgerEntry.validate_serial_batch_no_bundle`

---

<a id="e-stk-ledger-048"></a>

### E-STK-LEDGER-048 · Require a stock leaf

`validation` · trigger `on_submit` · applies to Stock Ledger Entry · confidence high

The tracking validator skips an entry marked cancelled. Otherwise it requires an existing item without variants whose stock flag is 1. A template cannot hold inventory.

**Conditions**

- The cancellation flag differs from 1.

**Refused when**

- A missing item is reported as unknown.
- A template with variants is refused as unable to hold stock.
- An item whose stock flag differs from 1 is refused as nonstock.

**Porting notes**

- Flag access precedes the explicit missing-item error and can fail first.

**Evidence** [stock_ledger_entry.py L329–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L329-L337) `StockLedgerEntry.validate_serial_batch_no_bundle`; [stock_ledger_entry.py L349–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L349-L359) `StockLedgerEntry.validate_serial_batch_no_bundle`

---

<a id="e-stk-ledger-049"></a>

### E-STK-LEDGER-049 · Match tracking and bundle presence

`validation` · trigger `on_submit` · applies to Stock Ledger Entry · confidence high

A noncancelled entry requires a bundle if either serial or batch tracking applies. Untracked items must leave the bundle empty.

**Conditions**

- Cancellation equal to 1 skips this check.

**Refused when**

- Reject a missing bundle for a tracked item and request tracking data.
- Reject a supplied bundle for an untracked item as disallowed tracking data.

**Evidence** [stock_ledger_entry.py L329–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L329-L330) `StockLedgerEntry.validate_serial_batch_no_bundle`; [stock_ledger_entry.py L361–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L361-L366) `StockLedgerEntry.validate_serial_batch_no_bundle`

---

<a id="e-stk-ledger-050"></a>

### E-STK-LEDGER-050 · Prevent isolated cancellation

`validation` · trigger `on_cancel` · applies to Stock Ledger Entry · confidence high

An individual ledger entry cannot be cancelled directly. Cancellation must start from its related transaction.

**Refused when**

- Refuse every direct cancellation and direct the user to the source transaction.

**Evidence** [stock_ledger_entry.py L442–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L442-L445) `StockLedgerEntry.on_cancel`

---

<a id="e-stk-ledger-051"></a>

### E-STK-LEDGER-051 · Index ledger lookups

`data-model` · trigger `on_doctype_update` · applies to Stock Ledger Entry · confidence high

Create one index on voucher number then type and another on item, warehouse, posting timestamp and creation in that order.

**Evidence** [stock_ledger_entry.py L448–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L448-L450) `on_doctype_update`

---

<a id="e-stk-ledger-052"></a>

### E-STK-LEDGER-052 · Apply absolute stock freeze

`permission` · trigger `called-by:check_stock_frozen_date` · applies to Stock Ledger Entry · confidence high

When a freeze date exists, block postings through that date inclusive unless the user has the stock authorization role. Later dates pass this check.

**Conditions**

- A cutoff exists, posting is on or before it and the exempt role is absent.

**Settings**

- Stock Settings `stock_frozen_upto` and `stock_auth_role` define the inclusive freeze and exception.

**Refused when**

- Report the frozen date, settings link and field labels and suggest changing the cutoff or using an authorized poster.

**Evidence** [stock_ledger_entry.py L453–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L453-L467) `check_stock_frozen_date`; [stock_ledger_entry.py L482–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L482-L493) `throw_stock_freeze_error`

**Tests cited** `TestRepostItemValuation.test_repost_refused_inside_stock_freeze`

---

<a id="e-stk-ledger-053"></a>

### E-STK-LEDGER-053 · Apply rolling stock freeze

`permission` · trigger `called-by:check_stock_frozen_date` · applies to Stock Ledger Entry · confidence high

Convert the freeze age to an integer. A nonzero age blocks postings whose date plus that many days is today or earlier, except for holders of the stock authorization role. Zero disables this test.

**Conditions**

- The age is nonzero, the age threshold is reached and the user lacks the role.

**Settings**

- Stock Settings `stock_frozen_upto_days` sets the age and `stock_auth_role` permits exceptions.

**Refused when**

- Describe the age restriction and point to the setting and authorized role.

**Evidence** [stock_ledger_entry.py L453–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L453-L454) `check_stock_frozen_date`; [stock_ledger_entry.py L469–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L469-L479) `check_stock_frozen_date`; [stock_ledger_entry.py L482–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L482-L493) `throw_stock_freeze_error`

**Tests cited** `TestRepostItemValuation.test_repost_refused_inside_stock_freeze`

---

<a id="e-stk-ledger-054"></a>

### E-STK-LEDGER-054 · Total outstanding lots

`calculation` · trigger `called-by:BinWiseValuation.get_total_stock_and_value` · applies to Stock Ledger Entry · confidence high

Accumulate floating quantities and products of quantity and rate independently. Replace each total with zero only when its absolute magnitude is strictly below the threshold. Otherwise keep its full floating value.

**Conditions**

- The zero test applies to each summed quantity and value separately and uses a strict absolute threshold.

**Formula**

Quantity = sum of quantities. Value = sum of quantity × rate. Threshold = 1 / 10 raised to precision, default 7.

**Evidence** [valuation.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L33-L41) `BinWiseValuation.get_total_stock_and_value`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`

**Tests cited** `TestStockLedgerEntry.test_fifo_rate_survives_a_balance_below_qty_precision`, `TestStockLedgerEntry.test_queue_rate_for_small_leftover`

---

<a id="e-stk-ledger-055"></a>

### E-STK-LEDGER-055 · Compare lot state

`data-model` · trigger `called-by:BinWiseValuation.__eq__` · applies to Stock Ledger Entry · confidence high

Compare a list directly with the stored ordered lots. For another object require identical valuation type and equal state.

**Conditions**

- A list is compared as ordered data. An object must also have the same type.

**Evidence** [valuation.py L49–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L49-L52) `BinWiseValuation.__eq__`

---

<a id="e-stk-ledger-056"></a>

### E-STK-LEDGER-056 · Merge receipts at the newest lot

`state` · trigger `called-by:FIFOValuation.__init__` · applies to Stock Ledger Entry · confidence high

FIFO and LIFO use the supplied list directly or an empty list when absent. Seed an empty list with zero quantity and rate. Add to the last lot for an exactly equal rate, or append a new lot for a different rate when the last quantity is positive. Otherwise net the receipt against the last quantity and adopt its rate only if the resulting balance is positive.

**Conditions**

- The nonpositive tail retains its old rate when the combined quantity stays nonpositive.

**Evidence** [valuation.py L70–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L70-L71) `FIFOValuation.__init__`; [valuation.py L74–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L74-L76) `FIFOValuation.state`; [valuation.py L78–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L78-L100) `FIFOValuation.add_stock`; [valuation.py L178–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L178-L179) `LIFOValuation.__init__`; [valuation.py L182–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L182-L184) `LIFOValuation.state`; [valuation.py L186–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L186-L210) `LIFOValuation.add_stock`

**Tests cited** `TestStockLedgerEntry.test_negative_fifo_valuation`

---

<a id="e-stk-ledger-057"></a>

### E-STK-LEDGER-057 · Choose FIFO consumption lot

`calculation` · trigger `called-by:FIFOValuation.remove_stock` · applies to Stock Ledger Entry · confidence high

While quantity remains, seed an empty queue with zero units at the generated rate or zero without a generator. For a positive outgoing rate or a purchase return choose the first rate matching after commercial rounding to 9 places. Without a match or either condition choose the oldest lot.

**Conditions**

- A purchase return can match even a zero rate.

**Formula**

Match when rounded lot rate equals rounded outgoing rate.

**Evidence** [valuation.py L102–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L102-L140) `FIFOValuation.remove_stock`; [valuation.py L269–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L269-L271) `round_rate`

**Tests cited** `TestStockLedgerEntry.test_purchase_return_valuation_reposting`, `TestStockLedgerEntry.test_fifo_dependent_consumption`

---

<a id="e-stk-ledger-058"></a>

### E-STK-LEDGER-058 · Choose LIFO consumption lot

`calculation` · trigger `called-by:LIFOValuation.remove_stock` · applies to Stock Ledger Entry · confidence high

While quantity remains, seed an empty stack with zero units at the generated rate or zero by default. Only purchase returns search newest to oldest for the first match after commercial rounding to 9 places. All other withdrawals and failed searches use the newest lot.

**Conditions**

- The rate search requires `is_return_purchase_entry`.

**Formula**

Match when rounded lot rate equals rounded outgoing rate.

**Evidence** [valuation.py L212–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L212-L247) `LIFOValuation.remove_stock`; [valuation.py L269–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L269-L271) `round_rate`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-059"></a>

### E-STK-LEDGER-059 · Consume lots and carry shortages

`state` · trigger `called-by:FIFOValuation.remove_stock` · applies to Stock Ledger Entry · confidence high

For either method, if demand reaches or exceeds the selected quantity, subtract that quantity, remove the lot and record a copy as consumed. Otherwise reduce the lot by demand, record that portion at its rate and finish. Snap differences to zero only below absolute magnitude 1 / 10 to the seventh power. If removal empties the list with demand remaining, store its negative and record equal positive consumption at the outgoing rate or, if falsy, the removed rate. Return consumed lots in order. An initially empty structure can therefore return a consumed zero-quantity seed before the shortage. With zero demand the returned list is empty.

**Conditions**

- Zero demand makes no changes.

**Steps**

1. Remove or reduce the selected lot and record the quantity consumed at its rate.
2. Reduce remaining demand and clear a difference strictly below the near-zero threshold.
3. When stock runs out, retain the unfilled amount as a negative lot and include its positive counterpart in the consumed list.

**Evidence** [valuation.py L141–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L141-L159) `FIFOValuation.remove_stock`; [valuation.py L248–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L248-L266) `LIFOValuation.remove_stock`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`; [valuation.py L102–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L102-L140) `FIFOValuation.remove_stock`; [valuation.py L269–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L269-L271) `round_rate`; [valuation.py L212–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L212-L247) `LIFOValuation.remove_stock`

**Tests cited** `TestStockLedgerEntry.test_negative_fifo_valuation`, `TestStockLedgerEntry.test_queue_rate_for_small_leftover`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-060"></a>

### E-STK-LEDGER-060 · Dispatch weekly audits

`automation` · trigger `scheduler:weekly` · applies to Stock Ledger Entry · confidence high

When enabled, enqueue one long job per company each week with a 3600 second timeout. Deduplicate by audit method and company. Disabled audits queue nothing.

**Conditions**

- The setting must be enabled.

**Settings**

- Stock Reposting Settings `repost_incorrect_valuation_entries` enables the audit.

**Evidence** [stock_ledger_audit.py L17–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger_audit.py#L17-L29) `audit_stock_ledger_entries`; [hooks.py L600–603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L600-L603) `<module>`

---

<a id="e-stk-ledger-061"></a>

### E-STK-LEDGER-061 · Select audit period

`automation` · trigger `called-by:audit_company_stock_ledger_entries` · applies to Stock Ledger Entry · confidence high

Look up today’s fiscal year without raising if missing and skip that company when absent. From the year start timestamp onward scan distinct company item and warehouse pairs with noncancelled rows. Snapshot pending pairs before iterating and use stock value precision for amounts.

**Conditions**

- A current fiscal year must exist.

**Settings**

- System Settings `float_precision` controls quantity comparisons and falls back to 3.

**Evidence** [stock_ledger_audit.py L32–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger_audit.py#L32-L35) `audit_company_stock_ledger_entries`; [stock_ledger_audit.py L39–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger_audit.py#L39-L44) `StockLedgerAudit.__init__`; [stock_ledger_audit.py L46–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger_audit.py#L46-L48) `StockLedgerAudit.run`; [stock_ledger_audit.py L58–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger_audit.py#L58-L69) `StockLedgerAudit.get_item_warehouses`

---

<a id="e-stk-ledger-062"></a>

### E-STK-LEDGER-062 · Exclude active repairs

`automation` · trigger `called-by:StockLedgerAudit.get_item_warehouses_in_repost` · applies to Stock Ledger Entry · confidence high

Skip pairs present on submitted company requests in Queued or In Progress. Include direct item and warehouse requests plus all pairs obtained by joining transaction requests on voucher type and number unless accounting only. The joined ledger rows have no cancellation filter.

**Conditions**

- A pending match suppresses the entire pair.

**Evidence** [stock_ledger_audit.py L71–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger_audit.py#L71-L97) `StockLedgerAudit.get_item_warehouses_in_repost`; [stock_ledger_audit.py L50–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger_audit.py#L50-L56) `StockLedgerAudit.audit`

---

<a id="e-stk-ledger-063"></a>

### E-STK-LEDGER-063 · Rebuild audit expectations

`calculation` · trigger `called-by:StockLedgerAudit.get_first_incorrect_sle` · applies to Stock Ledger Entry · confidence high

Seed quantity and value from the last noncancelled pair entry strictly before the start, newest timestamp then creation first, or zero. Walk active rows from the start by ascending posting timestamp and creation. Add movements and value changes. For Stock Reconciliation without batch, bundle or adjustment flag replace cumulative quantity with detail quantity, using the recorded balance if null. For an issue the check also calculates consumption rate by dividing signed value change by signed movement quantity. Resolve the valuation method using the warehouse company. Outside Moving Average check lot totals unless the row uses a bundle, inline serials or a direct batch marked for batchwise valuation. Compare recorded units and value with summed lot units and products, and the recorded value change with the difference between separately currency-rounded consecutive queue values. Return the first failure or nothing. Both unit gaps must round to zero at integer float precision or three, all three value gaps to zero at stock value precision and the absolute rate gap times absolute recorded units must be strictly below one currency step. Missing gaps count as zero. Use an empty queue for missing data. The opening has no queue comparison. Only the immediately preceding scanned row with a queue value enables the queue movement test. A queue’s implied rate and difference are diagnostic only. The calculation annotates the whole ordered list before the audit selects the first failed row.

**Conditions**

- Only active history for the specified item and warehouse at or after the start enters the walk. The opening must precede the start strictly.
- A reconciliation overrides units only when it lacks a direct batch, a bundle and the adjustment flag.
- Only negative movements have a consumption rate calculated here.
- Queue checks exclude Moving Average, bundles, inline serials and individually valued direct batches. The queue movement check also requires a preceding queue value.
- Both quantity gaps must round to zero at float precision and the cumulative, queue and queue movement value gaps to zero at currency precision.
- The absolute rate gap times balance quantity in magnitude must be strictly below 1 / 10 raised to currency precision.

**Steps**

1. Read the last eligible position before the audit start.
2. Apply each signed change, using an absolute quantity for the specified plain counts.
3. Compare the recorded balance and its implied rate to this running position.
4. Apply the queue and precision checks before selecting the first failing row.

**Formula**

Quantity gap = recorded − expected. Value gap = cumulative − recorded. Rate gap = recorded rate − recorded value / recorded quantity, omitted for zero quantity or a falsy quotient.

**Evidence** [stock_ledger_audit.py L99–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger_audit.py#L99-L117) `StockLedgerAudit.get_first_incorrect_sle`; [stock_ledger_audit.py L119–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger_audit.py#L119-L131) `StockLedgerAudit.get_opening_sle`; [stock_ledger_invariant_check.py L55–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L55-L101) `add_invariant_check_fields`; [stock_ledger_invariant_check.py L100–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L100-L111) `add_invariant_check_fields`; [stock_ledger_invariant_check.py L114–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L114-L120) `maintains_fifo_queue`; [stock_ledger_invariant_check.py L123–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L123-L145) `add_fifo_fields`; [stock_ledger_invariant_check.py L148–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L148-L155) `is_sle_has_correct_data`; [stock_ledger_audit.py L39–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger_audit.py#L39-L44) `StockLedgerAudit.__init__`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [utils.py L579–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L579-L579) `<module>`; [utils.py L592–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L592-L597) `clear_valuation_method_cache`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-064"></a>

### E-STK-LEDGER-064 · Detect the first audit failure

`validation` · trigger `called-by:StockLedgerAudit.get_first_incorrect_sle` · applies to Stock Ledger Entry · confidence high

Check queue amounts except for Moving Average, bundle or serial rows and batches using batchwise valuation. Sum lot quantities and quantity times rate. Compare recorded quantity and value against these totals and, for consecutive queue rows, subtract separately currency-rounded totals and compare that movement with recorded change. Return the first row failing any test, otherwise none. Use the company of the warehouse for the item method. Quantity precision defaults to three and currency precision comes from the ledger stock value field. The queue rate comparison is diagnostic only. Use the item method first, then the warehouse company method, falling back to stock settings and FIFO only without a company. Compute the queue diagnostic as lot value divided by nonzero lot units, then subtract that rate from the recorded rate only when the quotient is truthy.

**Conditions**

- Queue checks exclude Moving Average, bundles, inline serials and individually valued direct batches. The queue movement check also requires a preceding queue value.
- Both quantity gaps must round to zero at float precision and the cumulative, queue and queue movement value gaps to zero at currency precision.
- The absolute rate gap times balance quantity in magnitude must be strictly below 1 / 10 raised to currency precision.

**Edge cases**

- A missing queue is treated as empty. The queue’s implied rate is absent for zero lot quantity. A falsy implied rate leaves its diagnostic rate difference blank.

**Formula**

Queue quantity gap = recorded units − total lot units. Queue value gap = recorded value − total lot value. Movement gap = rounded current lot value − rounded previous lot value − recorded value change.

**Evidence** [stock_ledger_audit.py L99–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger_audit.py#L99-L117) `StockLedgerAudit.get_first_incorrect_sle`; [stock_ledger_invariant_check.py L100–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L100-L111) `add_invariant_check_fields`; [stock_ledger_invariant_check.py L114–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L114-L120) `maintains_fifo_queue`; [stock_ledger_invariant_check.py L123–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L123-L145) `add_fifo_fields`; [stock_ledger_invariant_check.py L148–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L148-L155) `is_sle_has_correct_data`; [stock_ledger_invariant_check.py L55–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L55-L71) `add_invariant_check_fields`; [stock_ledger_audit.py L39–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger_audit.py#L39-L44) `StockLedgerAudit.__init__`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [utils.py L579–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L579-L579) `<module>`; [utils.py L592–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L592-L597) `clear_valuation_method_cache`

---

<a id="e-stk-ledger-065"></a>

### E-STK-LEDGER-065 · Submit an audit repair

`automation` · trigger `called-by:StockLedgerAudit.audit` · applies to Stock Ledger Entry · confidence high

For a nonpending pair with an inconsistent entry, skip if a submitted scheduler request already matches pair, date and time regardless of status. Otherwise submit a scheduler-marked item and warehouse request for that company and instant. On validation failure roll back to the local savepoint and log against the faulty entry.

**Conditions**

- The first inconsistent row exists and has no matching submitted scheduler request.

**Evidence** [stock_ledger_audit.py L50–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger_audit.py#L50-L56) `StockLedgerAudit.audit`; [stock_ledger_audit.py L133–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger_audit.py#L133-L144) `StockLedgerAudit.has_scheduler_repost`; [stock_ledger_audit.py L146–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger_audit.py#L146-L167) `StockLedgerAudit.create_repost`

---

<a id="e-stk-ledger-066"></a>

### E-STK-LEDGER-066 · Find a protected company closing

`integration` · trigger `called-by:apply_unscoped_filters` · applies to Stock Closing Entry · confidence high

Find the maximum end of submitted Period Closing Vouchers for the company. If absent return nothing. Otherwise cache by request the name and end of the latest submitted Completed stock closing ending on or before that cutoff. Require warehouse, item, item group and warehouse type to be unset wherever those fields exist.

**Conditions**

- The company must have a submitted Period Closing Voucher.
- The stock closing belongs to that company, is submitted and Completed and ends no later than the maximum closed period end.
- Where supported, warehouse, item, item group and warehouse type must all be unset.

**Evidence** [stock_closing_entry.py L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L29-L35) `apply_unscoped_filters`; [stock_closing_entry.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L26-L26) `<module>`; [stock_closing_entry.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L38-L45) `get_closing_entry_for_closed_period`; [stock_closing_entry.py L82–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L82-L84) `<module>`; [stock_closing_entry.py L83–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L83-L84) `_get_completed_closing_entry`; [stock_closing_entry.py L87–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L87-L103) `get_completed_closing_entry`

**Tests cited** `TestStockClosingEntryDates.test_reposting_ignores_completed_draft_closing`, `TestStockClosingEntryDates.test_backdated_entry_before_open_closing_is_reposted`

---

<a id="e-stk-ledger-067"></a>

### E-STK-LEDGER-067 · Invalidate affected closings

`state` · trigger `called-by:mark_closing_entries_outdated` · applies to Stock Closing Entry · confidence high

Coordination applies when a submitted company closing ends on or after posting and is Queued, In Progress or Completed. The coordination lock reads the company for update. Invalidation selects only submitted Completed closings covering that cutoff or later, locks them while skipping locked rows and sets each status to Outdated.

**Conditions**

- The submitted company closing ends on or after the posting day.
- Queued, In Progress and Completed trigger coordination. Only unlocked Completed records become Outdated.

**Evidence** [stock_closing_entry.py L48–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L48-L63) `mark_closing_entries_outdated`; [stock_closing_entry.py L66–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L66-L75) `has_closing_entry_to_coordinate`; [stock_closing_entry.py L78–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L78-L79) `lock_company_for_closing`

**Tests cited** `TestStockClosingEntryDates.test_backdated_entry_outdates_open_closing_for_reports`, `TestStockClosingEntryDates.test_completed_closings_are_found_with_a_locking_read`, `TestStockClosingEntryDates.test_posting_into_an_open_closing_takes_the_company_lock`, `TestStockClosingEntryDates.test_posting_into_a_completed_closing_takes_the_company_lock`

---

<a id="e-stk-ledger-068"></a>

### E-STK-LEDGER-068 · Derive closing state

`state` · trigger `before_save` · applies to Stock Closing Entry · confidence high

Before saving default to Queued, replacing it with Draft for document status 0 and Cancelled for 2. Persist when explicitly requested. Submission persists this state then calls the queue method. Discard directly persists Cancelled.

**Conditions**

- The status write requires the save flag or discard.

**Evidence** [stock_closing_entry.py L123–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L123-L124) `StockClosingEntry.on_discard`; [stock_closing_entry.py L126–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L126-L127) `StockClosingEntry.before_save`; [stock_closing_entry.py L129–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L129-L138) `StockClosingEntry.set_status`; [stock_closing_entry.py L216–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L216-L218) `StockClosingEntry.on_submit`

---

<a id="e-stk-ledger-069"></a>

### E-STK-LEDGER-069 · Check closing end

`validation` · trigger `validate` · applies to Stock Closing Entry · confidence high

Validate the end before deriving the start and checking duplicates. Today is acceptable. An absent end cannot seed the date range.

**Conditions**

- The supplied end must exist and be no later than today.

**Refused when**

- Reject a future end as beyond today.
- When deriving the start, reject a missing end as required.

**Evidence** [stock_closing_entry.py L140–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L140-L143) `StockClosingEntry.validate`; [stock_closing_entry.py L145–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L145-L147) `StockClosingEntry.validate_to_date`; [stock_closing_entry.py L149–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L149-L155) `StockClosingEntry.set_from_date`

**Tests cited** `TestStockClosingEntryDates.test_future_to_date_is_rejected`

---

<a id="e-stk-ledger-070"></a>

### E-STK-LEDGER-070 · Chain closing dates

`defaulting` · trigger `validate` · applies to Stock Closing Entry · confidence high

Find the other submitted company closing with greatest end regardless of processing state. Require a strictly later end and start the next day after that previous end. Without a predecessor take the earliest submitted noncancelled company ledger date, using the requested end if missing or later.

**Conditions**

- A prior submission takes precedence over ledger history.

**Refused when**

- Reject equal or earlier ends and identify the latest closing and its end.

**Evidence** [stock_closing_entry.py L156–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L156-L184) `StockClosingEntry.set_from_date`

**Tests cited** `TestStockClosingEntryDates.test_from_date_follows_previous_closing`, `TestStockClosingEntryDates.test_first_closing_starts_from_first_stock_ledger_entry`, `TestStockClosingEntryDates.test_to_date_before_previous_closing_is_rejected`

---

<a id="e-stk-ledger-071"></a>

### E-STK-LEDGER-071 · Detect duplicate ranges

`validation` · trigger `validate` · applies to Stock Closing Entry · confidence high

Look for submitted company closings whose start or end falls inclusively in the proposed range, or whose start is both at most the proposed start and at least the proposed end. Constrain each populated warehouse, item, item group and warehouse type to equality. There is no explicit self exclusion.

**Conditions**

- The query returns a named first result.

**Refused when**

- When a submitted closing satisfies the overlap and scope predicates, refuse the range and link the first conflict.

**Evidence** [stock_closing_entry.py L186–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L186-L214) `StockClosingEntry.validate_duplicate`; [stock_closing_entry.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L26-L26) `<module>`

---

<a id="e-stk-ledger-072"></a>

### E-STK-LEDGER-072 · Cancel in reverse order

`validation` · trigger `before_cancel` · applies to Stock Closing Entry · confidence high

Before cancellation find the latest other submitted company closing with strictly later end. If none exists allow the remaining cancellation checks.

**Conditions**

- Any processing status counts for a later submission.

**Refused when**

- Refuse cancellation when a later closing exists and direct the user to cancel that one first.

**Evidence** [stock_closing_entry.py L220–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L220-L221) `StockClosingEntry.before_cancel`; [stock_closing_entry.py L228–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L228-L237) `StockClosingEntry.validate_later_closing_entry`; [stock_closing_entry.py L248–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L248-L259) `StockClosingEntry.get_later_closing_entry`

**Tests cited** `TestStockClosingEntryDates.test_cannot_cancel_closing_with_later_closing`

---

<a id="e-stk-ledger-073"></a>

### E-STK-LEDGER-073 · Protect dependent closings

`validation` · trigger `called-by:StockClosingEntry.validate_later_closing_entry_for_regenerate` · applies to Stock Closing Entry · confidence high

Regeneration also checks the latest other submitted company closing ending strictly later. Equal dates do not trigger this dependency check.

**Conditions**

- Another submitted company entry ends later.

**Refused when**

- Refuse regeneration and identify the later closing to cancel first.

**Evidence** [stock_closing_entry.py L239–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L239-L246) `StockClosingEntry.validate_later_closing_entry_for_regenerate`; [stock_closing_entry.py L248–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L248-L259) `StockClosingEntry.get_later_closing_entry`

**Tests cited** `TestStockClosingEntryDates.test_cannot_regenerate_closing_with_later_closing`

---

<a id="e-stk-ledger-074"></a>

### E-STK-LEDGER-074 · Respect accounting closure

`validation` · trigger `called-by:StockClosingEntry.validate_closed_period_lock` · applies to Stock Closing Entry · confidence high

A submitted Period Closing Voucher for the company with period end at or beyond the closing end locks the closing. Earlier periods impose no such lock.

**Conditions**

- An inclusive covering voucher exists.

**Refused when**

- Deny the operation and link the period voucher to cancel first.

**Evidence** [stock_closing_entry.py L261–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L261-L274) `StockClosingEntry.validate_closed_period_lock`

---

<a id="e-stk-ledger-075"></a>

### E-STK-LEDGER-075 · Delete cancelled balances

`state` · trigger `on_cancel` · applies to Stock Closing Entry · confidence high

On cancellation check the closed period lock, persist Cancelled for document status 2 and delete all balance rows referencing this closing. Other closings retain their rows.

**Conditions**

- The period lock must pass.

**Refused when**

- Deny the operation and link the period voucher to cancel first.

**Evidence** [stock_closing_entry.py L223–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L223-L226) `StockClosingEntry.on_cancel`; [stock_closing_entry.py L335–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L335-L337) `StockClosingEntry.remove_stock_closing`; [stock_closing_entry.py L129–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L129-L138) `StockClosingEntry.set_status`; [stock_closing_entry.py L261–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L261-L274) `StockClosingEntry.validate_closed_period_lock`

---

<a id="e-stk-ledger-076"></a>

### E-STK-LEDGER-076 · Require submission to generate

`validation` · trigger `called-by:StockClosingEntry.validate_submitted` · applies to Stock Closing Entry · confidence high

Only document status 1 qualifies for balance generation. No other document status passes the submission check.

**Conditions**

- The document is outside submitted status.

**Refused when**

- If the closing is not submitted, refuse generation and prompt the user to submit the named closing first.

**Evidence** [stock_closing_entry.py L276–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L276-L282) `StockClosingEntry.validate_submitted`

**Tests cited** `TestStockClosingEntryDates.test_closing_balance_is_generated_only_for_submitted_entry`

---

<a id="e-stk-ledger-077"></a>

### E-STK-LEDGER-077 · Hold generation for pending work

`validation` · trigger `called-by:StockClosingEntry.validate_no_pending_reposts` · applies to Stock Closing Entry · confidence high

Check pending reposting through the closing end for the same company with the helper’s own exception disabled. Proceed only when it returns false. Pending work means a submitted Queued or In Progress repost for the company dated on or before the closing end, including accounting-only work.

**Conditions**

- Pending reposting exists through the cutoff.

**Refused when**

- If the company has pending reposts through the closing end, raise `PendingRepostingError` and ask the user to retry after those requests finish.

**Evidence** [stock_closing_entry.py L284–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L284-L292) `StockClosingEntry.validate_no_pending_reposts`; [stock_closing_entry.py L294–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L294-L297) `StockClosingEntry.has_pending_reposts`; [stock_closing_entry.py L330–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L330-L333) `StockClosingEntry.get_pending_reposts_message`; [utils.py L786–797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L786-L797) `check_pending_reposting`

**Tests cited** `TestStockClosingEntryDates.test_closing_balance_waits_for_pending_reposts`

---

<a id="e-stk-ledger-078"></a>

### E-STK-LEDGER-078 · Queue balance generation

`automation` · trigger `api:erpnext.stock.doctype.stock_closing_entry.stock_closing_entry.StockClosingEntry.enqueue_job` · applies to Stock Closing Entry · confidence high

On POST require write permission, submitted state and no pending reposts. Persist In Progress before dispatching a long job after commit by closing name with a 1500 second timeout. Notify the user that processing is queued. Pending work means a submitted Queued or In Progress repost for the company dated on or before the closing end, including accounting-only work.

**Conditions**

- The caller uses POST and has write permission.
- The closing is submitted and no pending repost through its end exists for this company.

**Steps**

1. Check write access, submission and pending work in sequence.
2. Persist In Progress and arrange dispatch on the long queue after commit.
3. Notify the caller that the job was queued.

**Refused when**

- A caller without write access cannot queue the closing.
- An unsubmitted closing is refused with a prompt to submit it first.
- A pending repost through the closing end prevents generation and the user is asked to retry after processing.

**Evidence** [stock_closing_entry.py L340–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L340-L357) `StockClosingEntry.enqueue_job`; [stock_closing_entry.py L339–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L339-L339) `<module>`; [stock_closing_entry.py L276–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L276-L282) `StockClosingEntry.validate_submitted`; [stock_closing_entry.py L284–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L284-L292) `StockClosingEntry.validate_no_pending_reposts`; [stock_closing_entry.py L294–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L294-L297) `StockClosingEntry.has_pending_reposts`; [stock_closing_entry.py L330–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L330-L333) `StockClosingEntry.get_pending_reposts_message`; [utils.py L786–797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L786-L797) `check_pending_reposting`

**Tests cited** `TestStockClosingEntryDates.test_closing_balance_is_generated_only_for_submitted_entry`, `TestStockClosingEntryDates.test_closing_balance_waits_for_pending_reposts`

---

<a id="e-stk-ledger-079"></a>

### E-STK-LEDGER-079 · Regenerate the last balance

`automation` · trigger `api:erpnext.stock.doctype.stock_closing_entry.stock_closing_entry.StockClosingEntry.regenerate_closing_balance` · applies to Stock Closing Entry · confidence high

On POST require write permission and submitted state. Check the closed period lock and later closing dependency in that order. Delete the existing balance rows and invoke the usual queue method. Pending work means a submitted Queued or In Progress repost for the company dated on or before the closing end, including accounting-only work. Queueing rechecks permission, submission and pending work after deletion.

**Conditions**

- The caller uses POST with write permission on a submitted closing.
- The period check and the later-closing dependency check both pass before deletion.

**Steps**

1. Check write permission and submission.
2. Check the accounting lock and then the later closing dependency.
3. Remove linked snapshots before requesting generation again.

**Refused when**

- A caller without write access cannot regenerate a closing.
- An unsubmitted closing is refused with a prompt to submit it first.
- A covering period voucher blocks regeneration and the user is directed to cancel it first.
- A later submitted closing blocks regeneration and the user is directed to cancel that closing first.
- If the company has pending reposts through the closing end, raise `PendingRepostingError` and ask the user to retry after those requests finish.

**Porting notes**

- A subsequent queue failure relies on transactional rollback.

**Evidence** [stock_closing_entry.py L360–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L360-L366) `StockClosingEntry.regenerate_closing_balance`; [stock_closing_entry.py L359–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L359-L359) `<module>`; [stock_closing_entry.py L276–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L276-L282) `StockClosingEntry.validate_submitted`; [stock_closing_entry.py L239–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L239-L246) `StockClosingEntry.validate_later_closing_entry_for_regenerate`; [stock_closing_entry.py L248–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L248-L259) `StockClosingEntry.get_later_closing_entry`; [stock_closing_entry.py L261–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L261-L274) `StockClosingEntry.validate_closed_period_lock`; [utils.py L786–797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L786-L797) `check_pending_reposting`; [stock_closing_entry.py L340–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L340-L345) `StockClosingEntry.enqueue_job`; [stock_closing_entry.py L284–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L284-L292) `StockClosingEntry.validate_no_pending_reposts`; [stock_closing_entry.py L294–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L294-L297) `StockClosingEntry.has_pending_reposts`; [stock_closing_entry.py L330–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L330-L333) `StockClosingEntry.get_pending_reposts_message`

**Tests cited** `TestStockClosingEntryDates.test_cannot_regenerate_closing_with_later_closing`

---

<a id="e-stk-ledger-080"></a>

### E-STK-LEDGER-080 · Recheck a queued closing

`state` · trigger `called-by:prepare_closing_stock_balance` · applies to Stock Closing Entry · confidence high

On worker entry skip a closing whose stored document status is no longer 1. If reposts are pending, persist Failed, log the pending message and stop. Otherwise persist In Progress and capture the start instant. Pending work means a submitted Queued or In Progress repost for the company dated on or before the closing end, including accounting-only work.

**Conditions**

- Submission and absence of pending work are required to build.

**Evidence** [stock_closing_entry.py L420–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L420-L432) `prepare_closing_stock_balance`; [stock_closing_entry.py L448–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L448-L449) `is_submitted_closing_entry`; [stock_closing_entry.py L294–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L294-L297) `StockClosingEntry.has_pending_reposts`; [utils.py L786–797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L786-L797) `check_pending_reposting`

**Tests cited** `TestStockClosingEntryDates.test_queued_job_skips_cancelled_closing`, `TestStockClosingEntryDates.test_queued_closing_waits_for_reposts_added_after_queueing`

---

<a id="e-stk-ledger-081"></a>

### E-STK-LEDGER-081 · Publish under lock

`state` · trigger `called-by:prepare_closing_stock_balance` · applies to Stock Closing Entry · confidence high

After creating balances recheck submission under a row lock. If lost, remove balances, mark Cancelled and stop. Otherwise lock the company and mark Outdated if any company ledger row through the end was modified at or after start, or a submitted company repost through the end is Queued or In Progress. Both probes lock a matching row. Otherwise mark Completed. A build or publication exception sets Failed and logs the error. The second probe runs only when the ledger probe is negative. Both limit the locking read to one row.

**Conditions**

- The closing must still be submitted under lock before publication.
- Either a company ledger modification during generation or a pending company repost through the closing end prevents completion.

**Steps**

1. After building, lock the header and recheck submission. Remove the generated rows on cancellation.
2. Lock the company before probing for concurrent movements and pending reposts.
3. Publish Outdated if either probe finds a match and Completed otherwise. Record and log a failure if publication or generation raises an exception.

**Edge cases**

- The change probe includes cancelled ledger rows.

**Porting notes**

- There is no explicit rollback of partial output in the exception handler.

**Evidence** [stock_closing_entry.py L433–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L433-L445) `prepare_closing_stock_balance`; [stock_closing_entry.py L448–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L448-L449) `is_submitted_closing_entry`; [stock_closing_entry.py L78–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L78-L79) `lock_company_for_closing`; [stock_closing_entry.py L299–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L299-L312) `StockClosingEntry.has_ledger_changes_since`; [stock_closing_entry.py L314–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L314-L328) `StockClosingEntry.has_pending_reposts_now`

**Tests cited** `TestStockClosingEntryDates.test_closing_cancelled_while_job_runs_is_not_completed`, `TestStockClosingEntryDates.test_entry_posted_while_closing_runs_outdates_it`, `TestStockClosingEntryDates.test_closing_worker_takes_the_company_lock_before_publishing`

---

<a id="e-stk-ledger-082"></a>

### E-STK-LEDGER-082 · Choose closing rows and rates

`calculation` · trigger `called-by:StockClosingEntry.create_stock_closing_balance_entries` · applies to Stock Closing Entry, Stock Closing Balance · confidence high

Obtain company ageing queues through the end ignoring permissions. Round each aggregated quantity at Stock Closing Balance quantity precision. Skip only when both rounded quantity and cumulative value change are zero. Attach queues by key only to plain rows without dimension key or batch. Preserve value even when rounded quantity is zero. The queue lookup uses the value tuple as key and may return no queue. Apply the floating rounding method described in [E-STK-LEDGER-422](/kb/rules/e-stk-ledger-4/#e-stk-ledger-422).

**Conditions**

- A row survives when either rounded quantity or cumulative value change is nonzero.
- Attach an ageing queue only to a retained plain pair with neither dimension key nor batch. Divide value by units only if the rounded quantity is nonzero.

**Formula**

`stock_value` = floating `stock_value_difference`. `valuation_rate` = `stock_value` / `actual_qty` or zero for zero quantity.

**Evidence** [stock_closing_entry.py L368–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L368-L390) `StockClosingEntry.create_stock_closing_balance_entries`; [stock_closing_entry.py L415–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L415-L417) `set_stock_value_and_valuation_rate`

**Tests cited** `TestStockClosingBalance.test_closing_stores_stock_value_and_valuation_rate`, `TestStockClosingBalance.test_fifo_queue_consumes_lots_in_order`, `TestStockClosingBalance.test_fifo_queue_is_carried_forward_from_previous_closing`, `TestStockClosingBalance.test_previous_closing_without_fifo_queue_is_rebuilt_from_ledger`, `TestStockClosingEntry.test_zero_qty_closing_with_float_residue_keeps_value`

---

<a id="e-stk-ledger-083"></a>

### E-STK-LEDGER-083 · Persist closing snapshots

`state` · trigger `called-by:StockClosingEntry.create_stock_closing_balance_entries` · applies to Stock Closing Entry, Stock Closing Balance · confidence high

Compute closing value and rate, then save a new balance populated from the aggregate with company and parent closing. Use the closing end as posting date, current time as posting time and combine both for the timestamp. Bypass permissions.

**Conditions**

- One new record is saved per retained aggregate.

**Evidence** [stock_closing_entry.py L391–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L391-L399) `StockClosingEntry.create_stock_closing_balance_entries`

**Tests cited** `TestStockClosingEntry.test_non_administrator_can_generate_closing_balance`

---

<a id="e-stk-ledger-084"></a>

### E-STK-LEDGER-084 · Decode prepared balances

`integration` · trigger `called-by:StockClosingEntry.get_prepared_data` · applies to Stock Closing Entry, Stock Closing Balance · confidence high

Use the first attachment if any, decompress its contents as gzip, decode UTF-8 and parse JSON, then apply the framework JSON parser. Return an empty mapping without attachments.

**Conditions**

- No alternate attachment is tried on decoding failure.

**Evidence** [stock_closing_entry.py L401–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L401-L412) `StockClosingEntry.get_prepared_data`

---

<a id="e-stk-ledger-085"></a>

### E-STK-LEDGER-085 · Load opening and activity

`integration` · trigger `called-by:StockClosing.__init__` · applies to Stock Closing Entry, Stock Closing Balance · confidence high

Load inventory dimensions and the latest submitted Completed company closing ending strictly before the requested start, breaking ties by newest creation. Prepend its tagged balances and read ledger activity from the day after its end. Without it start at 1900-01-01. Include noncancelled company entries through the requested end regardless of document status.

**Conditions**

- Only the completed predecessor seeds the opening.

**Steps**

1. Find the most recent eligible completed opening for the company.
2. Include each tagged opening row before the activity stream.
3. Read through the requested end, starting immediately after the opening or at the historical lower bound.

**Evidence** [stock_closing_entry.py L453–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L453-L459) `StockClosing.__init__`; [stock_closing_entry.py L651–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L651-L665) `StockClosing.get_last_stock_closing_entry`; [stock_closing_entry.py L553–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L553-L612) `StockClosing.get_sle_entries`

**Tests cited** `TestStockClosingEntry.test_closing_includes_non_submitted_ledger_entries`, `TestStockClosingEntry.test_closing_entry_reads_previous_closing_balance`, `TestStockClosingEntry.test_chained_closing_does_not_double_count_batch_rows`

---

<a id="e-stk-ledger-086"></a>

### E-STK-LEDGER-086 · Expand closing inputs

`integration` · trigger `called-by:StockClosing.get_entries` · applies to Stock Closing Entry, Stock Closing Balance · confidence high

Add every missing inventory dimension to selected columns and order by posting timestamp alone. Apply inclusive posting date bounds, membership for lists or tuples and equality otherwise. Additional keyword filters ignore falsy values and use membership or equality. For ledger input left join bundle children by parent only on batch-tracked rows and select child batch, quantity and value change. Both opening and movement reads return dictionary rows. The closing constructor stores its extra arguments but these two calls do not forward them. The child join has no submission or cancellation filter.

**Conditions**

- Only ledger input uses the child join.

**Evidence** [stock_closing_entry.py L614–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L614-L649) `StockClosing.get_entries`; [stock_closing_entry.py L453–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L453-L459) `StockClosing.__init__`; [stock_closing_entry.py L651–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L651-L665) `StockClosing.get_last_stock_closing_entry`; [stock_closing_entry.py L553–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L553-L612) `StockClosing.get_sle_entries`

**Tests cited** `TestStockClosingEntry.test_zero_value_batch_in_joined_closing_entries`

---

<a id="e-stk-ledger-087"></a>

### E-STK-LEDGER-087 · Preserve opening granularity

`data-model` · trigger `called-by:StockClosing.get_keys` · applies to Stock Closing Entry, Stock Closing Balance · confidence high

A carried balance produces exactly one key. Decode stored dimension field names if present, otherwise use item and warehouse with batch when present, or just the pair. Read values in that field order.

**Conditions**

- The row is tagged as a carried closing balance.

**Evidence** [stock_closing_entry.py L667–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L667-L680) `StockClosing.get_keys`

**Tests cited** `TestStockClosingEntry.test_chained_closing_does_not_double_count_batch_rows`

---

<a id="e-stk-ledger-088"></a>

### E-STK-LEDGER-088 · Expand ledger dimensions

`data-model` · trigger `called-by:StockClosing.get_keys` · applies to Stock Closing Entry, Stock Closing Balance · confidence high

Always include the item and warehouse pair. Add separate keys for direct and child batches when present and one pair extension per populated dimension. With multiple populated dimensions also add one key containing all of them in configuration order.

**Conditions**

- This expansion applies to fresh movements.

**Edge cases**

- Direct and child batch keys are appended independently.

**Evidence** [stock_closing_entry.py L681–723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L681-L723) `StockClosing.get_keys`

---

<a id="e-stk-ledger-089"></a>

### E-STK-LEDGER-089 · Attribute values without double counting

`calculation` · trigger `called-by:StockClosing.get_value_difference` · applies to Stock Closing Entry, Stock Closing Balance · confidence high

For the plain pair take the ledger value change once per key and named row, returning zero for subsequent occurrences. Unnamed rows are never deduplicated. For any other field tuple use the child change when non-null, even zero, otherwise the ledger change.

**Conditions**

- Only the plain pair tracks counted names.

**Formula**

Pair contribution = ledger change or zero for a repeated named row. Other contribution = first non-null child or ledger change.

**Evidence** [stock_closing_entry.py L490–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L490-L512) `StockClosing.get_value_difference`

**Tests cited** `TestStockClosingEntry.test_batch_zero_values_in_closing_balance`, `TestStockClosingEntry.test_zero_value_batch_in_joined_closing_entries`, `TestStockClosingEntry.test_adjustment_entry_write_off_uses_ledger_basis_for_batched_item`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-090"></a>

### E-STK-LEDGER-090 · Initialize a closing group

`defaulting` · trigger `called-by:StockClosing.get_initialized_entry` · applies to Stock Closing Entry, Stock Closing Balance · confidence high

Take the child quantity if non-null, otherwise movement or, when falsy, the balance quantity. Convert to float. Seed value change and cached item group, name and stock unit. Encode the ordered field list as JSON except for plain and batch totals. Prefer the child batch when truthy and copy truthy key fields. The preferred child batch is written onto the input row before copying fields. Absent quantities become zero through floating conversion.

**Conditions**

- This is the first occurrence of a value tuple.

**Evidence** [stock_closing_entry.py L514–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L514-L551) `StockClosing.get_initialized_entry`

**Tests cited** `TestStockClosingEntry.test_reconciliation_quantity_in_closing_balance`, `TestStockClosingEntry.test_batch_zero_values_in_closing_balance`

---

<a id="e-stk-ledger-091"></a>

### E-STK-LEDGER-091 · Accumulate closing groups

`calculation` · trigger `called-by:StockClosing.get_stock_closing_entries` · applies to Stock Closing Entry, Stock Closing Balance · confidence high

Group by the tuple of values. For an existing group add child quantity when non-null or movement otherwise, and add the attributed value change. With no child quantity, a falsy movement and a non-null recorded balance, replace the quantity with that balance. Initialize missing groups instead.

**Conditions**

- An aggregate for the tuple already exists.
- Replace accumulated quantity only when child quantity is null, movement is falsy and the recorded balance is non-null.

**Porting notes**

- Different dimension fields with identical value tuples can share a group.

**Formula**

New value change = prior total + attributed contribution.

**Evidence** [stock_closing_entry.py L461–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L461-L488) `StockClosing.get_stock_closing_entries`

**Tests cited** `TestStockClosingEntry.test_reconciliation_quantity_in_closing_balance`, `TestStockClosingEntry.test_adjustment_entry_write_off_uses_ledger_basis_for_batched_item`, `TestStockClosingEntry.test_chained_closing_does_not_double_count_batch_rows`

---

<a id="e-stk-ledger-092"></a>

### E-STK-LEDGER-092 · Read opening balances

`integration` · trigger `called-by:StockClosing.get_stock_closing_balance` · applies to Stock Closing Entry, Stock Closing Balance · confidence high

Return an empty list without a previous closing. Otherwise select all columns of its balances. Use equality or membership for ordinary filters. For the dimension key recognize only the unset tuple and match null or blank. Batch mode additionally requires non-null batch and null or blank dimension key. Batch mode defaults off. Normalize dictionary arguments to a framework mapping. Only list and tuple values trigger membership for ordinary fields. Return dictionary rows without explicit sorting or a row limit.

**Conditions**

- Other dimension key filters have no effect.

**Evidence** [stock_closing_entry.py L725–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L725-L753) `StockClosing.get_stock_closing_balance`

**Tests cited** `TestStockClosingEntryDates.test_stock_balance_filters_apply_to_closing_opening`

---

<a id="e-stk-ledger-093"></a>

### E-STK-LEDGER-093 · Expose linked snapshots

`integration` · trigger `called-by:get_data` · applies to Stock Closing Entry · confidence high

The closing dashboard lists Stock Closing Balance records by their `stock_closing_entry` link to the current closing.

**Evidence** [stock_closing_entry_dashboard.py L4–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry_dashboard.py#L4-L13) `get_data`

---

<a id="e-stk-ledger-094"></a>

### E-STK-LEDGER-094 · Prune resolved requests

`automation` · trigger `called-by:RepostItemValuation.clear_old_logs` · applies to Repost Item Valuation · confidence high

Clear logs with their references only for Completed or Skipped requests created strictly before now minus the supplied days. Falsy retention defaults to 90 days. In batches of 1000 names permanently delete attached files ignoring permissions, remove linked Comment, Version, ToDo, DocShare, View Log, Document Follow and Notification Log rows, then delete the requests.

**Conditions**

- Other statuses and the boundary instant are retained.

**Evidence** [repost_item_valuation.py L92–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L92-L100) `RepostItemValuation.clear_old_logs`; [__init__.py L11–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/__init__.py#L11-L19) `<module>`; [__init__.py L22–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/__init__.py#L22-L35) `clear_logs_with_references`

**Tests cited** `TestRepostItemValuation.test_clear_old_logs`

---

<a id="e-stk-ledger-095"></a>

### E-STK-LEDGER-095 · Order request validation

`state` · trigger `validate` · applies to Repost Item Valuation · confidence high

Default only a null time to now and require a date. Clear accounting-only mode outside Transaction and reject accounting-only GL Entry before checking write access and deriving company from the transaction or warehouse. Require stock updates on sales and purchase invoices outside accounting-only mode and permit recalculation only for Transaction requests on Purchase Receipt or stock-updating Purchase Invoice. Enforce inclusive period and stock closing cutoffs and applicable accounting periods, including active affected pairs from the posting instant for perpetual inventory outside accounting-only work. Prepare existing status or Queued without writing, clear the pair for Transaction and always enable negative stock. Apply account and stock date and age freezes with their role exceptions, warning for authorized account overrides, then disable recreation outside Transaction and refuse recreation for serialized or batched candidates including active submitted voucher bundles.

**Conditions**

- The entry needs a posting date. Only null time defaults to now. Accounting-only mode requires Transaction and excludes GL Entry. Company resolution requires write access.
- Outside accounting-only mode both invoice types require stock updates. Rate recalculation requires Transaction plus a Purchase Receipt or a stock-updating Purchase Invoice.
- Apply the submitted period and protected stock closing cutoffs inclusively. The current accounting period check requires a voucher type. Later period checks require perpetual inventory, stock work and affected pairs, excluding the source number if given and applicable role exemptions.
- An authorized account freeze user gets a warning at or before the cutoff. Stock authorization exempts both the date and nonzero age restrictions.
- Only Transaction retains recreation. Reject tracked items found through voucher movements or active submitted bundles of the same voucher type and number.

**Steps**

1. Normalize posting inputs and accounting scope and reject an invalid accounting source before company resolution.
2. Check invoice stock updates, recalculation eligibility, closed periods and later transactions.
3. Prepare the processing status and reset scope-specific inputs.
4. Enforce account and stock freezes before normalizing and checking recreation.

**Settings**

- Company `accounts_frozen_till_date` sets the cutoff and `role_allowed_for_frozen_entries` identifies exceptions.
- Stock Settings `stock_frozen_upto` and `stock_auth_role` define the inclusive freeze and exception.
- Stock Settings `stock_frozen_upto_days` sets the age and `stock_auth_role` permits exceptions.

**Refused when**

- Refuse a request without a posting date and request the missing date.
- Refuse an accounting-only request against a GL Entry as an unsupported voucher type.
- Deny company resolution without write permission.
- For stock processing, reject a Sales Invoice or Purchase Invoice with stock updates off and identify the invoice.
- Refuse a recalculation request for any ineligible basis or voucher and identify Purchase Receipt and stock-updating Purchase Invoice as the eligible transaction sources.
- Reject a date through the company’s latest submitted period end and report the cutoff.
- Reject a voucher type closed in a matching enabled accounting period when the user lacks its exemption. Identify the closed period.
- Reject dates through a protected closing end and link the closing with its date.
- When a later affected voucher is closed without an exemption, raise `ClosedAccountingPeriod` and identify the starting date, voucher and period.
- On or before the account freeze, refuse users outside the designated role, including when no role is configured. Identify the company and cutoff and suggest changing the date or using an authorized user.
- When the date is frozen without a stock role exception, report the cutoff and suggest changing it or using an authorized poster.
- When the age reaches the nonzero freeze threshold without an exemption, explain the age limit and identify the setting and authorized role.
- List and reject all candidate items marked for serial or batch tracking.

**Evidence** [repost_item_valuation.py L108–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L108-L122) `RepostItemValuation.validate`; [repost_item_valuation.py L358–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L358-L359) `RepostItemValuation.validate_stock_freeze`; [repost_item_valuation.py L124–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L124-L129) `RepostItemValuation.set_default_posting_time`; [repost_item_valuation.py L131–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L131-L133) `RepostItemValuation.reset_repost_only_accounting_ledgers`; [repost_item_valuation.py L135–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L135-L146) `RepostItemValuation.validate_repost_only_accounting_ledgers`; [repost_item_valuation.py L375–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L375-L381) `RepostItemValuation.set_company`; [repost_item_valuation.py L374–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L374-L374) `<module>`; [repost_item_valuation.py L148–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L148-L158) `RepostItemValuation.validate_update_stock`; [repost_item_valuation.py L160–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L160-L166) `RepostItemValuation.validate_recalculate_valuation_rate`; [repost_item_valuation.py L168–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L168-L178) `RepostItemValuation.can_recalculate_valuation_rate`; [repost_item_valuation.py L211–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L211-L231) `RepostItemValuation.validate_period_closing_voucher`; [repost_item_valuation.py L322–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L322-L331) `RepostItemValuation.get_max_period_closing_date`; [general_ledger.py L160–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L160-L192) `validate_accounting_period`; [repost_item_valuation.py L233–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L233-L242) `RepostItemValuation.validate_period_closing_voucher`; [repost_item_valuation.py L314–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L314-L319) `RepostItemValuation.get_closing_stock_balance`; [stock_closing_entry.py L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L29-L35) `apply_unscoped_filters`; [stock_closing_entry.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L26-L26) `<module>`; [stock_closing_entry.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L38-L45) `get_closing_entry_for_closed_period`; [stock_closing_entry.py L82–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L82-L84) `<module>`; [stock_closing_entry.py L83–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L83-L84) `_get_completed_closing_entry`; [stock_closing_entry.py L87–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L87-L103) `get_completed_closing_entry`; [repost_item_valuation.py L248–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L248-L269) `RepostItemValuation.validate_later_vouchers_in_closed_period`; [repost_item_valuation.py L271–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L271-L279) `RepostItemValuation.get_item_warehouses_to_repost`; [stock_ledger.py L724–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L724-L742) `get_items_to_be_repost`; [repost_item_valuation.py L281–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L281-L312) `RepostItemValuation.get_later_voucher_in_closed_period`; [repost_item_valuation.py L383–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L383-L390) `RepostItemValuation.set_status`; [repost_item_valuation.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L102-L103) `RepostItemValuation.on_discard`; [repost_item_valuation.py L361–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L361-L366) `RepostItemValuation.reset_field_values`; [repost_item_valuation.py L333–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L333-L356) `RepostItemValuation.validate_accounts_freeze`; [user.py L465–481](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/user.py#L465-L481) `get_users_with_role`; [stock_ledger_entry.py L453–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L453-L467) `check_stock_frozen_date`; [stock_ledger_entry.py L482–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L482-L493) `throw_stock_freeze_error`; [stock_ledger_entry.py L469–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L469-L479) `check_stock_frozen_date`; [repost_item_valuation.py L244–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L244-L246) `RepostItemValuation.reset_recreate_stock_ledgers`; [repost_item_valuation.py L180–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L180-L209) `RepostItemValuation.validate_recreate_stock_ledgers`; [__init__.py L79–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L79-L90) `is_perpetual_inventory_enabled`

**Tests cited** `TestRepostItemValuation.test_repost_refused_inside_stock_freeze`

**Audit** round 1: inaccurate, then corrected

---

<a id="e-stk-ledger-096"></a>

### E-STK-LEDGER-096 · Default repost instant

`defaulting` · trigger `validate` · applies to Repost Item Valuation · confidence high

Only a null posting time is replaced by the current time. The posting date has no such fallback.

**Conditions**

- Null time triggers defaulting and a falsy date fails.

**Refused when**

- Refuse a request without a posting date and request the missing date.

**Evidence** [repost_item_valuation.py L124–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L124-L129) `RepostItemValuation.set_default_posting_time`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-097"></a>

### E-STK-LEDGER-097 · Restrict accounting scope

`validation` · trigger `validate` · applies to Repost Item Valuation · confidence high

Clear the accounting-only switch for nontransaction requests. When still enabled reject GL Entry as a source because there are no stock movements from which to rebuild the accounting entries.

**Conditions**

- The switch remains enabled only for Transaction.

**Refused when**

- Refuse an accounting-only request against a GL Entry as an unsupported voucher type.

**Evidence** [repost_item_valuation.py L131–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L131-L133) `RepostItemValuation.reset_repost_only_accounting_ledgers`; [repost_item_valuation.py L135–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L135-L146) `RepostItemValuation.validate_repost_only_accounting_ledgers`

---

<a id="e-stk-ledger-098"></a>

### E-STK-LEDGER-098 · Require stock-updating invoices

`validation` · trigger `validate` · applies to Repost Item Valuation · confidence high

When the type is Sales Invoice or Purchase Invoice and processing is not accounting only, read the referenced invoice’s stock switch. Other types bypass this check.

**Conditions**

- The voucher is a Sales Invoice or Purchase Invoice and the request includes stock processing.
- The referenced invoice must have `update_stock` enabled.

**Refused when**

- A falsy switch prevents reposting and the error links the invoice with stock updates disabled.

**Evidence** [repost_item_valuation.py L148–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L148-L158) `RepostItemValuation.validate_update_stock`

---

<a id="e-stk-ledger-099"></a>

### E-STK-LEDGER-099 · Limit valuation recalculation

`validation` · trigger `validate` · applies to Repost Item Valuation · confidence high

Only transaction requests for a Purchase Receipt or for a Purchase Invoice with stock updating enabled qualify for rate recalculation. Without the recalculation flag this check is skipped.

**Conditions**

- The request asks for `recalculate_valuation_rate`.
- The basis must be Transaction and the source must be a Purchase Receipt or a stock-updating Purchase Invoice.

**Refused when**

- Refuse a recalculation request for any ineligible basis or voucher and identify Purchase Receipt and stock-updating Purchase Invoice as the eligible transaction sources.

**Evidence** [repost_item_valuation.py L160–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L160-L166) `RepostItemValuation.validate_recalculate_valuation_rate`; [repost_item_valuation.py L168–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L168-L178) `RepostItemValuation.can_recalculate_valuation_rate`

**Tests cited** `TestRepostItemValuation.test_recalculate_valuation_rate_for_purchase_receipt`, `TestRepostItemValuation.test_recalculate_valuation_rate_not_allowed_for_stock_entry`

---

<a id="e-stk-ledger-100"></a>

### E-STK-LEDGER-100 · Protect tracking during recreation

`validation` · trigger `validate` · applies to Repost Item Valuation · confidence high

Clear recreation outside Transaction during validation. When enabled, collect voucher repost items plus distinct items from submitted noncancelled bundles matching type and number, including when ledger rows are absent. The validator itself uses the selected item if called directly in pair mode. Voucher pair discovery requires both type and number and groups matching ledger rows by item and warehouse in ascending creation order without filtering cancellation or submission.

**Conditions**

- Validation retains movement recreation only for Transaction requests.
- With recreation enabled any serial- or batch-tracked candidate blocks the operation.
- Bundle evidence must match both voucher identifiers and be submitted and noncancelled.

**Refused when**

- List and reject all candidate items marked for serial or batch tracking.

**Evidence** [repost_item_valuation.py L244–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L244-L246) `RepostItemValuation.reset_recreate_stock_ledgers`; [repost_item_valuation.py L180–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L180-L209) `RepostItemValuation.validate_recreate_stock_ledgers`; [stock_ledger.py L724–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L724-L742) `get_items_to_be_repost`

---

<a id="e-stk-ledger-101"></a>

### E-STK-LEDGER-101 · Check period vouchers

`validation` · trigger `validate` · applies to Repost Item Valuation · confidence high

Find the greatest submitted period end for the company. A missing maximum permits the request to continue. If a voucher type is present also pass company, posting date and type to accounting period validation. For a matching enabled company period closing this type on the posting date inclusive, require the first result’s nonempty exempt role among the user’s roles. The query is unordered.

**Conditions**

- The closing cutoff is inclusive.

**Refused when**

- Refuse dates on or before the maximum end and give that date.
- Reject creation or cancellation of accounting movements in the identified closed period.

**Evidence** [repost_item_valuation.py L211–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L211-L231) `RepostItemValuation.validate_period_closing_voucher`; [repost_item_valuation.py L322–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L322-L331) `RepostItemValuation.get_max_period_closing_date`; [general_ledger.py L160–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L160-L192) `validate_accounting_period`

---

<a id="e-stk-ledger-102"></a>

### E-STK-LEDGER-102 · Check protected stock closing

`validation` · trigger `validate` · applies to Repost Item Valuation · confidence high

For the request company, find the latest submitted Completed company-wide stock closing ending by the last submitted period closing cutoff. Refuse a posting date through that stock closing’s end. Without an eligible closing or with a later posting date this check passes.

**Conditions**

- The returned closing is named and covers the requested date.

**Refused when**

- Reject reposting through the closing and link the closing with its date.

**Evidence** [repost_item_valuation.py L233–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L233-L242) `RepostItemValuation.validate_period_closing_voucher`; [repost_item_valuation.py L314–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L314-L319) `RepostItemValuation.get_closing_stock_balance`; [stock_closing_entry.py L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L29-L35) `apply_unscoped_filters`; [stock_closing_entry.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L26-L26) `<module>`; [stock_closing_entry.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L38-L45) `get_closing_entry_for_closed_period`; [stock_closing_entry.py L82–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L82-L84) `<module>`; [stock_closing_entry.py L83–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L83-L84) `_get_completed_closing_entry`; [stock_closing_entry.py L87–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L87-L103) `get_completed_closing_entry`

**Tests cited** `TestRepostItemValuation.test_repost_item_valuation_for_closing_stock_balance`, `TestStockClosingEntryDates.test_reposting_ignores_completed_draft_closing`

---

<a id="e-stk-ledger-103"></a>

### E-STK-LEDGER-103 · Guard subsequent accounting postings

`validation` · trigger `validate` · applies to Repost Item Valuation · confidence high

Skip accounting-only requests and companies without perpetual inventory. Transaction requests use distinct repost item and warehouse pairs, others use a complete supplied pair. Skip empty sets and check the remaining pairs for a conflicting voucher. Voucher pair discovery requires both type and number and groups matching ledger rows by item and warehouse in ascending creation order without filtering cancellation or submission. Use the request-local company cache of the perpetual inventory switch, defaulting a falsy setting to zero. A missing company selects the test company in tests and the default company otherwise.

**Conditions**

- Perpetual inventory is active, stock is involved and at least one pair exists.

**Settings**

- Company `enable_perpetual_inventory` enables this accounting check or replay.

**Refused when**

- Reject a conflict with `ClosedAccountingPeriod`, identifying start date, voucher and period.

**Evidence** [repost_item_valuation.py L248–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L248-L269) `RepostItemValuation.validate_later_vouchers_in_closed_period`; [repost_item_valuation.py L271–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L271-L279) `RepostItemValuation.get_item_warehouses_to_repost`; [stock_ledger.py L724–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L724-L742) `get_items_to_be_repost`; [__init__.py L79–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L79-L90) `is_perpetual_inventory_enabled`

**Tests cited** `TestRepostItemValuation.test_backdated_entry_refused_when_later_voucher_in_closed_period`

---

<a id="e-stk-ledger-104"></a>

### E-STK-LEDGER-104 · Find closed downstream vouchers

`integration` · trigger `called-by:RepostItemValuation.get_later_voucher_in_closed_period` · applies to Repost Item Valuation · confidence high

Select one noncancelled company ledger row at or after the combined posting timestamp matching a supplied pair. Join enabled company accounting periods containing its date inclusively and closed document rows matching its type. Exclude periods whose exempt role, defaulting to blank, is among the user’s roles. If a source number exists exclude that number regardless of type.

**Conditions**

- No ordering determines which conflict is returned.

**Evidence** [repost_item_valuation.py L281–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L281-L312) `RepostItemValuation.get_later_voucher_in_closed_period`

**Tests cited** `TestRepostItemValuation.test_backdated_entry_refused_when_later_voucher_in_closed_period`

---

<a id="e-stk-ledger-105"></a>

### E-STK-LEDGER-105 · Apply company account freeze

`permission` · trigger `validate` · applies to Repost Item Valuation · confidence high

Without a freeze date or after that date no restriction applies. On or before the date, warn and continue only if a modifier role exists and includes this user. Resolve distinct enabled users by matching role assignment parent to user name, excluding Administrator.

**Conditions**

- The account cutoff exists and covers the posting.

**Settings**

- Company `accounts_frozen_till_date` sets the cutoff and `role_allowed_for_frozen_entries` identifies exceptions.

**Refused when**

- On or before the account freeze, refuse users outside the designated role, including when no role is configured. Identify the company and cutoff and suggest changing the date or using an authorized user.

**Edge cases**

- An authorized user sees a warning about the effect on frozen accounts and can proceed.

**Evidence** [repost_item_valuation.py L333–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L333-L356) `RepostItemValuation.validate_accounts_freeze`; [user.py L465–481](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/user.py#L465-L481) `get_users_with_role`

**Tests cited** `TestRepostItemValuation.test_account_freeze_validation`

---

<a id="e-stk-ledger-106"></a>

### E-STK-LEDGER-106 · Normalize repost inputs

`defaulting` · trigger `validate` · applies to Repost Item Valuation · confidence high

Clear item and warehouse for Transaction and retain them otherwise. Always enable negative stock, even when the incoming choice was off.

**Conditions**

- Only Transaction clears the pair.

**Evidence** [repost_item_valuation.py L361–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L361-L366) `RepostItemValuation.reset_field_values`

---

<a id="e-stk-ledger-107"></a>

### E-STK-LEDGER-107 · Derive company with write access

`permission` · trigger `api:erpnext.stock.doctype.repost_item_valuation.repost_item_valuation.RepostItemValuation.set_company` · applies to Repost Item Valuation · confidence high

Require write permission. For a transaction copy the cached voucher company. Otherwise use the cached warehouse company if a warehouse is set and leave the existing company alone when absent.

**Conditions**

- A warehouse is used only outside Transaction.

**Refused when**

- Deny company resolution without write permission.

**Evidence** [repost_item_valuation.py L375–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L375-L381) `RepostItemValuation.set_company`; [repost_item_valuation.py L374–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L374-L374) `<module>`

---

<a id="e-stk-ledger-108"></a>

### E-STK-LEDGER-108 · Choose request status

`state` · trigger `called-by:RepostItemValuation.set_status` · applies to Repost Item Valuation · confidence high

Use the supplied nonempty status, then existing status, then Queued. Persist by default unless write is false. Discard explicitly persists Cancelled.

**Conditions**

- The fallback requires both status inputs to be falsy.

**Evidence** [repost_item_valuation.py L383–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L383-L390) `RepostItemValuation.set_status`; [repost_item_valuation.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L102-L103) `RepostItemValuation.on_discard`

---

<a id="e-stk-ledger-109"></a>

### E-STK-LEDGER-109 · Clear progress on cancellation or deletion

`state` · trigger `on_cancel` · applies to Repost Item Valuation · confidence high

On cancellation or trash, force-delete files attached to this request’s `reposting_data_file` field ignoring permissions. Clear the saved link when populated and leave unrelated attachments untouched.

**Conditions**

- Only files matching document type, name and field qualify.

**Evidence** [repost_item_valuation.py L368–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L368-L369) `RepostItemValuation.on_cancel`; [repost_item_valuation.py L371–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L371-L372) `RepostItemValuation.on_trash`; [repost_item_valuation.py L392–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L392-L397) `RepostItemValuation.clear_attachment`; [repost_item_valuation.py L756–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L756-L765) `get_reposting_data_file_names`

**Tests cited** `TestRepostItemValuation.test_remove_attached_file`, `TestRepostItemValuation.test_clear_attachment_skips_referenced_data_file`

---

<a id="e-stk-ledger-110"></a>

### E-STK-LEDGER-110 · Invalidate on submission

`automation` · trigger `on_submit` · applies to Repost Item Valuation · confidence high

On submission mark submitted Completed stock closings for the company ending on or after the posting date Outdated. Lock matching rows for update and skip locked rows. Run the repost immediately only in tests when neither suppression flag is set. The separate immediate method calls the worker directly.

**Conditions**

- Invalidation precedes the test guards. Only lockable submitted Completed closings within the cutoff are changed.
- Immediate submission processing requires tests with both `dont_run_in_test` and `dont_execute_stock_reposts` off.

**Evidence** [repost_item_valuation.py L399–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L399-L416) `RepostItemValuation.on_submit`; [repost_item_valuation.py L105–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L105-L106) `RepostItemValuation.repost_now`; [stock_closing_entry.py L48–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L48-L63) `mark_closing_entries_outdated`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-111"></a>

### E-STK-LEDGER-111 · Block cancellation during processing

`validation` · trigger `before_cancel` · applies to Repost Item Valuation · confidence high

Before cancellation check the request status. Only Queued or In Progress prevents cancellation, without inspecting the referenced document.

**Conditions**

- The request is being cancelled while Queued or In Progress.

**Refused when**

- When the request is Queued or In Progress, refuse cancellation, explain that work is pending and ask the user to retry in an hour.

**Evidence** [repost_item_valuation.py L418–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L418-L419) `RepostItemValuation.before_cancel`; [repost_item_valuation.py L421–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L421-L427) `RepostItemValuation.check_pending_repost_against_cancelled_transaction`

**Tests cited** `TestRepostItemValuation.test_prevention_of_cancelled_transaction_riv`

---

<a id="e-stk-ledger-112"></a>

### E-STK-LEDGER-112 · Restart saved failures

`state` · trigger `api:erpnext.stock.doctype.repost_item_valuation.repost_item_valuation.RepostItemValuation.restart_reposting` · applies to Repost Item Valuation · confidence high

On POST reload from storage before checking write permission. For a submitted Failed request set Queued, zero both indices, repost count, total vouchers and posted count, clear distinct pairs, saved work and attachments, then update the database directly. Delete progress-field attachments forcibly ignoring permissions and clear the file link if populated. The reset does not explicitly clear the error log.

**Conditions**

- The caller uses POST and must have write access after the document has been reloaded.
- The stored document status must equal 1 and processing status must be Failed.

**Steps**

1. Reload the persisted request before authorizing the change and checking its submitted failure state.
2. Clear saved work, indices, counters, pair state and attached progress.
3. Persist the reset request as Queued.

**Refused when**

- Refuse a caller without write access.
- Refuse any other stored state and explain the submitted failure requirement.

**Evidence** [repost_item_valuation.py L430–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L430-L445) `RepostItemValuation.restart_reposting`; [repost_item_valuation.py L429–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L429-L429) `<module>`; [repost_item_valuation.py L368–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L368-L369) `RepostItemValuation.on_cancel`; [repost_item_valuation.py L371–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L371-L372) `RepostItemValuation.on_trash`; [repost_item_valuation.py L392–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L392-L397) `RepostItemValuation.clear_attachment`; [repost_item_valuation.py L756–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L756-L765) `get_reposting_data_file_names`

**Tests cited** `TestRepostItemValuation.test_restart_only_failed_reposts`, `TestRepostItemValuation.test_restart_checks_the_saved_status`, `TestStockClosingEntryDates.test_restarted_repost_outdates_closing_made_while_it_failed`

---

<a id="e-stk-ledger-113"></a>

### E-STK-LEDGER-113 · Restart selected failures

`automation` · trigger `api:erpnext.stock.doctype.repost_item_valuation.repost_item_valuation.bulk_restart_reposting` · applies to Repost Item Valuation · confidence high

On POST require type-level write permission before parsing the JSON list or reading any request. Load each name, invoke restart only for Failed entries, skip all others and display a completion notice. Each restart rechecks the stored state and document write permission. An exception can interrupt the batch before the notice.

**Conditions**

- Only Failed entries reach individual restart.

**Refused when**

- Deny the batch before loading names when write access is missing.
- Refuse a caller without write access.
- Refuse any other stored state and explain the submitted failure requirement.

**Evidence** [repost_item_valuation.py L582–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L582-L595) `bulk_restart_reposting`; [repost_item_valuation.py L581–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L581-L581) `<module>`; [repost_item_valuation.py L430–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L430-L445) `RepostItemValuation.restart_reposting`; [repost_item_valuation.py L429–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L429-L429) `<module>`; [repost_item_valuation.py L368–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L368-L369) `RepostItemValuation.on_cancel`; [repost_item_valuation.py L371–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L371-L372) `RepostItemValuation.on_trash`; [repost_item_valuation.py L392–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L392-L397) `RepostItemValuation.clear_attachment`; [repost_item_valuation.py L756–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L756-L765) `get_reposting_data_file_names`

**Tests cited** `TestRepostItemValuation.test_restart_only_failed_reposts`

---

<a id="e-stk-ledger-114"></a>

### E-STK-LEDGER-114 · Skip redundant accounting work

`state` · trigger `called-by:RepostItemValuation.skipped_similar_reposts` · applies to Repost Item Valuation · confidence high

For accounting-only deduplication find submitted Queued transaction accounting requests matching voucher type and number with a reference. Mark each Skipped only when its referenced request is Completed. Other reference states leave work queued.

**Conditions**

- Accounting-only processing bypasses pair deduplication.

**Evidence** [repost_item_valuation.py L447–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L447-L467) `RepostItemValuation.skipped_similar_reposts`; [repost_item_valuation.py L469–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L469-L475) `RepostItemValuation.deduplicate_similar_repost`

---

<a id="e-stk-ledger-115"></a>

### E-STK-LEDGER-115 · Skip covered later work

`state` · trigger `called-by:RepostItemValuation.deduplicate_similar_repost` · applies to Repost Item Valuation · confidence high

After completion, accounting-only work marks submitted Queued accounting-only Transaction requests for the same voucher type and number Skipped only when a reference is set and its request is Completed. It then returns. Otherwise only Item and Warehouse work proceeds. For item and warehouse requests mark other submitted Queued requests for the same pair and basis Skipped only if their combined posting time is strictly later and they were created no later than this run’s start, defaulting to now. If a saved coverage boundary exists for the pair require the later request to have `skip_unchanged_entries` equal to 1 and a posting instant strictly earlier than the boundary. An absent boundary adds no limit.

**Conditions**

- The scheduler deduplicates after completion. The accounting branch requires a matching queued submitted accounting transaction with a reference to a Completed request.
- The candidate is a different submitted Queued request for the same pair and basis, strictly later in posting time and created by the start cutoff.
- When the pair has a coverage end, the candidate allows unchanged entries to be skipped and posts before that end.

**Evidence** [repost_item_valuation.py L477–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L477-L502) `RepostItemValuation.deduplicate_similar_repost`; [repost_item_valuation.py L504–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L504-L505) `RepostItemValuation.get_item_wh_reposted_till`; [repost_item_valuation.py L507–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L507-L508) `RepostItemValuation.get_repost_started_at`; [stock_ledger.py L578–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L578-L581) `get_reposted_till_condition`; [repost_item_valuation.py L447–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L447-L467) `RepostItemValuation.skipped_similar_reposts`; [repost_item_valuation.py L469–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L469-L475) `RepostItemValuation.deduplicate_similar_repost`; [repost_item_valuation.py L1010–1023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1010-L1023) `_execute_reposting_entry`

**Tests cited** `TestRepostItemValuation.test_later_repost_is_skipped_only_after_a_completed_repost`, `TestRepostItemValuation.test_repost_queued_after_start_is_not_skipped`, `TestRepostItemValuation.test_resumed_repost_keeps_its_first_start_time`, `TestRepostItemValuation.test_deduplication`, `TestRepostItemValuation.test_repost_covering_earlier_date_is_not_skipped`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-116"></a>

### E-STK-LEDGER-116 · Decide whether to combine work

`state` · trigger `called-by:RepostItemValuation.merge_queued_item_reposts` · applies to Repost Item Valuation · confidence high

Merge only fresh Item and Warehouse work without a saved list, progress file, landed cost or accounting-only flag. Require parallel processing off and no submitted Failed company pair request containing more than one saved row. Take at most 500 other submitted Queued company pair requests created by the run start, ordered by combined posting instant then creation. Exclude the same pair even if its date differs. Require matching negative stock, zero rate and skip-unchanged flags, and exclude landed cost, rate recalculation, recreation and accounting-only candidates. If any qualify, persist JSON containing the current request first then each selected request, with pair, posting date, time, combined instant and request name. Otherwise leave the list unchanged.

**Conditions**

- The request is for an item and warehouse with no work list, progress file, landed cost or accounting-only flag.
- Parallel processing is disabled and the company has no submitted Failed pair request carrying multiple saved pairs.
- Only other submitted Queued item and warehouse requests in the same company with a different pair and created by the start cutoff qualify.
- Negative permission, zero-rate permission and unchanged-entry skipping must agree.
- Exclude landed cost, valuation recalculation, recreation and accounting-only requests.

**Settings**

- Stock Reposting Settings `enable_parallel_reposting` disables merging.

**Evidence** [repost_item_valuation.py L514–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L514-L528) `RepostItemValuation.merge_queued_item_reposts`; [repost_item_valuation.py L530–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L530-L539) `RepostItemValuation.can_merge_queued_item_reposts`; [repost_item_valuation.py L598–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L598-L610) `has_failed_merged_repost`; [repost_item_valuation.py L613–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L613-L638) `get_mergeable_item_reposts`; [repost_item_valuation.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L50-L50) `<module>`; [repost_item_valuation.py L641–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L641-L649) `get_repost_item`; [repost_item_valuation.py L507–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L507-L508) `RepostItemValuation.get_repost_started_at`

**Tests cited** `TestRepostItemValuation.test_queued_item_reposts_are_merged_into_one_pass`, `TestRepostItemValuation.test_queued_item_reposts_are_not_merged_after_a_merged_repost_fails`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-117"></a>

### E-STK-LEDGER-117 · Select compatible queued requests

`integration` · trigger `called-by:get_mergeable_item_reposts` · applies to Repost Item Valuation · confidence high

Take at most 500 other submitted Queued company pair requests created by the run start, ordered by combined posting instant then creation. Exclude the same pair even if its date differs. Require matching negative stock, zero rate and skip-unchanged flags, and exclude landed cost, rate recalculation, recreation and accounting-only candidates. Use now when the run start is unavailable. There is no lower bound on candidate posting time.

**Conditions**

- Only other submitted Queued item and warehouse requests in the same company with a different pair and created by the start cutoff qualify.
- Negative permission, zero-rate permission and unchanged-entry skipping must agree.
- Exclude landed cost, valuation recalculation, recreation and accounting-only requests.

**Evidence** [repost_item_valuation.py L613–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L613-L638) `get_mergeable_item_reposts`; [repost_item_valuation.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L50-L50) `<module>`; [repost_item_valuation.py L507–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L507-L508) `RepostItemValuation.get_repost_started_at`

**Tests cited** `TestRepostItemValuation.test_queued_item_reposts_are_merged_into_one_pass`, `TestRepostItemValuation.test_earlier_repost_of_same_item_wh_is_not_merged`

---

<a id="e-stk-ledger-118"></a>

### E-STK-LEDGER-118 · Identify and finish merged members

`state` · trigger `called-by:RepostItemValuation.get_item_reposts` · applies to Repost Item Valuation · confidence high

Decode the saved item list only using it when longer than one. Otherwise reconstruct a singleton with item, warehouse, date, time, combined instant and request name. For pair work mark only members after the first that remain Queued as Skipped. Other statuses remain unchanged.

**Conditions**

- Skipping requires pair basis and additional members.

**Evidence** [repost_item_valuation.py L541–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L541-L547) `RepostItemValuation.get_item_reposts`; [repost_item_valuation.py L641–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L641-L649) `get_repost_item`; [repost_item_valuation.py L549–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L549-L559) `RepostItemValuation.skip_merged_reposts`

**Tests cited** `TestRepostItemValuation.test_queued_item_reposts_are_merged_into_one_pass`, `TestRepostItemValuation.test_transfer_target_queued_before_the_transfer_is_reposted_once`

---

<a id="e-stk-ledger-119"></a>

### E-STK-LEDGER-119 · Refresh source valuation rates

`integration` · trigger `called-by:RepostItemValuation._recalculate_valuation_rate` · applies to Repost Item Valuation · confidence high

Load the source voucher and, for an internal supplier, set sales incoming rates for transfer first. Invoke voucher valuation recalculation and persist each resulting item valuation rate separately. The worker calls this before recreation for flagged Purchase Receipts and Purchase Invoices, even on the accounting-only path. The preparatory sales rates are in-memory inputs. Persist only each item valuation rate after [E-STK-LEDGER-481](/kb/rules/e-stk-ledger-5/#e-stk-ledger-481) through [E-STK-LEDGER-484](/kb/rules/e-stk-ledger-5/#e-stk-ledger-484).

**Conditions**

- The request targets Purchase Receipt or Purchase Invoice with recalculation enabled. Only internal suppliers receive preliminary sales pricing.

**Evidence** [repost_item_valuation.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L561-L568) `RepostItemValuation._recalculate_valuation_rate`; [repost_item_valuation.py L674–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L674-L682) `repost`

**Tests cited** `TestRepostItemValuation.test_recalculate_valuation_rate_for_purchase_receipt`, `TestRepostItemValuation.test_recalculate_valuation_rate_skips_later_vouchers`

---

<a id="e-stk-ledger-120"></a>

### E-STK-LEDGER-120 · Rebuild transaction movements

`posting` · trigger `called-by:RepostItemValuation.recreate_stock_ledger_entries` · applies to Repost Item Valuation · confidence high

For a transaction with recreation enabled, write source document status 2 and update its stock ledger allowing negative stock. Then write status 1 and repeat the ledger update with the same permission. Other requests do nothing. The voucher determines the actual stock movements. This routine assigns no debit or credit roles.

**Conditions**

- Transaction basis and `recreate_stock_ledgers` are both required.

**Porting notes**

- Source status is changed directly without a local restoration handler.

**Evidence** [repost_item_valuation.py L570–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L570-L578) `RepostItemValuation.recreate_stock_ledger_entries`; [repost_item_valuation.py L674–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L674-L682) `repost`

**Audit** round 1: inaccurate, then corrected

---
