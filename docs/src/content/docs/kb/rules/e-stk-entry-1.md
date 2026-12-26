---
title: "E-STK-ENTRY: rules 001 to 120"
description: "Rule catalogue for Stock entry, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Stock entry](/kb/inventory/e-stk-entry/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-entry-001"></a>

### E-STK-ENTRY-001 · Numeric conventions and quantity tolerance

`calculation` · trigger `called-by:validate_finished_good_consumption` · applies to Stock Entry · confidence high

Throughout these rules, framework floating conversion removes commas from strings and gives zero for null or failed conversions. Only an explicit precision invokes rounding. Quantity tolerance is one unit at that precision.

**Conditions**

- The caller supplies precision for rounding or tolerance.

**Steps**

1. Legacy rounding scales by 10 raised to precision and rounds to 8 decimals. Round to nearest integer with exact halves going to even at zero precision and toward positive infinity otherwise, then unscale.
2. Modern banker rounding scales the magnitude, rounds to 12 decimals and uses nearest even. Treat distances from a half below scaled magnitude times 2 raised to negative 52 as ties if this threshold is below half. Restore sign and scale.
3. Commercial rounding adds one representable spacing away from zero before nearest rounding unless that spacing reaches a quarter step for finite input, when the exact binary value is rounded in decimal with ties away from zero. Both modern methods preserve zero.

**Settings**

- System Settings `rounding_method` supplies the method unless overridden. Legacy banker rounding is the fallback.

**Refused when**

- An unknown rounding method stops processing and identifies the unsupported method.

**Formula**

Tolerance = 1 / 10^precision.

**Evidence** [stock_entry.py L152–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L152-L155) `_qty_tolerance`; [data.py L1123–1165](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1165) `flt`; [data.py L1242–1261](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1261) `rounded`; [data.py L1263–1280](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1280) `_bankers_rounding_legacy`; [data.py L1282–1314](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1314) `_round_away_from_zero`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

---

<a id="e-stk-entry-002"></a>

### E-STK-ENTRY-002 · Output cost classification

`data-model` · trigger `called-by:set_basic_rate` · applies to Stock Entry · confidence high

Deduct the row value from finished output cost if its valuation mode is Manual or Valuation Rate, or if it has a secondary type without a bill secondary link. Other rows fail this classification.

**Conditions**

- The caller is separating output costs.

**Evidence** [stock_entry.py L115–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L115-L124) `is_costed_out_of_finished_item`

**Tests cited** `TestStockEntry.test_manufacture_entry_with_valuation_rate_secondary_item`, `TestStockEntry.test_manufacture_entry_with_manual_secondary_item`, `TestStockEntry.test_repack_entry_with_valuation_rate_secondary_item`

---

<a id="e-stk-entry-003"></a>

### E-STK-ENTRY-003 · Nested output yields

`calculation` · trigger `called-by:get_sub_assembly_component_cost` · applies to Stock Entry · confidence high

For a bill and company request secondary outputs from subassemblies for one finished unit. Sum numeric quantities by returned row name with zero starting balances.

**Conditions**

- A bill and company are supplied.

**Porting notes**

- Cache within the request.

**Formula**

Unit yield per row = sum of nested quantities.

**Evidence** [stock_entry.py L128–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L128-L134) `get_sub_assembly_secondary_qty`

---

<a id="e-stk-entry-004"></a>

### E-STK-ENTRY-004 · Secondary identity

`data-model` · trigger `called-by:get_used_secondary_items` · applies to Stock Entry · confidence high

Group by `bom_secondary_item` whenever present. Otherwise pair item code with secondary type, substituting Scrap for a missing type under Valuation Rate and empty text for other missing types.

**Conditions**

- A secondary output needs an identity.

**Evidence** [stock_entry.py L137–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L137-L149) `get_secondary_item_key`

**Tests cited** `TestStockEntry.test_manufacture_entry_with_same_item_secondary_types`, `TestStockEntry.test_secondary_item_cost_allocation_with_split_rows`

---

<a id="e-stk-entry-005"></a>

### E-STK-ENTRY-005 · Indivisible unit selection

`data-model` · trigger `called-by:get_component_stock_qty` · applies to Stock Entry · confidence high

Read both cached unit restrictions as integers. If the stock unit requires integers and either the entered unit does not or the factor is below one, return stock quantity and one. Otherwise return entered quantity and factor for an integer entered unit, or no pair.

**Conditions**

- The caller needs a whole-unit split.

**Settings**

- UOM `must_be_whole_number` controls each unit independently.

**Evidence** [stock_entry.py L158–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L158-L167) `get_whole_number_units`

---

<a id="e-stk-entry-006"></a>

### E-STK-ENTRY-006 · Pick list quantity binding

`state` · trigger `__init__` · applies to Stock Entry · confidence high

After base initialization configure the status updater to join Stock Entry Detail through `pick_list_item` and feed its `transfer_qty` into Pick List Item `transferred_qty`. The controller also enables booking expenses added to stock.

**Evidence** [stock_entry.py L266–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L266-L276) `StockEntry.__init__`

---

<a id="e-stk-entry-007"></a>

### E-STK-ENTRY-007 · Subcontract reference family

`data-model` · trigger `__init__` · applies to Stock Entry · confidence high

A purchase order takes precedence and selects Purchase Order Item Supplied through `po_detail`. Otherwise an inward order selects Subcontracting Inward Order Received Item through `scio_detail`. All other entries use Subcontracting Order Supplied Item through `sco_rm_detail`. Store the corresponding order type and header link field with that choice.

**Evidence** [stock_entry.py L277–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L277-L303) `StockEntry.__init__`

---

<a id="e-stk-entry-008"></a>

### E-STK-ENTRY-008 · Bin snapshot

`defaulting` · trigger `onload,before_print` · applies to Stock Entry · confidence high

On load and after base print preparation, overwrite each row’s projected, actual and reserved quantities with the corresponding Bin sums for its item and source warehouse, falling back to target. Missing warehouses and null sums give zero. No child warehouses or company total are included.

**Evidence** [stock_entry.py L305–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L305-L306) `StockEntry.onload`; [stock_entry.py L308–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L308-L310) `StockEntry.before_print`; [stock_entry.py L312–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L312-L314) `StockEntry.update_items_from_bin_details`; [get_item_details.py L1944–1971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1944-L1971) `_get_bin_details`

---

<a id="e-stk-entry-009"></a>

### E-STK-ENTRY-009 · Reserved subcontract inputs

`defaulting` · trigger `before_insert` · applies to Stock Entry · confidence high

Before insertion populate serial and batch choices from reservations only for a linked Subcontracting Order whose cached `reserve_stock` flag is enabled. Otherwise leave selections alone.

**Conditions**

- A subcontracting order exists and reserves stock.

**Evidence** [stock_entry.py L316–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L316-L320) `StockEntry.before_insert`

---

<a id="e-stk-entry-010"></a>

### E-STK-ENTRY-010 · Choose putaway destinations

`defaulting` · trigger `before_validate` · applies to Stock Entry · confidence high

For enabled Material Receipt or Material Transfer with rows, resolve missing factors and treat a row as pending if either entered quantity or its unrounded stock equivalent rounds positive at its field precision. Preserve rows without item or demand and rows without applicable rules, preferring target then source then generic warehouse. Cache enabled company and item rules ordered by ascending priority then descending capacity, exclude source and rank positive vacancies by ascending priority then descending vacancy.

**Conditions**

- There are rows and `apply_putaway_rule` is enabled for either specified purpose.

**Formula**

Vacancy = maximum of zero and stock capacity less today’s stock balance.

**Evidence** [stock_entry.py L322–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L322-L334) `StockEntry.before_validate`; [putaway_rule.py L172–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L172-L245) `_apply_putaway_rule`; [putaway_rule.py L360–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L360-L371) `get_item_putaway_rules`; [putaway_rule.py L374–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L374-L383) `select_vacant_rules`

---

<a id="e-stk-entry-011"></a>

### E-STK-ENTRY-011 · Split putaway quantities

`calculation` · trigger `before_validate` · applies to Stock Entry · confidence high

For [E-STK-ENTRY-010](/kb/rules/e-stk-entry-1/#e-stk-entry-010) allocate the lesser of remaining stock demand and vacancy, divide by factor and floor for whole entered units, recomputing stock use. Skip zero shares. Append unnamed renumbered copies with target and both quantities, reducing both demands and shared space. Replace rows and split bundles only for a nonempty result differing in count or sorted item, target, stock quantity or serial content, retaining original bundles without client sync.

**Conditions**

- Putaway has been requested and eligible rules have been selected.

**Refused when**

- If individually rounded allocations summed and rounded again fall short of the rounded original stock amount after filling demand, reject and explain the shortfall.
- On submission refuse unplaced demand, including completely full destinations, and identify affected items and quantities. Before submission unplaced demand produces a warning.

**Formula**

Stock allocated per split = entered allocation × conversion factor.

**Evidence** [stock_entry.py L322–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L322-L334) `StockEntry.before_validate`; [putaway_rule.py L247–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L247-L301) `_apply_putaway_rule`; [putaway_rule.py L304–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L304-L312) `validate_rounding_shortfall`; [putaway_rule.py L315–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L315-L352) `_items_changed`; [putaway_rule.py L386–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L386-L394) `add_row`

---

<a id="e-stk-entry-012"></a>

### E-STK-ENTRY-012 · Inherit project and cost center

`defaulting` · trigger `before_validate` · applies to Stock Entry · confidence high

Copy each populated header project and cost center independently to rows missing that field. Keep explicit row choices and then establish substitution permission.

**Conditions**

- Each header value must be present and its row counterpart empty.

**Evidence** [stock_entry.py L336–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L336-L346) `StockEntry.before_validate`

**Tests cited** `TestStockEntry.test_header_cost_center_is_copied_to_rows`

---

<a id="e-stk-entry-013"></a>

### E-STK-ENTRY-013 · Order substitution switch

`defaulting` · trigger `before_validate` · applies to Stock Entry · confidence high

For Manufacture, Material Transfer for Manufacture and Material Consumption for Manufacture with a work order, overwrite substitution permission on nonfinished source rows with the integer conjunction of order and cached original item permissions. Use the current item when no original exists. Leave other rows alone.

**Conditions**

- The work order exists, purpose qualifies and the row has a source and is not finished.

**Settings**

- Work Order and Item must both enable `allow_alternative_item`.

**Evidence** [stock_entry.py L348–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L348-L365) `StockEntry.set_allow_alternative_item`; [stock_entry.py L170–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L170-L174) `<module>`

---

<a id="e-stk-entry-014"></a>

### E-STK-ENTRY-014 · Validation order before output classification

`state` · trigger `validate` · applies to Stock Entry · confidence high

Check reference companies and row parentage first, then load the work order or initialize empty production context. Perform warehouse company, duplicate bundle and posting time checks before purpose and item checks. Disassembly also checks source chronology.

**Steps**

1. Check customer supplies, compute stock quantities, check bundle warehouses, consumption enablement and order, then inherit its bill.
2. Check transfer ceilings, returns, semi-finished card requirements, substitutions and source, then bill, loss, purchase order and dimension company.

**Evidence** [stock_entry.py L367–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L367-L400) `StockEntry.validate`

---

<a id="e-stk-entry-015"></a>

### E-STK-ENTRY-015 · Validation order after output classification

`state` · trigger `validate` · applies to Stock Entry · confidence high

For Manufacture and Repack classify outputs and set bill-free valuation types, then check finished goods or the job card output when linked. Manufacture additionally checks all outputs. Run warehouse, company and material request checks before disassembly quantities, which require converted amounts.

**Steps**

1. Check batches, picks, inspection, completion, integer quantities in both units, output limits, pending card production and difference account.
2. Fill card data, check card items, derive purpose, clean serials and check repack. Clear completed quantity to zero when neither bill mode nor work order applies.
3. Build outward bundles, check serialized batches, price rows, check capacity, components, finished tracking and mandatory inventory dimensions.
4. Outside Manufacture reconcile both header warehouses with rows. Finish with same-warehouse, subcontract closure, subcontract order, raw input and inward subcontract checks.

**Porting notes**

- This override does not run the full parent validation.

**Evidence** [stock_entry.py L401–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L401-L461) `StockEntry.validate`

---

<a id="e-stk-entry-016"></a>

### E-STK-ENTRY-016 · Company boundary for linked documents

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Collect distinct nonempty work order, job card, pick list, purchase, subcontract and inward orders, outgoing and source entries by their configured link types. Add row material requests and against entries. For each type query at most one referenced name with company unequal to the header, without explicit order. Missing records alone do not match.

**Conditions**

- A populated reference exists.

**Refused when**

- Reject the first foreign-company match and identify its type, name and required company.

**Evidence** [stock_entry.py L463–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L463-L475) `StockEntry.validate_reference_companies`; [stock_entry.py L501–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L501-L522) `StockEntry.get_referenced_documents`

**Tests cited** `TestStockEntry.test_stock_entry_refuses_work_order_of_other_company`

---

<a id="e-stk-entry-017"></a>

### E-STK-ENTRY-017 · Child reference ownership

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Collect distinct populated `pick_list_item` and `job_card_item` references separately. Query each child type for one referenced name whose parent differs from the corresponding header pick list or card, treating absent headers as empty text. Empty sets skip lookup.

**Conditions**

- The corresponding child link is populated.

**Refused when**

- Reject a mismatched child and identify the child and expected header.

**Evidence** [stock_entry.py L477–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L477-L499) `StockEntry.validate_row_reference_parents`

**Tests cited** `TestStockEntry.test_stock_entry_refuses_pick_list_row_of_other_pick_list`

---

<a id="e-stk-entry-018"></a>

### E-STK-ENTRY-018 · Order tracking ownership

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For finished rows on a loaded tracked work order without semi-finished tracking equal to 1, check serials first if serialized, otherwise batches. Prefer parsed direct serials or direct batch, falling back to bundle serials or batch keys. Missing choices or any selected name outside the Serial No records for the order or Batch records referencing its name cause replacement. Notify with row and order only when replacing a prior choice.

**Conditions**

- The work order and production context exist, tracking applies, and cached Manufacturing Settings `make_serial_no_batch_from_work_order` is enabled.

**Settings**

- Manufacturing Settings `make_serial_no_batch_from_work_order` enables this correction.
- Manufacturing Settings `make_serial_no_batch_from_work_order` defaults to off.

**Evidence** [stock_entry.py L524–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L524-L551) `StockEntry.validate_finished_good_serial_batch_for_work_order`; [stock_entry.py L553–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L553-L583) `StockEntry.check_invalid_serial_batch_nos_for_finished_good_item`; [manufacturing_settings.json L162–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L162-L168) `<module>`

---

<a id="e-stk-entry-019"></a>

### E-STK-ENTRY-019 · Replace invalid finished tracking

`defaulting` · trigger `validate` · applies to Stock Entry · confidence high

Clear direct serials, batch and bundle. For a serialized production item invoke finished serial selection, otherwise for batch tracking refill the existing row with item, target and computed stock quantity. Use the numeric row factor if nonzero, otherwise look it up by item and entered unit or use one without a unit.

**Conditions**

- [E-STK-ENTRY-018](/kb/rules/e-stk-entry-1/#e-stk-entry-018) detects missing or invalid tracking.

**Steps**

1. Use [E-STK-ENTRY-226](/kb/rules/e-stk-entry-2/#e-stk-entry-226) for serials and [E-STK-ENTRY-191](/kb/rules/e-stk-entry-2/#e-stk-entry-191) for batch-only replacements.

**Formula**

Stock quantity = entered quantity × resolved factor rounded at `transfer_qty` precision.

**Evidence** [stock_entry.py L585–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L585-L606) `StockEntry.reset_serial_batch_on_fg_row`

---

<a id="e-stk-entry-020"></a>

### E-STK-ENTRY-020 · Repack pricing consent

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Index finished Repack rows by item code, keeping the last row per code. A single distinct output needs no manual flag here.

**Conditions**

- Purpose is Repack with more than one distinct finished code.

**Refused when**

- If any retained row lacks manual pricing, reject and identify the outputs requiring manual basic rates.

**Evidence** [stock_entry.py L608–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L608-L620) `StockEntry.validate_repack_entry`

**Tests cited** `TestStockEntry.test_repack_multiple_fg`

---

<a id="e-stk-entry-021"></a>

### E-STK-ENTRY-021 · Require source material

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Manufacture, Repack and Disassemble require at least one row with a source warehouse. The check counts rows regardless of output flags and is bypassed when continuous consumption is enabled.

**Conditions**

- Purpose is one of the three listed and Manufacturing Settings `material_consumption` is off.

**Settings**

- Manufacturing Settings `material_consumption` permits independent consumption.
- Manufacturing Settings `material_consumption` defaults to off.

**Refused when**

- Reject missing source rows and identify the purpose needing raw materials.

**Evidence** [stock_entry.py L622–640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L622-L640) `StockEntry.validate_raw_materials_exists`; [manufacturing_settings.json L115–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L115-L121) `<module>`

**Tests cited** `TestStockEntry.test_raw_material_missing_validation`

---

<a id="e-stk-entry-022"></a>

### E-STK-ENTRY-022 · Source disassembly serial selection

`defaulting` · trigger `on_submit` · applies to Stock Entry · confidence high

Only Disassemble uses this selection. With a source entry index its manufacture rows by name, skip missing or unmatched `ste_detail` and find bundle data by source item, source warehouse falling back to target, and source entry. Parse bundle serials in preference to direct serials, exclude used names and take at most the integer part of `transfer_qty` in order. After assigning the bundle, charge serials and batch amounts to the shared used pool. Without a source use available materials instead.

**Conditions**

- Disassembly has a source entry and a matching source detail for source-based allocation.

**Evidence** [stock_entry.py L642–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L642-L649) `StockEntry.set_serial_batch_for_disassembly`; [stock_entry.py L651–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L651-L670) `StockEntry._set_serial_batch_for_disassembly_from_stock_entry`; [stock_entry.py L691–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L691-L705) `StockEntry._set_serial_batch_for_disassembly_from_stock_entry`

**Tests cited** `TestStockEntry.test_disassembly_returns_each_consumed_batch_once`

---

<a id="e-stk-entry-023"></a>

### E-STK-ENTRY-023 · Reclaim remaining source batches

`calculation` · trigger `on_submit` · applies to Stock Entry · confidence high

For matched disassembly rows traverse source bundle batches in supplied order until stock demand is filled. Subtract previous use by source warehouse and batch from absolute quantity and round at detail `transfer_qty` precision. Skip nonpositive results and take at most remaining demand. Without bundle batches, give the direct source batch the full row quantity without a prior-use deduction.

**Conditions**

- Source-linked disassembly has a matching row and batch data.

**Steps**

1. Use the source bundle grouping and ordering of [E-STK-ENTRY-357](/kb/rules/e-stk-entry-3/#e-stk-entry-357).

**Formula**

Share = minimum of remaining demand and positive rounded availability.

**Evidence** [stock_entry.py L668–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L668-L689) `StockEntry._set_serial_batch_for_disassembly_from_stock_entry`; [stock_entry.py L700–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L700-L705) `StockEntry._set_serial_batch_for_disassembly_from_stock_entry`

**Tests cited** `TestStockEntry.test_disassembly_returns_each_consumed_batch_once`, `TestStockEntry.test_disassembly_skips_batch_left_with_rounding_residue`

---

<a id="e-stk-entry-024"></a>

### E-STK-ENTRY-024 · Previous disassembly tracking

`calculation` · trigger `on_submit` · applies to Stock Entry · confidence high

Join other submitted Disassemble entries for this same source to their details, original detail and bundle entries. Accumulate distinct nonempty serials globally and absolute numeric quantities for nonempty batches by original source warehouse, falling back on null or empty source to original target. Rows without matching join records contribute nothing.

**Conditions**

- The disassembly references a manufacture entry.

**Formula**

Used batch quantity = sum of absolute bundle entry quantities.

**Evidence** [stock_entry.py L707–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L707-L743) `StockEntry.get_serial_batches_used_by_earlier_disassemblies`

**Tests cited** `TestStockEntry.test_disassembly_returns_each_consumed_batch_once`, `TestStockEntry.test_disassembly_skips_batch_left_with_rounding_residue`

---

<a id="e-stk-entry-025"></a>

### E-STK-ENTRY-025 · Work order recovery tracking

`defaulting` · trigger `on_submit` · applies to Stock Entry · confidence high

For disassembly without source skip rows with any tracking already selected. Look up available materials by item, null warehouse for a target or source warehouse otherwise, and null attribution. Ignore misses. In given order round batch quantities at stock quantity precision, skip nonpositive values and fill up to demand, rounding the remainder after full batch use. Take the first integer stock quantity of available serials independently without depleting this pool here.

**Conditions**

- There is no source entry, tracking is empty and a matching availability bucket exists.

**Evidence** [stock_entry.py L745–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L745-L778) `StockEntry._set_serial_batch_for_disassembly_from_available_materials`

**Tests cited** `TestStockEntry.test_disassembly_after_material_transfer_returns_consumed_batches`, `TestStockEntry.test_disassembly_picks_finished_serial_nos_from_its_source_warehouse`, `TestStockEntry.test_disassembly_skips_batch_left_with_rounding_residue`

---

<a id="e-stk-entry-026"></a>

### E-STK-ENTRY-026 · Persist recovered tracking

`state` · trigger `on_submit` · applies to Stock Entry · confidence high

If either serials or batches were selected, create an unsubmitted bundle for item, company, combined posting instant, entry type, name, detail and stock quantity. Prefer source warehouse to target but mark inward whenever target exists, outward otherwise. Write the bundle name and disable direct fields both in memory and in storage. Empty selections leave the row untouched.

**Conditions**

- Serials or batches were selected for disassembly.

**Evidence** [stock_entry.py L780–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L780-L808) `StockEntry._set_serial_batch_bundle_for_disassembly_row`

**Tests cited** `TestStockEntry.test_disassembly_returns_each_consumed_batch_once`, `TestStockEntry.test_disassembly_after_material_transfer_returns_consumed_batches`

---

<a id="e-stk-entry-027"></a>

### E-STK-ENTRY-027 · Submission sequence

`state` · trigger `on_submit` · applies to Stock Entry · confidence high

Check additional cost accounts before submission. On submission assign disassembly tracking and build bundles from legacy fields under [E-STK-ENTRY-353](/kb/rules/e-stk-entry-3/#e-stk-entry-353) and [E-STK-ENTRY-354](/kb/rules/e-stk-entry-3/#e-stk-entry-354), then update work order and disassembled order. Adjust return and other reservations and release the order’s own subcontract reservation before stock posting.

**Conditions**

- The entry is being submitted.

**Steps**

1. Post stock, check future batches, map finished tracking, reserve work in progress and finished goods, then subcontract stock.
2. Refresh supplies, subcontract order and pick status, post general ledger, request future reposting and refresh project cost, transferred amounts and inspections.
3. For Material Transfer mark requests In Transit when sending to transit and Completed when linked to an outgoing entry, in that order. Finish inward subcontract processing.

**Evidence** [stock_entry.py L810–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L810-L811) `StockEntry.before_submit`; [stock_entry.py L813–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L813-L846) `StockEntry.on_submit`

**Tests cited** `TestStockEntry.test_add_to_transit_entry`, `TestStockEntry.test_work_order`

---

<a id="e-stk-entry-028"></a>

### E-STK-ENTRY-028 · Cancellation sequence

`state` · trigger `on_cancel` · applies to Stock Entry · confidence high

After base pre-cancel checks ensure reservations have not moved. Check repair cancellation, detach repair tracking, check subcontract closure and refresh supplies, consumption, subcontract status and picks. Cancel work in progress and output reservations and recheck order status for linked manufacturing consumption.

**Conditions**

- The entry is being cancelled.

**Steps**

1. Refresh orders, cancel inward and subcontract reservations and reverse stock. Exempt general ledger, stock ledger, valuation repost, tracking bundle and inspection documents from linked-document blocking.
2. Reverse accounting, request future reposting and refresh project cost, transferred quantities and inspection. Recalculate return, other and subcontract work order reservations, then clear batch and bundle links under [E-STK-ENTRY-356](/kb/rules/e-stk-entry-3/#e-stk-entry-356) and linked entry as applicable.
3. For Material Transfer reset requests to Not Started on transit dispatch cancellation and In Transit on linked receipt cancellation, in that order. Finish inward subcontract cancellation.

**Evidence** [stock_entry.py L848–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L848-L850) `StockEntry.before_cancel`; [stock_entry.py L852–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L852-L896) `StockEntry.on_cancel`

**Tests cited** `TestStockEntry.test_serial_cancel`, `TestStockEntry.test_add_to_transit_entry`

---

<a id="e-stk-entry-029"></a>

### E-STK-ENTRY-029 · Bundle synchronization order

`integration` · trigger `on_update` · applies to Stock Entry · confidence high

Run the inherited update handler before synchronizing serial and batch bundles on the stock entry. This handler adds no purpose restriction.

**Evidence** [stock_entry.py L898–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L898-L900) `StockEntry.on_update`

---

<a id="e-stk-entry-030"></a>

### E-STK-ENTRY-030 · Job card production defaults

`defaulting` · trigger `validate` · applies to Stock Entry · confidence high

When a job card exists without a work order, overwrite completed quantity with card planned quantity and take the card work order. Enable bill mode and use the semi-finished bill in preference to the regular bill. Existing work orders suppress all these defaults.

**Conditions**

- A card is linked and work order is blank.

**Evidence** [stock_entry.py L902–910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L902-L910) `StockEntry.set_job_card_data`

---

<a id="e-stk-entry-031"></a>

### E-STK-ENTRY-031 · Card output identity

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Read the linked job card finished good and manufactured quantity. Compare each finished code with the card output without testing quantity here.

**Conditions**

- Manufacture or Repack has a job card and a finished row.

**Refused when**

- Reject mismatched output and indicate the row and expected good, although the diagnostic accesses the misspelled `fininshed_good`.

**Porting notes**

- The expected name may be absent in the diagnostic.

**Evidence** [stock_entry.py L912–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L912-L924) `StockEntry.validate_job_card_fg_item`; [stock_entry.py L401–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L401-L407) `StockEntry.validate`

---

<a id="e-stk-entry-032"></a>

### E-STK-ENTRY-032 · Card source references

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For job card entries other than Manufacture require a `job_card_item` link on each source row unless excess transfer is enabled. Ignore rows without a source.

**Conditions**

- A card exists, purpose differs from Manufacture and the integer excess flag is false.

**Settings**

- Manufacturing Settings `job_card_excess_transfer` bypasses this requirement.
- Manufacturing Settings `job_card_excess_transfer` defaults to off.

**Refused when**

- A missing source link stops validation and directs the user to generate rows through the card.

**Evidence** [stock_entry.py L926–942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L926-L942) `StockEntry.validate_job_card_item`; [manufacturing_settings.json L184–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L184-L190) `<module>`

---

<a id="e-stk-entry-033"></a>

### E-STK-ENTRY-033 · Completed consumption protection

`validation` · trigger `on_cancel` · applies to Stock Entry · confidence high

Reload the order when cancelling linked Material Consumption for Manufacture. Only Completed blocks this particular cancellation check.

**Conditions**

- There is a work order and purpose is Material Consumption for Manufacture.

**Refused when**

- Refuse cancellation when the order has completed and explain its status.

**Evidence** [stock_entry.py L944–947](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L944-L947) `StockEntry.validate_work_order_status`; [stock_entry.py L862–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L862-L863) `StockEntry.on_cancel`

---

<a id="e-stk-entry-034"></a>

### E-STK-ENTRY-034 · Purpose and inward link

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Accept Material Issue, Material Receipt, Material Transfer, Repack, Send to Subcontractor, Material Consumption for Manufacture and Disassemble, clearing any inward order for these purposes. Also accept Manufacture, Material Transfer for Manufacture, Receive from Customer, Return Raw Material to Customer, Subcontracting Delivery and Subcontracting Return, keeping their inward link.

**Refused when**

- Reject missing or other purposes and present the permitted choices.

**Evidence** [stock_entry.py L949–969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L949-L969) `StockEntry.validate_purpose`; [subcontracting_inward_controller.py L46–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L46-L55) `SubcontractingInwardController.validate_purpose`

---

<a id="e-stk-entry-035"></a>

### E-STK-ENTRY-035 · Legacy warehouse cleanup

`state` · trigger `on_cancel` · applies to Stock Entry · confidence high

Only Send to Warehouse cancellation deletes every draft Receive at Warehouse Stock Entry whose `outgoing_stock_entry` names this entry. Keep submitted and unrelated entries.

**Conditions**

- The cancelled purpose is Send to Warehouse.

**Porting notes**

- This purpose is absent from [E-STK-ENTRY-034](/kb/rules/e-stk-entry-1/#e-stk-entry-034).

**Evidence** [stock_entry.py L971–981](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L971-L981) `StockEntry.delete_linked_stock_entry`

---

<a id="e-stk-entry-036"></a>

### E-STK-ENTRY-036 · Repair cancellation ownership

`validation` · trigger `on_cancel` · applies to Stock Entry · confidence high

Look up the linked Asset Repair status before allowing cancellation. Missing links and statuses other than submitted pass this check.

**Conditions**

- An asset repair is referenced.

**Refused when**

- When the linked repair is submitted, refuse direct cancellation and direct the user to cancel that repair.

**Evidence** [stock_entry.py L983–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L983-L989) `StockEntry.validate_asset_repair_is_cancelled`

---

<a id="e-stk-entry-037"></a>

### E-STK-ENTRY-037 · Restore repair tracking ownership

`state` · trigger `on_cancel` · applies to Stock Entry · confidence high

For each bundled row on a repair-linked entry find the consumed repair child by repair parent and bundle. Persist Asset Repair as bundle voucher type, the repair as voucher and that child name as detail even if the lookup yields no name. Other bundles are untouched.

**Conditions**

- The repair cancellation check passed and a repair and row bundle exist.

**Evidence** [stock_entry.py L991–1010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L991-L1010) `StockEntry.delink_asset_repair_sabb`

---

<a id="e-stk-entry-038"></a>

### E-STK-ENTRY-038 · Stock unit conversion

`calculation` · trigger `validate` · applies to Stock Entry · confidence high

First check entered quantities unless `allow_zero_qty` is set or the inherited stock receipt exception for rejected quantity applies. Then convert every row independently using numeric values. A negative factor is not explicitly blocked here.

**Conditions**

- Every item undergoing stock quantity calculation is checked.

**Refused when**

- An entered numeric zero outside the exemptions is refused with row and item.
- A zero or absent factor is refused as missing conversion data.
- A zero stock result after rounding is refused even if the first check was skipped.

**Formula**

`transfer_qty` = qty × `conversion_factor` rounded at that row’s `transfer_qty` precision.

**Evidence** [stock_entry.py L1012–1023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1012-L1023) `StockEntry.set_transfer_qty`; [accounts_controller.py L1845–1860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1845-L1860) `AccountsController.validate_qty_is_not_zero`

**Tests cited** `TestStockEntry.test_stock_entry_qty`, `TestStockEntry.test_conversion_factor_change`, `TestStockEntry.test_transfer_qty_validation`

---

<a id="e-stk-entry-039"></a>

### E-STK-ENTRY-039 · Positive stock items

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Fetch cached Item names among distinct row codes with `is_stock_item` equal to 1, using an empty set without codes. Check numeric negativity before membership on each row. Zero is checked separately.

**Conditions**

- Each row is checked before filling details.

**Refused when**

- A negative quantity is rejected with the row and item requiring a positive amount.
- Reject an item absent from the returned set as ineligible for stock movements.

**Evidence** [stock_entry.py L1025–1036](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1025-L1036) `StockEntry.validate_item`; [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `AccountsController.get_stock_items`

**Tests cited** `TestStockEntry.test_stock_entry_qty`

---

<a id="e-stk-entry-040"></a>

### E-STK-ENTRY-040 · Refresh row identity and defaults

`defaulting` · trigger `validate` · applies to Stock Entry · confidence high

Request item details in update mode with company, header project, entered unit, source and finished flag. Always replace stock unit and item name. Fill only missing unit, description, expense account, cost center, factor and barcode, except that matching entered and stock units force the fetched factor. If stock quantity is empty and entered quantity exists, initialize it by [E-STK-ENTRY-038](/kb/rules/e-stk-entry-1/#e-stk-entry-038).

**Conditions**

- The item passed eligibility checks.

**Evidence** [stock_entry.py L1038–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1038-L1074) `StockEntry.validate_item`

**Tests cited** `TestStockEntry.test_conversion_factor_change`

---

<a id="e-stk-entry-041"></a>

### E-STK-ENTRY-041 · Customer supplied parts

`defaulting` · trigger `validate` · applies to Stock Entry · confidence high

After item defaults, enable `allow_zero_valuation_rate` for each row whose cached Item is marked customer provided. Leave other rows’ zero-rate permissions unchanged.

**Conditions**

- Item `is_customer_provided_item` is enabled.

**Evidence** [stock_entry.py L382–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L382-L384) `StockEntry.validate`; [stock_controller.py L2168–2172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2168-L2172) `StockController.validate_customer_provided_item`

**Tests cited** `TestStockEntry.test_customer_provided_parts_se`, `TestStockEntry.test_mapped_customer_provided_item_without_rate`

---

<a id="e-stk-entry-042"></a>

### E-STK-ENTRY-042 · Bundle ownership before warehouse defaults

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Cache company, direction, warehouse and serial flag per regular or rejected bundle. Stock Entry is outside the inherited internal-transfer exemption. For an existing regular outward bundle compare the row warehouse or source, and recheck serial status if a serialized bundle differs from the saved row at the same index. Missing bundle records skip these comparisons.

**Conditions**

- A bundle is referenced. Warehouse and serial checks apply only to regular outward bundles.

**Refused when**

- Reject a bundle company differing from the entry and identify row, companies and bundle.
- Reject a mismatched outward warehouse and identify row, bundle and warehouses.

**Evidence** [stock_entry.py L384–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L384-L384) `StockEntry.validate`; [stock_controller.py L165–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L165-L214) `StockController.validate_warehouse_of_sabb`; [accounts_controller.py L3435–3445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3445) `AccountsController.is_internal_transfer`

---

<a id="e-stk-entry-043"></a>

### E-STK-ENTRY-043 · Process loss from actual production

`calculation` · trigger `validate` · applies to Stock Entry · confidence high

Group finished stock quantities by item. Use the first distinct item total and completed quantity rounded at detail stock precision for all rows whose item has a nonzero finished total. A positive shortfall replaces process loss. Otherwise retain prior loss and skip the equality check if it is zero. No finished rows means no change.

**Conditions**

- Manufacture is in bill mode with a finished total.

**Refused when**

- For nonzero loss reject if rounded completion differs from rounded first total plus separately rounded loss, advising reduction of finished quantity.

**Formula**

Shortfall = rounded completed quantity − rounded first finished total.

**Evidence** [stock_entry.py L1076–1109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1076-L1109) `StockEntry.validate_fg_completed_qty`

---

<a id="e-stk-entry-044"></a>

### E-STK-ENTRY-044 · Bill output ceiling

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Sum stock quantities on finished target-only rows matching the cached bill item directly or by variant template. Other Repack outputs are excluded. Round the sum and header completion independently at detail stock quantity precision.

**Conditions**

- Manufacture or Repack has bill mode and a bill number.

**Refused when**

- If receipts exceed completion, reject and advise raising completion and fetching again or lowering receipts.

**Evidence** [stock_entry.py L1111–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1111-L1131) `StockEntry.validate_finished_good_qty_against_fg_completed_qty`; [stock_entry.py L1133–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1133-L1143) `StockEntry.get_bom_item_finished_qty`

**Tests cited** `TestStockEntry.test_from_bom_entry_rejects_finished_good_qty_above_fg_completed_qty`

---

<a id="e-stk-entry-045"></a>

### E-STK-ENTRY-045 · Difference account restrictions

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Under perpetual inventory require every row to have an expense account and fetch its cached account and report types. Other inventory modes skip these checks.

**Conditions**

- Perpetual inventory is enabled for this company.

**Settings**

- Company perpetual inventory enables difference account enforcement.
- Company `enable_perpetual_inventory` defaults to enabled.

**Refused when**

- If absent, request a difference account or company stock adjustment default.
- For opening entries marked Yes, reject Profit and Loss accounts and require a balance sheet opening account.
- Reject Stock type accounts and identify the row and account to replace.

**Evidence** [stock_entry.py L1145–1178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1145-L1178) `StockEntry.validate_difference_account`; [company.json L493–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L493-L499) `<module>`

**Tests cited** `TestStockEntry.test_gle_for_opening_stock_entry`

---

<a id="e-stk-entry-046"></a>

### E-STK-ENTRY-046 · Cost of sales warning

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Under perpetual inventory issue an orange advisory identifying the row and account when the difference account is Cost of Goods Sold. Material Issue, Subcontracting Delivery and Subcontracting Return are exempt and this warning does not halt validation.

**Conditions**

- Perpetual inventory applies, the account is Cost of Goods Sold and the purpose is outside the three exemptions.

**Evidence** [stock_entry.py L1145–1147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1145-L1147) `StockEntry.validate_difference_account`; [stock_entry.py L1157–1162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1157-L1162) `StockEntry.validate_difference_account`; [stock_entry.py L1180–1191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1180-L1191) `StockEntry.validate_difference_account`

---

<a id="e-stk-entry-047"></a>

### E-STK-ENTRY-047 · Warehouse direction matrix

`defaulting` · trigger `validate` · applies to Stock Entry · confidence high

Material Issue, Material Consumption for Manufacture, Return Raw Material to Customer and Subcontracting Delivery require source only and clear header and row targets. Material Receipt, Receive from Customer and Subcontracting Return require target only and clear header and row sources. Material Transfer, Send to Subcontractor and Material Transfer for Manufacture require both. For any purpose initialize both absent sides together from headers, then fill each missing mandatory side separately.

**Conditions**

- The purpose determines mandatory sides and blank row fields receive defaults.

**Refused when**

- If a required source remains unavailable, reject and identify its row.
- If a required target remains unavailable, reject and identify its row.

**Evidence** [stock_entry.py L1193–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1193-L1241) `StockEntry.validate_warehouse`

---

<a id="e-stk-entry-048"></a>

### E-STK-ENTRY-048 · Production warehouse direction

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Classify a row as output if it has a finished flag, secondary type or valuation type. Manufacture and Repack clear output sources and input targets. Disassemble reverses these clearings only if any detail has a bill number. Otherwise disassembly skips this classification.

**Conditions**

- Manufacture or Repack applies, or Disassemble has at least one detail bill.

**Refused when**

- Reject a production output missing its destination and identify the row.
- Reject a production input missing its source and identify the row.
- Reject a disassembly output item without a source and identify the row.
- Reject a disassembly component without a destination and identify the row.

**Evidence** [stock_entry.py L1215–1215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1215-L1215) `StockEntry.validate_warehouse`; [stock_entry.py L1243–1262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1243-L1262) `StockEntry.validate_warehouse`

---

<a id="e-stk-entry-049"></a>

### E-STK-ENTRY-049 · Warehouse presence and distinction

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Compare warehouse strings before testing whether either side exists. Only Material Transfer and Material Transfer for Manufacture bypass this equality check. After all rows, check transit targets and stock-in links.

**Conditions**

- All rows have undergone direction normalization.

**Refused when**

- Reject equal warehouse strings outside the two exceptions and identify the row.
- Reject a row still lacking both warehouses and require a warehouse.

**Evidence** [stock_entry.py L1264–1274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1264-L1274) `StockEntry.validate_warehouse`

---

<a id="e-stk-entry-050"></a>

### E-STK-ENTRY-050 · Receipt follows dispatch

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Take only details with both `against_stock_entry` and `ste_detail`. Fetch original details by name alone, indexing item, target and stock quantity. Skip missing matches without testing parent here.

**Conditions**

- Both references exist and the outward detail is found.

**Refused when**

- Reject item substitution and identify received and dispatched codes and dispatch entry.
- Reject a source different from the original target and indicate where the item was sent.

**Evidence** [stock_entry.py L1276–1305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1276-L1305) `StockEntry.validate_stock_in_rows`; [stock_entry.py L6770–6778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6770-L6778) `get_outward_rows`

**Tests cited** `TestStockEntry.test_stock_in_from_transit_must_take_the_sent_item_from_transit`

---

<a id="e-stk-entry-051"></a>

### E-STK-ENTRY-051 · Transit destination membership

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Collect distinct populated row and header targets. When `add_to_transit` is on and this set is nonempty fetch matching Warehouse names of type Transit for the entry company. Check the header before the rows.

**Conditions**

- Transit is enabled and at least one destination exists.

**Refused when**

- Reject a populated header target outside that set and require a transit destination.
- Reject each encountered nonmember row target with the row and transit requirement.

**Evidence** [stock_entry.py L1307–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1307-L1343) `StockEntry.validate_transit_warehouses`

**Tests cited** `TestStockEntry.test_add_to_transit_non_transit_target_warehouse_validation`

---

<a id="e-stk-entry-052"></a>

### E-STK-ENTRY-052 · Work order scope

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Keep the work order only for Manufacture, manufacturing transfer or consumption, Disassemble and Material Transfer. Clear it for other purposes. For linked Manufacture or Material Consumption for Manufacture with cached semi-finished tracking unequal to 1, require a truthy completed quantity then check operations and duplicates in order.

**Conditions**

- The quantity and follow-up checks require either production purpose above, a work order and no semi-finished tracking.

**Refused when**

- Reject blank or zero completed quantity and require a production amount.

**Evidence** [stock_entry.py L1345–1364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1345-L1364) `StockEntry.validate_work_order`

**Tests cited** `TestStockEntry.test_work_order`, `TestStockEntry.test_independent_manufacture_entry`

---

<a id="e-stk-entry-053"></a>

### E-STK-ENTRY-053 · Continuous consumption switch

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Permit Material Consumption for Manufacture only when Manufacturing Settings enables `material_consumption`. No other purpose encounters this restriction.

**Conditions**

- Purpose is Material Consumption for Manufacture.

**Settings**

- Manufacturing Settings `material_consumption` authorizes separate consumption entries.
- Manufacturing Settings `material_consumption` defaults to off.

**Refused when**

- If disabled, refuse and identify the missing manufacturing setting.

**Evidence** [stock_entry.py L1366–1371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1366-L1371) `StockEntry.validate_material_consumption_enabled`; [manufacturing_settings.json L115–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L115-L121) `<module>`

**Tests cited** `TestStockEntry.test_work_order_manufacture_with_material_consumption`

---

<a id="e-stk-entry-054"></a>

### E-STK-ENTRY-054 · Order bill precedence

`defaulting` · trigger `validate` · applies to Stock Entry · confidence high

Without a job card, read the linked order bill and semi-finished tracking. Replace the entry bill with the order bill only if the order exists and does not track semi-finished goods. Otherwise retain the existing bill.

**Conditions**

- A work order exists without a card and does not track semi-finished goods.

**Evidence** [stock_entry.py L1373–1382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1373-L1382) `StockEntry.set_bom_from_work_order`

**Tests cited** `TestStockEntry.test_get_stock_and_rate_checks_bom_of_work_order`, `TestStockEntry.test_get_items_checks_bom_of_work_order`

---

<a id="e-stk-entry-055"></a>

### E-STK-ENTRY-055 · Transfer-backed completion ceiling

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For eligible Manufacture reload transferred coverage, production and loss from the work order. At submitted status lock the plan row first when linked, then read the work order for update. Drafts read without these locks. Round allowance and proposed completion independently at header completion precision.

**Conditions**

- A loaded Manufacture order has nonzero transferred coverage, requires transfer, does not track semi-finished goods and does not transfer against Job Card.

**Settings**

- Manufacturing Settings `overproduction_percentage_for_work_order` increases coverage on the full ordered quantity.
- Manufacturing Settings `overproduction_percentage_for_work_order` has no explicit metadata default.

**Refused when**

- Reject completion above the rounded limit and identify the work order and remainder.

**Porting notes**

- Preserve lock order across competing submissions.

**Formula**

Allowance = transferred coverage + order quantity × overproduction percentage / 100 − produced quantity − process loss.

**Evidence** [stock_entry.py L1384–1430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1384-L1430) `StockEntry.validate_qty_against_transferred_qty`; [manufacturing_settings.json L93–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L93-L99) `<module>`

---

<a id="e-stk-entry-056"></a>

### E-STK-ENTRY-056 · Return window

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For a return with loaded production context accept Completed or Closed orders. An explicitly linked draft job card also permits a return against any other order status.

**Conditions**

- The return flag and work order context are present.

**Refused when**

- If the order is unfinished and no linked card is in draft, refuse and describe both allowed routes.

**Evidence** [stock_entry.py L1432–1444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1432-L1444) `StockEntry.validate_work_order_status_for_return`

---

<a id="e-stk-entry-057"></a>

### E-STK-ENTRY-057 · Operation transfer route

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For nonreturn Material Transfer for Manufacture with semi-finished tracking, require a job card and check its subcontract flag. Other transfers bypass this route check.

**Conditions**

- The order tracks semi-finished goods and the manufacturing transfer is not a return.

**Refused when**

- A missing card blocks transfer and directs the user to work order cards.
- A subcontracted card blocks direct transfer and directs the user to the supplier order.

**Evidence** [stock_entry.py L1446–1470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1446-L1470) `StockEntry.validate_job_card_for_semi_finished_goods`

---

<a id="e-stk-entry-058"></a>

### E-STK-ENTRY-058 · Returnable components by order and card

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For source rows sum entered quantities multiplied by factors defaulting to one by actual item. Compare against submitted entries for the order, restricting to the linked card first if present and then testing the entire order. Add nonreturn manufacturing transfer stock quantities and subtract nonnull-source Manufacture, manufacturing consumption and manufacturing transfer return quantities. Absent items have zero balance.

**Conditions**

- A Material Transfer for Manufacture return has production context.

**Refused when**

- When returned quantity exceeds remaining quantity with both rounded to 6 places, refuse and state item, reference and remaining balance.

**Formula**

Returnable by item = transfers − consumption − prior returns.

**Evidence** [stock_entry.py L1472–1484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1472-L1484) `StockEntry.validate_returned_qty_within_work_order`; [stock_entry.py L1486–1500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1486-L1500) `StockEntry.validate_returned_qty_within`; [stock_entry.py L1579–1608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1579-L1608) `StockEntry.get_returnable_qty`; [stock_entry.py L1610–1616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1610-L1616) `StockEntry.get_returned_qty_by_item`

---

<a id="e-stk-entry-059"></a>

### E-STK-ENTRY-059 · Card return completion ceiling

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For manufacturing transfer returns linked to a job card compare completed quantity and card transferred quantity at 6 decimals. Passing this check triggers the component coverage test.

**Conditions**

- The manufacturing transfer is a return with job card.

**Refused when**

- Reject a greater completion and report card, return and transferred quantities.

**Evidence** [stock_entry.py L1502–1519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1502-L1519) `StockEntry.validate_returned_fg_qty_within_job_card`

---

<a id="e-stk-entry-060"></a>

### E-STK-ENTRY-060 · Card component coverage

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Read all Job Card Item names and transferred quantities for that card and parent type. Sum entered quantity times factor defaulting to one by referenced child with nonzero transferred quantity. Ignore unlinked or zero-transfer children. If any remain use the largest proportional coverage and round it and completion separately at completion precision.

**Conditions**

- [E-STK-ENTRY-059](/kb/rules/e-stk-entry-1/#e-stk-entry-059) passed and at least one qualifying child exists.

**Refused when**

- Reject completion above coverage and tell the user the maximum supported by returned components.

**Formula**

Coverage = maximum across children of card transferred quantity × returned stock quantity / child transferred quantity.

**Evidence** [stock_entry.py L1521–1541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1521-L1541) `StockEntry.validate_returned_fg_qty_within_components`; [stock_entry.py L1543–1558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1543-L1558) `StockEntry.get_returned_qty_by_job_card_item`

---

<a id="e-stk-entry-061"></a>

### E-STK-ENTRY-061 · Supplier return cap

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Initialize the linked order’s available material pool for that order alone. Sum numeric balances across finished goods by raw item with zero fallback. In document order add each stock quantity rounded at row precision and compare the rounded running total with the supplier balance rounded at that precision.

**Conditions**

- Material Transfer is a return with subcontracting order.

**Steps**

1. Derive the historical pool using [E-STK-ENTRY-409](/kb/rules/e-stk-entry-4/#e-stk-entry-409) through [E-STK-ENTRY-412](/kb/rules/e-stk-entry-4/#e-stk-entry-412).

**Refused when**

- On first excess refuse and show row, item, order and returnable amount.

**Evidence** [stock_entry.py L1560–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1560-L1577) `StockEntry.validate_returned_qty_within_subcontracting_order`; [subcontracting_order.py L508–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L508-L518) `SubcontractingOrder.get_raw_material_qty_at_supplier`

---

<a id="e-stk-entry-062"></a>

### E-STK-ENTRY-062 · Previously transferred substitutions

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Consider rows with a nonempty original different from the current code. Except on nonreturn manufacturing transfers, exempt distinct original and actual pairs already on submitted nonreturn manufacturing transfers for this order, without a quantity test. If any remain, require order permission and check their pair definitions.

**Conditions**

- Production context exists for Manufacture, Material Transfer for Manufacture or Material Consumption for Manufacture, with actual substitutions.

**Settings**

- Work Order `allow_alternative_item` gates new pairs.

**Refused when**

- If permission is absent reject and identify the first remaining row and order.

**Evidence** [stock_entry.py L1618–1642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1618-L1642) `StockEntry.validate_alternative_items`; [stock_entry.py L1656–1678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1656-L1678) `StockEntry.get_transferred_alternative_pairs`

---

<a id="e-stk-entry-063"></a>

### E-STK-ENTRY-063 · Directed alternative relation

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For the remaining original codes fetch Item Alternative records beginning at those codes or ending there with `two_way` equal to 1. Accept recorded forward pairs and add reverse pairs only for two-way records.

**Conditions**

- New pairs remain under [E-STK-ENTRY-062](/kb/rules/e-stk-entry-1/#e-stk-entry-062) and the order allows alternatives.

**Refused when**

- Reject any missing pair and identify row, actual code and original code.

**Evidence** [stock_entry.py L1644–1654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1644-L1654) `StockEntry.validate_alternative_item_rows`; [item_alternative.py L89–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L89-L109) `get_alternative_item_pairs`

---

<a id="e-stk-entry-064"></a>

### E-STK-ENTRY-064 · Cost account completeness

`validation` · trigger `before_submit` · applies to Stock Entry · confidence high

Under perpetual inventory check additional cost rows with nonzero numeric amount, including negative amounts. Zero amounts and nonperpetual companies skip the account requirement.

**Conditions**

- Company perpetual inventory applies and an additional amount is nonzero.

**Settings**

- Company `enable_perpetual_inventory` defaults to enabled.

**Refused when**

- Reject a missing expense account with row number. For work orders also point to the company operating cost default.

**Evidence** [stock_entry.py L1680–1693](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1680-L1693) `StockEntry.validate_additional_cost_accounts`; [company.json L493–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L493-L499) `<module>`

**Tests cited** `TestStockEntry.test_additional_cost_without_expense_account_names_row_on_submit`

---

<a id="e-stk-entry-065"></a>

### E-STK-ENTRY-065 · Linked manufacture availability

`validation` · trigger `validate` · applies to Stock Entry · confidence high

With a source entry, compare work orders only when both are populated. Require read permission on that source. A missing source record yields zero availability. Subtract losses and all submitted Disassemble completion for that source excluding the current name when supplied, rounding the result at header completion precision.

**Conditions**

- A source entry is linked, regardless of purpose.

**Refused when**

- Reject differing populated orders and request a source from the same order.
- Refuse source access without read permission.
- Reject numeric completion above availability and report source and remaining amount.

**Formula**

Available = source completion − source loss − prior disassembled quantity.

**Evidence** [stock_entry.py L1695–1723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1695-L1723) `StockEntry.validate_source_stock_entry`; [work_order.py L3790–3812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3790-L3812) `get_disassembly_available_qty`

---

<a id="e-stk-entry-066"></a>

### E-STK-ENTRY-066 · Disassembly finished input

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Sum stock quantities for all finished rows regardless of warehouse. Round total and header completion separately at detail stock precision before comparing, allowing one unit of that precision per [E-STK-ENTRY-001](/kb/rules/e-stk-entry-1/#e-stk-entry-001). Check components next.

**Conditions**

- Purpose is Disassemble after stock conversion.

**Refused when**

- Reject an absolute difference above tolerance and identify the conflicting amounts and unit inputs.

**Evidence** [stock_entry.py L419–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L419-L420) `StockEntry.validate`; [stock_entry.py L1725–1727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1725-L1727) `StockEntry.validate_disassembly_quantities`; [stock_entry.py L1729–1745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1729-L1745) `StockEntry.validate_finished_good_consumption`

**Tests cited** `TestStockEntry.test_disassemble_blocks_finished_good_qty_tampering`

---

<a id="e-stk-entry-067"></a>

### E-STK-ENTRY-067 · Disassembly denominator

`calculation` · trigger `validate` · applies to Stock Entry · confidence high

Prefer the source entry’s numeric completion less loss. Without a source use the order’s numeric produced quantity or zero if neither exists. A zero source result does not fall through to an order.

**Conditions**

- Disassembly needs a production basis.

**Formula**

Source output = completion − process loss, or order production without an entry.

**Evidence** [stock_entry.py L1858–1867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1858-L1867) `StockEntry.get_source_fg_qty`

---

<a id="e-stk-entry-068"></a>

### E-STK-ENTRY-068 · Cumulative recovery fraction

`calculation` · trigger `validate` · applies to Stock Entry · confidence high

Use all submitted Disassemble entries sharing the source entry, otherwise the work order. Sum their header completions separately and sum nonfinished stock movements by source detail for entry mode or item for order mode. There is no explicit current-name exclusion here.

**Conditions**

- Source output is nonzero.

**Formula**

Share to date = (previous completion sum + current completion) / source output.

**Evidence** [stock_entry.py L1869–1894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1869-L1894) `StockEntry.get_disassembly_progress`

---

<a id="e-stk-entry-069"></a>

### E-STK-ENTRY-069 · Cumulative component recovery

`calculation` · trigger `validate` · applies to Stock Entry · confidence high

Look up prior moved quantity by source row name or item with zero fallback. For fractional units subtract prior movement from cumulative entitlement, floor at zero then round to stock precision. For integer units from [E-STK-ENTRY-005](/kb/rules/e-stk-entry-1/#e-stk-entry-005) round cumulative units to stock precision before flooring, subtract prior movement divided by step rounded to nearest even integer, clamp to zero and multiply by step.

**Conditions**

- A source row and cumulative share exist.

**Formula**

Fractional entitlement = source stock quantity × cumulative share. Whole entitlement = floor of rounded cumulative units.

**Evidence** [stock_entry.py L1896–1907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1896-L1907) `StockEntry.get_component_stock_qty`

**Tests cited** `TestStockEntry.test_disassembly_returns_each_consumed_batch_once`, `TestStockEntry.test_disassembly_skips_batch_left_with_rounding_residue`

---

<a id="e-stk-entry-070"></a>

### E-STK-ENTRY-070 · Stale disassembly rows

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For nonzero source output compute expected movement for every original row. Compare original name or item against the set of current detail links falling back to item codes. Finished rows and rounded expected movements no greater than one stock precision unit need no presence match.

**Conditions**

- Disassembly has a nonzero source basis and expected nonfinished movement above tolerance.

**Refused when**

- Reject an absent expected key and identify the item to fetch again.

**Evidence** [stock_entry.py L1747–1767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1747-L1767) `StockEntry.validate_materials_against_source`; [stock_entry.py L1837–1848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1837-L1848) `StockEntry.validate_no_missing_components`

---

<a id="e-stk-entry-071"></a>

### E-STK-ENTRY-071 · Source component recomputation

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Index expected movement and numeric factor by source name and sum movements by item. For each nonfinished detail prefer its recognized source link, otherwise use the item total with factor one. Round expected stock divided by factor at entered precision, multiply back and compare actual and expected after separate stock precision rounding.

**Conditions**

- Disassembly has nonzero source output and the row is not finished.

**Refused when**

- Reject an unrecognized link without a known item and identify the foreign component.
- Reject absolute difference above one stock precision unit and show expected and actual quantities.

**Porting notes**

- An explicitly linked zero source factor has no local division safeguard.

**Formula**

Expected stock = round(expected movement / source factor, entered precision) × source factor.

**Evidence** [stock_entry.py L1753–1801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1753-L1801) `StockEntry.validate_materials_against_source`

---

<a id="e-stk-entry-072"></a>

### E-STK-ENTRY-072 · Bill-only disassembly quantities

`validation` · trigger `validate` · applies to Stock Entry · confidence high

With zero source basis and a bill, sum expanded quantities by item for company and completion using `use_multi_level_bom` to choose explosion. Compare only encountered target nonfinished stock totals by item, including secondary rows, with both amounts rounded at stock precision. Without a bill skip this comparison.

**Conditions**

- No source output exists and a bill is linked.

**Refused when**

- Reject a received item absent from the bill and identify both.
- Reject an absolute difference above one stock precision unit and report the bill quantity.

**Evidence** [stock_entry.py L1747–1751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1747-L1751) `StockEntry.validate_materials_against_source`; [stock_entry.py L1803–1824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1803-L1824) `StockEntry.validate_materials_against_bom`; [stock_entry.py L1826–1835](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1826-L1835) `StockEntry.get_bom_component_qty`; [stock_entry.py L1850–1856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1850-L1856) `StockEntry.get_received_component_qty`

**Tests cited** `TestStockEntry.test_bom_disassembly_refuses_component_qty_not_in_the_bom`, `TestStockEntry.test_bom_disassembly_checks_secondary_rows_too`

---

<a id="e-stk-entry-073"></a>

### E-STK-ENTRY-073 · Operation completion coverage

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Under [E-STK-ENTRY-052](/kb/rules/e-stk-entry-1/#e-stk-entry-052) compare new completion plus order production and loss to each operation’s coverage, both rounded at completion precision. For upstream loss group earlier operations by ascending integer sequence. Sum each group’s maximum loss, capping each loss after the first group at the positive part of previous group minimum completion less current row completion. Semi-finished tracking gives zero upstream loss.

**Conditions**

- The order quantity checks apply and an operation exists.

**Settings**

- Manufacturing Settings `overproduction_percentage_for_work_order` applies to operation completion.
- Manufacturing Settings `overproduction_percentage_for_work_order` has no explicit metadata default.

**Refused when**

- On excess with no card found by operation identifier reject and identify the missing operation card.
- On excess with a card reject and identify operation, required completion, order and card to update.

**Formula**

Coverage = operation completion × (1 + allowance / 100) + operation loss + upstream loss.

**Evidence** [stock_entry.py L1909–1952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1909-L1952) `StockEntry.check_if_operations_completed`; [work_order.py L4104–4130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4104-L4130) `get_upstream_process_loss`; [manufacturing_settings.json L93–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L93-L99) `<module>`

---

<a id="e-stk-entry-074"></a>

### E-STK-ENTRY-074 · Duplicate production ceiling

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Find all other noncancelled entries with identical purpose and order including drafts. If present sum stock quantities for the order product on their rows with null or empty source. Compare that prior sum alone without rounding or including current demand.

**Conditions**

- [E-STK-ENTRY-052](/kb/rules/e-stk-entry-1/#e-stk-entry-052) requires duplicate checking and other entries exist.

**Settings**

- Manufacturing Settings `overproduction_percentage_for_work_order` increases this threshold.
- Manufacturing Settings `overproduction_percentage_for_work_order` has no explicit metadata default.

**Refused when**

- When the existing sum is truthy and at least the threshold reject and identify the order and prior entries.

**Porting notes**

- The parameter placeholder construction repeats tokens without visible separators for multiple parents. Verify database behavior.

**Formula**

Limit = order quantity × (1 + allowance / 100).

**Evidence** [stock_entry.py L1954–1994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1954-L1994) `StockEntry.check_duplicate_entry_for_work_order`; [manufacturing_settings.json L93–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L93-L99) `<module>`

**Tests cited** `TestStockEntry.test_duplicate_entry_for_work_order`

---

<a id="e-stk-entry-075"></a>

### E-STK-ENTRY-075 · Dispatch chronology

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Compare posting instants when an outgoing entry is linked. Parse string dates and times and convert elapsed time to clock time from minimum datetime before combining. Equal instants are allowed.

**Conditions**

- An outgoing entry is populated.

**Refused when**

- Reject posting before dispatch and show both instants and dispatch reference.

**Evidence** [stock_entry.py L1996–2020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1996-L2020) `StockEntry.validate_posting_datetime_with_outgoing_entry`; [utils.py L919–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L919-L931) `get_combine_datetime`

**Tests cited** `TestStockEntry.test_end_transit_entry_cannot_be_posted_before_transit_entry`

---

<a id="e-stk-entry-076"></a>

### E-STK-ENTRY-076 · Recovery chronology

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Compare the disassembly posting date and time combined as in [E-STK-ENTRY-075](/kb/rules/e-stk-entry-1/#e-stk-entry-075) against its source manufacture instant. Allow equality and skip absent source links.

**Conditions**

- Purpose is Disassemble with a source entry.

**Refused when**

- Reject an earlier recovery and identify both instants and manufacture reference.

**Evidence** [stock_entry.py L378–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L378-L379) `StockEntry.validate`; [stock_entry.py L2022–2044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2022-L2044) `StockEntry.validate_posting_datetime_with_source_entry`

---

<a id="e-stk-entry-077"></a>

### E-STK-ENTRY-077 · Warehouse company boundary

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Check distinct nonempty source and target row warehouses before pricing and again after warehouse defaults. Read the cached warehouse company and tolerate an empty company here.

**Conditions**

- A row has a nonempty warehouse with company assigned.

**Refused when**

- Reject a differing company and identify the warehouse and expected company.

**Evidence** [stock_entry.py L2046–2049](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2046-L2049) `StockEntry.validate_warehouses_company`; [stock_entry.py L374–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L374-L374) `StockEntry.validate`; [stock_entry.py L412–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L412-L413) `StockEntry.validate`; [utils.py L644–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L650) `validate_warehouse_company`

**Tests cited** `TestStockEntry.test_warehouse_company_validation`, `TestStockEntry.test_warehouse_of_other_company_is_not_priced`, `TestStockEntry.test_header_warehouse_of_other_company_is_not_priced`

---

<a id="e-stk-entry-078"></a>

### E-STK-ENTRY-078 · Historical availability snapshot

`defaulting` · trigger `called-by:get_stock_and_rate,get_items,set_missing_values` · applies to Stock Entry · confidence high

After warehouse company validation take the first uncancelled stock ledger record at or before the posting instant ordered by posting datetime then creation, both descending. Filter on supplied item and source or fallback target when populated. Use midnight for absent time and midnight on the first of January 1900 for absent date. Write quantity after transaction or zero to `actual_qty`.

**Conditions**

- Availability is requested for the entry.

**Porting notes**

- This read does not request a row lock.

**Evidence** [stock_entry.py L2051–2067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2051-L2067) `StockEntry.set_actual_qty`; [stock_ledger.py L2829–2847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2847) `get_previous_sle`; [stock_ledger.py L2850–2877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2877) `get_stock_ledger_entries`; [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`

**Tests cited** `TestStockEntry.test_stock_entry_for_same_posting_date_and_time`

---

<a id="e-stk-entry-079"></a>

### E-STK-ENTRY-079 · Posting time shortage

`validation` · trigger `called-by:get_stock_and_rate,get_items,set_missing_values` · applies to Stock Entry · confidence high

Compare available stock and requested stock after rounding both to actual quantity precision. Draft and target-only rows bypass this test, as do items with negative stock permission.

**Conditions**

- Detail status is 1, a source exists and neither global nor item negative stock permission is enabled.

**Settings**

- Stock Settings `allow_negative_stock` permits every item, otherwise cached Item `allow_negative_stock` permits just that item.
- Stock Settings `allow_negative_stock` defaults to off.

**Refused when**

- Reject availability below demand and identify item, warehouse, instant, available and requested amounts.

**Evidence** [stock_entry.py L2051–2056](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2051-L2056) `StockEntry.set_actual_qty`; [stock_entry.py L2069–2093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2069-L2093) `StockEntry.set_actual_qty`; [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`; [stock_settings.json L165–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L165-L171) `<module>`

---

<a id="e-stk-entry-080"></a>

### E-STK-ENTRY-080 · Exact component demand

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For nonreturn Manufacture and Material Transfer for Manufacture with completion, obtain bill demand without splitting substitutions. Skip if backflush uses Material Transferred for Manufacture, except Manufacture with an order skipping transfer. For each required code compare stock demand and matched stock sum rounded separately at detail stock precision. Extra codes are not tested here.

**Conditions**

- Completion is truthy, Manufacturing Settings `validate_components_quantities_per_bom` is on, purpose and backflush qualify and the entry is not a return.

**Settings**

- Manufacturing Settings `validate_components_quantities_per_bom` enables this exact comparison.
- Manufacturing Settings `validate_components_quantities_per_bom` defaults to off.

**Refused when**

- Reject missing matches and identify the required item and bill.
- Reject unequal quantities and report the expected bill quantity.

**Evidence** [stock_entry.py L2095–2131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2095-L2131) `StockEntry.validate_component_and_quantities`; [stock_entry.py L2133–2140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2133-L2140) `StockEntry.consumes_transferred_materials`; [manufacturing_settings.json L212–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L212-L218) `<module>`

**Tests cited** `TestStockEntry.test_validation_as_per_bom_with_continuous_raw_material_consumption`

---

<a id="e-stk-entry-081"></a>

### E-STK-ENTRY-081 · Matched consumption source

`calculation` · trigger `validate` · applies to Stock Entry · confidence high

Use all current source rows if any exist, even when none match the requested code. Otherwise join submitted Material Consumption for Manufacture entries for this work order to details and sum entered and stock quantities by actual and original code. In either pool match original code when populated, otherwise actual.

**Conditions**

- Component validation seeks a bill item.

**Formula**

Fallback matched stock = sum of grouped stock quantities whose effective code matches.

**Evidence** [stock_entry.py L2244–2251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2244-L2251) `StockEntry.get_matched_items`; [stock_entry.py L2253–2276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2253-L2276) `StockEntry.get_consumed_items`

**Tests cited** `TestStockEntry.test_validation_as_per_bom_with_continuous_raw_material_consumption`

---

<a id="e-stk-entry-082"></a>

### E-STK-ENTRY-082 · Aggregate bill stock units

`calculation` · trigger `called-by:validate_component_and_quantities` · applies to Stock Entry · confidence high

Use the first element of composite material keys or the key itself. Sum numeric quantity times numeric factor defaulting to one per item, retaining the last stock unit seen. Only for cached whole-number stock units round the aggregate to 9 places before taking the ceiling. The same ceiling helper preserves other quantities.

**Conditions**

- The caller supplies bill materials or requests whole-unit normalization.

**Settings**

- UOM `must_be_whole_number` enables the ceiling.

**Formula**

Bill stock quantity = sum of quantity × factor, then whole-unit ceiling if required.

**Evidence** [stock_entry.py L6543–6556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6543-L6556) `get_bom_stock_qty_by_item`; [stock_entry.py L6559–6564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6559-L6564) `ceil_qty_if_uom_has_whole_number`

**Tests cited** `TestStockEntry.test_ceil_qty_ignores_float_noise`

---

<a id="e-stk-entry-083"></a>

### E-STK-ENTRY-083 · Unspecified production transfer ceiling

`validation` · trigger `validate` · applies to Stock Entry · confidence high

With no completed quantity use the loaded order unless backflushing transferred material. Sum allowed less transferred across requirements by item. Scale required quantity by target divided by order quantity when target differs, applying [E-STK-ENTRY-082](/kb/rules/e-stk-entry-1/#e-stk-entry-082) whole-unit ceiling before adding extra allowance on original requirement. Sum source quantities times factors defaulting to one by original or actual code, ignoring unknown requirements.

**Conditions**

- Nonreturn Material Transfer for Manufacture has a linked loaded order, no completion and a backflush basis other than Material Transferred for Manufacture.

**Settings**

- Manufacturing Settings `transfer_extra_materials_percentage` supplies the extra allowance.
- Manufacturing Settings `transfer_extra_materials_percentage` has no explicit metadata default.

**Refused when**

- If rounded transfer exceeds pending using the first matching row’s stock precision for both, refuse with row, item, unit and limit.

**Formula**

Pending = maximum of zero and rounded sum of target requirement + original requirement × extra percentage / 100 − transferred.

**Evidence** [stock_entry.py L2095–2102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2095-L2102) `StockEntry.validate_component_and_quantities`; [stock_entry.py L2142–2193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2142-L2193) `StockEntry._validate_no_excess_transfer`; [work_order.py L3900–3908](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3900-L3908) `get_allowed_transfer_qty`; [work_order.py L235–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L235-L245) `WorkOrder.get_required_qty_for_target`; [manufacturing_settings.json L234–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L234-L240) `<module>`

---

<a id="e-stk-entry-084"></a>

### E-STK-ENTRY-084 · Same warehouse dimension change

`validation` · trigger `validate` · applies to Stock Entry · confidence high

With transfer warehouse validation active, compare source and target as strings for Material Transfer only. For equal warehouses require at least one configured dimension with both values truthy and different. Derive destination by adding the to_ prefix unless already present, in which case the field compares to itself.

**Conditions**

- Stock Settings `validate_material_transfer_warehouses` is enabled, purpose is Material Transfer and warehouses compare equal.

**Settings**

- Stock Settings `validate_material_transfer_warehouses` gates the dimension check.
- Stock Settings `validate_material_transfer_warehouses` defaults to off.

**Refused when**

- Without dimensions reject the row and require distinct warehouses.
- With dimensions but no qualifying change reject and identify the unchanged movement.

**Evidence** [stock_entry.py L2195–2242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2195-L2242) `StockEntry.validate_same_source_target_warehouse_during_material_transfer`; [stock_settings.json L500–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L500-L506) `<module>`

---

<a id="e-stk-entry-085"></a>

### E-STK-ENTRY-085 · Refresh stock and prices

`integration` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.StockEntry.get_stock_and_rate` · applies to Stock Entry · confidence high

Check source permissions, populate order details and require permission for the resulting bill if present. Recompute converted quantities, historical availability and prices in that sequence on the document.

**Conditions**

- The caller invokes the availability and rate refresh.

**Refused when**

- Missing permission for the resulting bill blocks refresh.

**Evidence** [stock_entry.py L2279–2290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2279-L2290) `StockEntry.get_stock_and_rate`

**Tests cited** `TestStockEntry.test_get_stock_and_rate_checks_bom_of_work_order`

---

<a id="e-stk-entry-086"></a>

### E-STK-ENTRY-086 · Pricing pipeline

`state` · trigger `called-by:validate,get_stock_and_rate,get_items,set_missing_values,recalculate_for_bundles_picked_while_posting` · applies to Stock Entry · confidence high

Start with basic rates, defaulting both outgoing reset and missing-rate errors to enabled. Initialize landed taxes and totals, distribute additional costs, recompute valuation, then incoming and outgoing values and finally document amount.

**Conditions**

- The caller requests rate and amount calculation.

**Evidence** [stock_entry.py L2292–2298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2292-L2298) `StockEntry.calculate_rate_and_amount`

**Tests cited** `TestStockEntry.test_stock_entry_amount`

---

<a id="e-stk-entry-087"></a>

### E-STK-ENTRY-087 · Incoming pricing order

`calculation` · trigger `called-by:calculate_rate_and_amount` · applies to Stock Entry · confidence high

Price sources first and determine whether consumption is known, the bill percentage if linked and the secondary cost pool. Sort ascending by finished flag, then deducted rows before others, then own-cost rows before others, then nested secondary count under the row’s parent bill, zero outside subassemblies. Preserve ties. Skip all source and manually priced rows in this pass after refreshing manual amounts.

**Conditions**

- Basic rates are being established.

**Formula**

Manual basic amount = stock quantity × manual rate rounded to row basic amount precision.

**Evidence** [stock_entry.py L2300–2328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2300-L2328) `StockEntry.set_basic_rate`; [stock_entry.py L2667–2673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2667-L2673) `StockEntry.count_secondary_items_under`

**Tests cited** `TestStockEntry.test_manufacture_takes_manually_rated_finished_good_value_out_of_cost`, `TestStockEntry.test_manufacture_outputs_split_the_consumed_value_without_a_remainder`

---

<a id="e-stk-entry-088"></a>

### E-STK-ENTRY-088 · Zero valuation override

`defaulting` · trigger `called-by:calculate_rate_and_amount` · applies to Stock Entry · confidence high

Set both rate and basic amount to zero for zero-stock secondary rows and skip further pricing. Otherwise when zero valuation is permitted and the rate is truthy or the row finished, set rate to zero except on Receive from Customer. Report only codes whose previous rates were truthy in a single or plural advisory.

**Conditions**

- The row survived source and manual exclusions in [E-STK-ENTRY-087](/kb/rules/e-stk-entry-1/#e-stk-entry-087).

**Evidence** [stock_entry.py L2330–2346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2330-L2346) `StockEntry.set_basic_rate`; [stock_entry.py L2405–2417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2405-L2417) `StockEntry.set_basic_rate`

**Tests cited** `TestStockEntry.test_manufacture_gives_zero_valued_finished_good_row_no_cost`, `TestStockEntry.test_zero_incoming_rate`, `TestStockEntry.test_manufacture_with_zero_valued_raw_material`

---

<a id="e-stk-entry-089"></a>

### E-STK-ENTRY-089 · Automatic finished pricing

`calculation` · trigger `called-by:calculate_rate_and_amount` · applies to Stock Entry · confidence high

For remaining finished rows derive Manufacture or Repack rates using the entire automatic output quantity. Treat Manufacture as derived if consumption is known or manual finished value is positive. Repack is derived if any source exists. Apply the finished bill percentage to the resulting finished rate whenever a bill is present.

**Conditions**

- The finished row bypassed manual, source and zero overrides.

**Formula**

Bill-adjusted rate = finished rate × allocation percentage / 100.

**Evidence** [stock_entry.py L2347–2362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2347-L2362) `StockEntry.set_basic_rate`

**Tests cited** `TestStockEntry.test_manufacture_splits_cost_over_finished_good_rows`, `TestStockEntry.test_manufacture_takes_manually_rated_finished_good_value_out_of_cost`, `TestStockEntry.test_manufacture_keeps_zero_left_by_manually_rated_row_over_bom_cost`, `TestStockEntry.test_repack_takes_manual_finished_good_value_out_of_the_cost`

---

<a id="e-stk-entry-090"></a>

### E-STK-ENTRY-090 · Percentage secondary pricing

`calculation` · trigger `called-by:calculate_rate_and_amount` · applies to Stock Entry · confidence high

Refresh own-cost outputs under [E-STK-ENTRY-002](/kb/rules/e-stk-entry-1/#e-stk-entry-002) at destination valuation each time. Otherwise for a linked typed secondary with nonzero stock quantity read the linked allocation percentage. Pool quantities across rows with the same link excluding source, manual and own-cost rows. Use nested component cost for subassemblies, otherwise secondary basis less deducted amounts. Only when automatic finished quantity exists and that latter balance is positive subtract manual finished value with a zero floor. Both branches count as derived even at zero.

**Conditions**

- Incoming automatic nonfinished row survived zero override and qualifies for either treatment.

**Formula**

Percentage rate = eligible cost × allocation percentage / 100 / pooled stock quantity.

**Evidence** [stock_entry.py L2363–2391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2363-L2391) `StockEntry.set_basic_rate`

**Tests cited** `TestStockEntry.test_manufacture_entry_with_valuation_rate_secondary_item`, `TestStockEntry.test_secondary_item_cost_allocation_with_split_rows`, `TestStockEntry.test_repack_co_product_shares_the_cost_left_after_a_manual_finished_good`, `TestStockEntry.test_repack_co_product_keeps_its_share_when_every_finished_good_is_manual`, `TestStockEntry.test_secondary_item_with_zero_cost_allocation_carries_no_value`, `TestStockEntry.test_secondary_item_allocation_uses_consumption_entry_cost`

---

<a id="e-stk-entry-091"></a>

### E-STK-ENTRY-091 · Missing automatic rates

`calculation` · trigger `called-by:calculate_rate_and_amount` · applies to Stock Entry · confidence high

For a falsy rate with neither zero permission nor derived cost, fetch target valuation, switching off missing-rate errors on new documents for this and subsequent lookups in the pass. Preserve a derived zero. Convert rate numerically without precision rounding, then write the rounded basic amount. Emit the zero-rate advisory of [E-STK-ENTRY-088](/kb/rules/e-stk-entry-1/#e-stk-entry-088) after all rows.

**Conditions**

- Automatic incoming pricing reaches the final amount calculation.

**Formula**

Basic amount = stock quantity × basic rate rounded at basic amount precision.

**Evidence** [stock_entry.py L2393–2417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2393-L2417) `StockEntry.set_basic_rate`

**Tests cited** `TestStockEntry.test_manufacture_does_not_fall_back_to_bom_cost_for_free_raw_material`, `TestStockEntry.test_manufacture_with_zero_valued_consumption_entry`

---

<a id="e-stk-entry-092"></a>

### E-STK-ENTRY-092 · Destination valuation search

`calculation` · trigger `called-by:set_basic_rate` · applies to Stock Entry · confidence high

Use company currency, item, target, posting instant, voucher, direct batch, bundle and first ledger creation. For a warehouse and directly batch-valued batch prefer the ratio of summed stock value changes to summed quantity for that batch when nonnull. Otherwise with warehouse and bundle use batch valuation at bundle time on negative absolute bundle quantity. Otherwise take the latest nonnegative rate by descending posting instant then creation, limit one.

**Conditions**

- For both ledger searches require matching item and warehouse, uncancelled records, exclude the same voucher type and name when named, and allow only earlier instants or equal instants with earlier creation if a creation boundary exists. Without creation include all equal instants.

**Formula**

Direct batch rate = sum of stock value differences / sum of actual quantities.

**Evidence** [stock_entry.py L2419–2433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2419-L2433) `StockEntry.get_row_valuation_rate`; [stock_ledger.py L3041–3047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3041-L3047) `get_prior_ledger_condition`; [stock_ledger.py L3050–3142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3050-L3142) `get_valuation_rate`

**Tests cited** `TestStockEntry.test_repost_values_costed_out_row_as_of_posting_date`, `TestStockEntry.test_valuation_rate_lookup_without_voucher_no`

---

<a id="e-stk-entry-093"></a>

### E-STK-ENTRY-093 · Destination fallback valuation

`calculation` · trigger `called-by:set_basic_rate` · applies to Stock Entry · confidence high

After no ledger rate, prefer truthy Item valuation rate, then standard rate, then one buying Item Price matching item and supplied currency without explicit ordering. Divide price by its unit conversion factor, using zero if there is no price. If still unavailable and not refused, the caller’s numeric conversion can yield zero.

**Conditions**

- Fallbacks are enabled and no earlier lookup returned a rate.

**Refused when**

- When zero is disallowed, missing-rate errors requested and perpetual inventory enabled, reject and explain how to supply valuation or allow zero.

**Formula**

Stock buying rate = price list rate / price unit factor.

**Evidence** [stock_entry.py L2419–2433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2419-L2433) `StockEntry.get_row_valuation_rate`; [stock_ledger.py L3144–3190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3144-L3190) `get_valuation_rate`; [stock_ledger.py L3193–3206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3193-L3206) `get_buying_price_per_stock_uom`

**Tests cited** `TestStockEntry.test_material_receipt_without_rate_takes_buying_price_per_stock_uom`, `TestStockEntry.test_valuation_rate_lookup_without_voucher_no`

---

<a id="e-stk-entry-094"></a>

### E-STK-ENTRY-094 · Known consumption basis

`state` · trigger `called-by:set_basic_rate` · applies to Stock Entry · confidence high

Any source row establishes cost even at zero. Otherwise require a work order, both consumption switches and at least one submitted Material Consumption for Manufacture entry for that order. Cache all matching entry names on first access including an empty result.

**Conditions**

- The caller needs to distinguish absent consumption from zero cost.

**Settings**

- Manufacturing Settings `material_consumption` and `get_rm_cost_from_consumption_entry` jointly enable separate costing.
- Manufacturing Settings `material_consumption` defaults to off.
- Manufacturing Settings `get_rm_cost_from_consumption_entry` defaults to off.

**Evidence** [stock_entry.py L2435–2440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2435-L2440) `StockEntry.has_consumption_basis`; [stock_entry.py L2442–2447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2442-L2447) `StockEntry.is_rm_cost_from_consumption_entries`; [stock_entry.py L2449–2461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2449-L2461) `StockEntry.get_consumption_entries`; [manufacturing_settings.json L115–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L115-L121) `<module>`; [manufacturing_settings.json L191–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L191-L197) `<module>`

**Tests cited** `TestStockEntry.test_manufacture_does_not_fall_back_to_bom_cost_for_free_raw_material`, `TestStockEntry.test_manufacture_with_zero_valued_consumption_entry`, `TestStockEntry.test_manufacture_after_partial_consumption_entry`

---

<a id="e-stk-entry-095"></a>

### E-STK-ENTRY-095 · Price source movement

`calculation` · trigger `called-by:set_basic_rate` · applies to Stock Entry · confidence high

For every source item optionally reset basic rate using the negative converted quantity, source warehouse, item, posting date and time, company, voucher and detail identifiers, tracking fields and missing-rate choice. Permit zero when flagged on the row or cached as customer supplied. Accept only nonnegative returned rates, otherwise retain the old rate. Always recompute the rounded basic amount, but only source-only rows contribute to consumed cost.

**Conditions**

- A source exists. Reset and missing-rate enforcement default on.

**Formula**

Outgoing cost = sum of source-only stock quantity × basic rate rounded per row at basic amount precision.

**Evidence** [stock_entry.py L2463–2477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2463-L2477) `StockEntry.set_rate_for_outgoing_items`; [stock_entry.py L2479–2498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2479-L2498) `StockEntry.get_args_for_incoming_rate`

**Tests cited** `TestStockEntry.test_mapped_customer_provided_item_without_rate`, `TestStockEntry.test_repack_output_takes_the_consumed_value`

---

<a id="e-stk-entry-096"></a>

### E-STK-ENTRY-096 · Select outgoing valuation method

`defaulting` · trigger `called-by:set_rate_for_outgoing_items` · applies to Stock Entry · confidence medium

Prefer the cached Item valuation method then company method, using Stock Settings or FIFO only without company. Standard Cost uses the item standard rate for company and posting date. Otherwise prefer serialized bundle valuation then batch bundle valuation for tracked items, then nonblank direct serials or a direct batch only without bundle. These tracking branches return immediately with signed quantity as actual movement.

**Conditions**

- Outgoing rates are reset. A serialized item without individual serial valuation bypasses both tracking paths.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` suppresses batch pricing unless a supplied batch or bundle contains a batch using individual valuation.
- Item `use_serial_no_wise_valuation` enables individual pricing on serialized items.
- Stock Settings `do_not_use_batchwise_valuation` defaults to off.

**Open questions**

- How do the external serial and batch valuation engines resolve incomplete history?

**Evidence** [stock_entry.py L2466–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2466-L2471) `StockEntry.set_rate_for_outgoing_items`; [utils.py L415–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L415-L510) `_get_incoming_rate`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [stock_settings.json L433–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L433-L439) `<module>`

**Tests cited** `TestStockEntry.test_fifo_rate_for_serial_item_without_serial_wise_valuation`, `TestStockEntry.test_fifo_batch_rate_when_moving_average_batches_are_pooled`, `TestStockEntry.test_use_batch_wise_valuation_for_moving_average_item`

---

<a id="e-stk-entry-097"></a>

### E-STK-ENTRY-097 · Queue or average source cost

`calculation` · trigger `called-by:set_rate_for_outgoing_items` · applies to Stock Entry · confidence high

When tracking did not decide the rate, read the previous ledger as in [E-STK-ENTRY-078](/kb/rules/e-stk-entry-1/#e-stk-entry-078) without serial filtering. Moving Average uses its valuation rate. With a nonempty FIFO or LIFO queue remove the absolute negative demand in method order and average removed layers, using the whole queue for nonnegative demand. A missing result, including a missing standard cost, triggers [E-STK-ENTRY-092](/kb/rules/e-stk-entry-1/#e-stk-entry-092) and [E-STK-ENTRY-093](/kb/rules/e-stk-entry-1/#e-stk-entry-093) without tracking parameters. Numeric zero is retained.

**Conditions**

- No direct tracking branch returned a value.

**Formula**

Queue unit rate = total layer value / total layer quantity or zero for zero quantity.

**Evidence** [stock_entry.py L2466–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2466-L2471) `StockEntry.set_rate_for_outgoing_items`; [utils.py L511–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L511-L540) `_get_incoming_rate`; [utils.py L610–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L610-L621) `_get_fifo_lifo_rate`

**Tests cited** `TestStockEntry.test_fifo`, `TestStockEntry.test_fifo_rate_for_serial_item_without_serial_wise_valuation`

---

<a id="e-stk-entry-098"></a>

### E-STK-ENTRY-098 · Automatic and manual finished pools

`calculation` · trigger `called-by:set_basic_rate` · applies to Stock Entry · confidence high

Count only finished target rows without source. Sum automatic stock quantity excluding both manual and zero-permitted rows. Separately sum manual quantity and its unrounded value, even if zero permission is also set. Only strictly positive total manual value signals known manual cost.

**Conditions**

- Output pricing needs the eligible divisor and manual deduction.

**Formula**

Manual value = sum of stock quantity × basic rate.

**Evidence** [stock_entry.py L2500–2511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2500-L2511) `StockEntry.get_finished_items_qty`; [stock_entry.py L2513–2515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2513-L2515) `StockEntry.has_manually_rated_finished_items`; [stock_entry.py L2517–2527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2517-L2527) `StockEntry.get_manually_rated_finished_items`

**Tests cited** `TestStockEntry.test_manufacture_splits_cost_over_finished_good_rows`, `TestStockEntry.test_manufacture_takes_manually_rated_finished_good_value_out_of_cost`, `TestStockEntry.test_manufacture_gives_zero_valued_finished_good_row_no_cost`

---

<a id="e-stk-entry-099"></a>

### E-STK-ENTRY-099 · Bill residual percentage

`calculation` · trigger `called-by:set_basic_rate` · applies to Stock Entry · confidence high

Collect distinct linked secondary row names with nonzero stock quantity, without testing direction or pricing flag. Subtract the sum of their numeric allocation percentages belonging to the current bill from 100. No matching rows leave the full percentage.

**Conditions**

- A bill is linked for finished pricing.

**Formula**

Finished percentage = 100 − sum of matching percentages.

**Evidence** [stock_entry.py L2529–2541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2529-L2541) `StockEntry.get_finished_good_cost_allocation_per`

**Tests cited** `TestStockEntry.test_finished_good_takes_the_share_of_a_co_product_not_made`

---

<a id="e-stk-entry-100"></a>

### E-STK-ENTRY-100 · Repack residual value

`calculation` · trigger `called-by:set_basic_rate` · applies to Stock Entry · confidence high

Subtract deducted outputs and manual finished value from outgoing cost. During repost only, clamp this balance to at least zero. Divide by eligible finished quantity or return zero when no divisor exists.

**Conditions**

- Automatic Repack finished pricing is needed.

**Formula**

Rate = residual cost / automatic finished quantity before bill adjustment.

**Evidence** [stock_entry.py L2543–2549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2543-L2549) `StockEntry.get_basic_rate_for_repacked_items`

**Tests cited** `TestStockEntry.test_repack_output_takes_the_consumed_value`, `TestStockEntry.test_repack_output_stays_non_negative_after_repost`, `TestStockEntry.test_repack_takes_manual_finished_good_value_out_of_the_cost`, `TestStockEntry.test_repack_no_change_in_valuation`

---

<a id="e-stk-entry-101"></a>

### E-STK-ENTRY-101 · Secondary valuation without bill link

`defaulting` · trigger `validate` · applies to Stock Entry · confidence high

In Manufacture and Repack skip bill-linked rows. Without a secondary type clear a populated valuation mode and manual flag together, otherwise leave an already blank mode alone. For typed rows default blank mode to Valuation Rate and set the manual flag exactly when mode is Manual.

**Conditions**

- A Manufacture or Repack row lacks a bill secondary link.

**Refused when**

- Reject percentage component costing on an unlinked secondary and suggest either individual valuation or manual pricing.

**Evidence** [stock_entry.py L401–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L401-L403) `StockEntry.validate`; [stock_entry.py L2551–2575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2551-L2575) `StockEntry.set_bomless_secondary_valuation_types`

**Tests cited** `TestStockEntry.test_bomless_manufacture_entry_secondary_valuation_types`

---

<a id="e-stk-entry-102"></a>

### E-STK-ENTRY-102 · Deducted output amount

`calculation` · trigger `called-by:get_basic_rate_for_manufactured_item,get_basic_rate_for_repacked_items,set_basic_rate` · applies to Stock Entry · confidence high

Sum basic amounts across all own-cost rows under [E-STK-ENTRY-002](/kb/rules/e-stk-entry-1/#e-stk-entry-002) and all subassembly secondary rows, counting each qualifying row once. A nested row requires a header bill, a secondary link and a cached parent differing from that bill.

**Conditions**

- The caller needs output deductions.

**Formula**

Deduction = sum of qualifying basic amounts.

**Evidence** [stock_entry.py L2577–2579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2577-L2579) `StockEntry.get_costed_out_items_cost`; [stock_entry.py L2581–2582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2581-L2582) `StockEntry.is_costed_out`; [stock_entry.py L2584–2591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2584-L2591) `StockEntry.is_sub_assembly_secondary_item`

**Tests cited** `TestStockEntry.test_manufacture_balances_secondary_item_added_without_a_bom`, `TestStockEntry.test_repack_allocates_cost_to_secondary_item`, `TestStockEntry.test_manufacture_entry_with_manual_secondary_item`

---

<a id="e-stk-entry-103"></a>

### E-STK-ENTRY-103 · Nested component basis

`calculation` · trigger `called-by:set_basic_rate` · applies to Stock Entry · confidence high

Read parent bill and stock yield from the linked secondary. Zero yield returns zero. Multiply its per-finished-unit yield from [E-STK-ENTRY-003](/kb/rules/e-stk-entry-1/#e-stk-entry-003), default zero, by completion and divide by parent stock yield to obtain bill runs. Sum parent explosion quantities times runs times consumed rates defaulting to zero. Subtract internal secondary costs for runs times cached parent bill quantity, flooring the result at zero.

**Conditions**

- A nested percentage row requires valuation.

**Formula**

Nested basis = maximum of zero and extended component costs less internal secondary costs.

**Evidence** [stock_entry.py L2593–2615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2593-L2615) `StockEntry.get_sub_assembly_component_cost`

---

<a id="e-stk-entry-104"></a>

### E-STK-ENTRY-104 · Effective component rate

`calculation` · trigger `called-by:get_sub_assembly_component_cost` · applies to Stock Entry · confidence high

Use current details unless [E-STK-ENTRY-094](/kb/rules/e-stk-entry-1/#e-stk-entry-094) qualifies for separate consumption costing, then fetch details of those consumption entries. Sum stock quantities and basic amounts on source rows by original or actual code. Sum required quantities by code from current bill and company for completed quantity. Omit zero consumed totals.

**Conditions**

- A nested component basis is being calculated.

**Formula**

Rate per effective item = summed basic amount / larger of consumed and required quantities.

**Evidence** [stock_entry.py L2617–2644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2617-L2644) `StockEntry.get_consumed_rates`

---

<a id="e-stk-entry-105"></a>

### E-STK-ENTRY-105 · Internal secondary deductions

`calculation` · trigger `called-by:get_sub_assembly_component_cost` · applies to Stock Entry · confidence high

For each detail represented among descendants of the current subassembly, prorate its basic amount by the subassembly’s share of overall expected output. Skip a zero denominator. Otherwise deduct the entire amount for a linked own-cost row directly parented by this subassembly. Sum all contributions.

**Conditions**

- A nested bill and quantity are supplied.

**Formula**

Prorated deduction = basic amount × local unit yield × local quantity / (top unit yield × header completion).

**Evidence** [stock_entry.py L2646–2665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2646-L2665) `StockEntry.get_secondary_items_cost_within`

---

<a id="e-stk-entry-106"></a>

### E-STK-ENTRY-106 · Secondary pool from separate consumption

`calculation` · trigger `called-by:set_basic_rate` · applies to Stock Entry · confidence high

Use outgoing cost as supplied unless it is falsy on Manufacture with a work order, both consumption switches and submitted consumption entries. Then left join submitted Material Consumption for Manufacture entries of this order to all their details and use the summed valuation extensions or zero. No source filter applies to that sum.

**Conditions**

- Only qualifying zero-cost Manufacture switches to separate entry cost.

**Settings**

- Manufacturing Settings `material_consumption` and `get_rm_cost_from_consumption_entry` must both be enabled.
- Manufacturing Settings `material_consumption` defaults to off.
- Manufacturing Settings `get_rm_cost_from_consumption_entry` defaults to off.

**Formula**

Separate cost = sum of `valuation_rate` × `transfer_qty`.

**Evidence** [stock_entry.py L2675–2687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2675-L2687) `StockEntry.get_secondary_items_cost_basis`; [stock_entry.py L2689–2703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2689-L2703) `StockEntry._fetch_consumption_entry_cost`; [manufacturing_settings.json L115–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L115-L121) `<module>`; [manufacturing_settings.json L191–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L191-L197) `<module>`

**Tests cited** `TestStockEntry.test_secondary_item_allocation_uses_consumption_entry_cost`, `TestStockEntry.test_manufacture_keeps_the_cost_of_its_consumption_entry`

---

<a id="e-stk-entry-107"></a>

### E-STK-ENTRY-107 · Exclusive manufacture costing

`validation` · trigger `called-by:set_basic_rate` · applies to Stock Entry · confidence high

When calculating an automatic Manufacture rate with separate costing and existing consumption entries, prohibit ordinary material rows, then check for another submitted Manufacture on that order excluding the current name. If both checks pass replace outgoing cost with the separate cost from [E-STK-ENTRY-106](/kb/rules/e-stk-entry-1/#e-stk-entry-106).

**Conditions**

- Manufacturing Settings `material_consumption` and `get_rm_cost_from_consumption_entry` are on, a work order exists and it has submitted consumption.

**Settings**

- Manufacturing Settings `material_consumption` defaults to off.
- Manufacturing Settings `get_rm_cost_from_consumption_entry` defaults to off.

**Refused when**

- Reject any row lacking finished flag, secondary type and valuation type together and direct consumption to a separate entry.
- Reject any other submitted manufacture for that order and explain the single-entry restriction.

**Evidence** [stock_entry.py L2705–2751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2705-L2751) `StockEntry.get_basic_rate_for_manufactured_item`; [manufacturing_settings.json L115–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L115-L121) `<module>`; [manufacturing_settings.json L191–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L191-L197) `<module>`

**Tests cited** `TestStockEntry.test_work_order_manufacture_with_material_consumption`, `TestStockEntry.test_manufacture_keeps_the_cost_of_its_consumption_entry`

---

<a id="e-stk-entry-108"></a>

### E-STK-ENTRY-108 · Manufacture estimate and residual

`calculation` · trigger `called-by:set_basic_rate` · applies to Stock Entry · confidence high

Only when continuous consumption is on and the combined separate-cost switch and work-order condition fails, estimate missing outgoing cost if both cost and consumption basis are absent. Request unsplit bill inputs for automatic plus manual finished quantity and sum quantity times rate. Otherwise retain actual cost including zero. Subtract deducted outputs and manual cost, clamp negative residual only during repost and return zero without automatic quantity.

**Conditions**

- An automatic Manufacture rate is requested after applicable separate consumption checks.

**Formula**

Pre-allocation rate = residual / automatic finished stock quantity when nonzero.

**Evidence** [stock_entry.py L2705–2715](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2705-L2715) `StockEntry.get_basic_rate_for_manufactured_item`; [stock_entry.py L2751–2765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2751-L2765) `StockEntry.get_basic_rate_for_manufactured_item`

**Tests cited** `TestStockEntry.test_manufacture_never_gives_finished_good_row_a_negative_rate`, `TestStockEntry.test_manufacture_keeps_zero_left_by_manually_rated_row_over_bom_cost`, `TestStockEntry.test_manufacture_does_not_fall_back_to_bom_cost_for_free_raw_material`, `TestStockEntry.test_manufacture_with_zero_valued_consumption_entry`, `TestStockEntry.test_manufacture_after_partial_consumption_entry`

---

<a id="e-stk-entry-109"></a>

### E-STK-ENTRY-109 · Convert additional charges

`calculation` · trigger `called-by:calculate_rate_and_amount` · applies to Stock Entry · confidence high

Fill missing account currency from the cached expense account or company currency. Force exchange rate one for company currency. Preserve populated foreign rates or request one for posting date, account, currency and company. Round charge amount at its own precision before multiplication and round converted cost again at base field precision.

**Conditions**

- Additional costs are present during pricing.

**Refused when**

- If a rate remains falsy, reject and identify the row requiring exchange data.

**Formula**

`base_amount` = round(round(amount, amount precision) × `exchange_rate`, base precision).

**Evidence** [stock_entry.py L2294–2294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2294-L2294) `StockEntry.calculate_rate_and_amount`; [taxes_and_totals.py L1609–1614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1609-L1614) `init_landed_taxes_and_totals.__init__`; [taxes_and_totals.py L1616–1621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1616-L1621) `init_landed_taxes_and_totals.set_account_currency`; [taxes_and_totals.py L1623–1637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1623-L1637) `init_landed_taxes_and_totals.set_exchange_rate`; [taxes_and_totals.py L1639–1642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1639-L1642) `init_landed_taxes_and_totals.set_amounts_in_company_currency`

---

<a id="e-stk-entry-110"></a>

### E-STK-ENTRY-110 · Assign additional cost totals

`calculation` · trigger `called-by:calculate_rate_and_amount` · applies to Stock Entry · confidence high

Clear the charge table when no target row has an item code. Sum remaining base amounts into `total_additional_costs`. Reset every row’s additional cost to zero then add each allocated base share, rounding after every addition at that receiving row’s additional cost precision.

**Conditions**

- The pricing pipeline has converted charges.

**Formula**

Header charge total = sum of base amounts.

**Evidence** [stock_entry.py L2767–2778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2767-L2778) `StockEntry.distribute_additional_costs`

**Tests cited** `TestStockEntry.test_additional_cost_distribution_manufacture`, `TestStockEntry.test_additional_cost_distribution_manufacture_zero_valued_items`, `TestStockEntry.test_additional_cost_distribution_zero_valued_items`, `TestStockEntry.test_batch_item_additional_cost_for_material_transfer_entry`

---

<a id="e-stk-entry-111"></a>

### E-STK-ENTRY-111 · Cost distribution weights

`calculation` · trigger `called-by:get_additional_cost_split` · applies to Stock Entry · confidence high

Use finished rows alone for Repack and Manufacture, otherwise every target row. Use basic amount as the basis when its sum is nonzero, switching the whole pool to stock quantities when that sum is zero.

**Conditions**

- Additional charges require allocation.

**Formula**

Weight = row basis / summed basis where nonzero.

**Evidence** [stock_entry.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2808-L2818) `StockEntry.get_additional_cost_allocation`

**Tests cited** `TestStockEntry.test_total_basic_amount_zero`, `TestStockEntry.test_additional_cost_distribution_manufacture`, `TestStockEntry.test_additional_cost_distribution_manufacture_zero_valued_items`, `TestStockEntry.test_additional_cost_distribution_zero_valued_items`, `TestStockEntry.test_additional_cost_distribution_non_manufacture`, `TestStockEntry.test_additional_cost_split_gives_nothing_to_a_zero_value_row`

---

<a id="e-stk-entry-112"></a>

### E-STK-ENTRY-112 · Preserve charges by expense account

`calculation` · trigger `called-by:distribute_additional_costs,get_gl_entries` · applies to Stock Entry · confidence high

For each expense account sum amounts and base amounts separately in encounter order. With a nonzero denominator from [E-STK-ENTRY-111](/kb/rules/e-stk-entry-1/#e-stk-entry-111) split both totals independently using first eligible row additional cost precision. In row order accumulate weights and round each cumulative extension before subtracting its predecessor, initially zero. Round each difference again and return row, account and both shares. Zero total basis yields no allocations.

**Conditions**

- The same allocation is used for valuation and expense postings.

**Formula**

Share = round(round(account total × cumulative weight) − previous rounded extension).

**Evidence** [stock_entry.py L2780–2797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2780-L2797) `StockEntry.get_additional_cost_split`; [stock_entry.py L2799–2806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2799-L2806) `StockEntry.get_additional_costs_by_account`; [stock_entry.py L6207–6217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6207-L6217) `split_by_weights`

**Tests cited** `TestStockEntry.test_additional_cost_split_over_equal_rows_adds_up_to_the_cost`, `TestStockEntry.test_additional_cost_gl_matches_valuation_split`, `TestStockEntry.test_additional_cost_split_gives_nothing_to_a_zero_value_row`

---

<a id="e-stk-entry-113"></a>

### E-STK-ENTRY-113 · Row valuation after costs

`calculation` · trigger `called-by:calculate_rate_and_amount` · applies to Stock Entry · confidence high

For nonzero stock quantity add basic amount, additional cost and landed voucher amount and round the sum at row amount precision. Set the unit rate independently without rounding. Skip source rows when outgoing reset is explicitly false, which is not the default. Zero quantities retain their prior fields.

**Conditions**

- Stock quantity is truthy and outgoing reset is enabled or the row has no source.

**Formula**

Valuation rate = basic rate + (additional cost + landed voucher amount) / stock quantity.

**Evidence** [stock_entry.py L2820–2833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2820-L2833) `StockEntry.update_valuation_rate`

**Tests cited** `TestStockEntry.test_repack_output_keeps_its_landed_cost`, `TestStockEntry.test_stock_entry_amount`, `TestStockEntry.test_batch_item_additional_cost_for_material_transfer_entry`

---

<a id="e-stk-entry-114"></a>

### E-STK-ENTRY-114 · Header movement totals

`calculation` · trigger `called-by:calculate_rate_and_amount` · applies to Stock Entry · confidence high

Reset both directional totals to zero. Add numeric row amount to incoming for each target and outgoing for each source, counting transfers on both sides. Store the difference. Clear `total_amount` for Manufacture and Repack and otherwise sum each row once.

**Conditions**

- Row valuations have been computed.

**Formula**

Difference = incoming − outgoing.

**Evidence** [stock_entry.py L2835–2843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2835-L2843) `StockEntry.set_total_incoming_outgoing_value`; [stock_entry.py L2845–2848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2845-L2848) `StockEntry.set_total_amount`

**Tests cited** `TestStockEntry.test_stock_entry_amount`

---

<a id="e-stk-entry-115"></a>

### E-STK-ENTRY-115 · Type and purpose resolution

`defaulting` · trigger `called-by:validate,make_stock_entry` · applies to Stock Entry · confidence high

When asked to derive type and purpose exists, assign the cached standard Stock Entry Type name for that purpose. In the reverse direction fill only an absent purpose from a selected type. Neither operation checks consistency of two populated values.

**Conditions**

- Forward lookup needs purpose. Reverse lookup needs type and blank purpose.

**Evidence** [stock_entry.py L2850–2854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2850-L2854) `StockEntry.set_stock_entry_type`; [stock_entry.py L2856–2858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2856-L2858) `StockEntry.set_purpose_for_stock_entry`

---

<a id="e-stk-entry-116"></a>

### E-STK-ENTRY-116 · Resize outbound tracking

`state` · trigger `validate` · applies to Stock Entry · confidence high

Find row item names flagged serialized or batched. If none exit. Prepare inward subcontract selections even for drafts then stop for draft status. For tracked source rows outside direct-field mode resize an existing bundle when absolute cached total differs from absolute stock quantity. Use outward direction, negative stock quantity, source, existing bundle, earlier picks and row-specific reserved selections.

**Conditions**

- A nondraft tracked source row uses bundle mode and has unequal absolute quantities.

**Evidence** [stock_entry.py L2860–2897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2860-L2897) `StockEntry.make_serial_and_batch_bundle_for_outward`; [stock_entry.py L6160–6164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6160-L6164) `is_bundle_resized`; [serial_batch_bundle.py L1751–1763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1751-L1763) `get_serial_or_batch_items`

**Tests cited** `TestStockEntry.test_serial_batch_bundle_type_of_transaction`

---

<a id="e-stk-entry-117"></a>

### E-STK-ENTRY-117 · Automatic outward bundles

`state` · trigger `validate` · applies to Stock Entry · confidence high

For eligible rows in [E-STK-ENTRY-116](/kb/rules/e-stk-entry-1/#e-stk-entry-116) without a bundle create an unsubmitted outward bundle with item, source, company, posting instant, voucher type, detail, negative stock demand and row reservation choices. Pass previous picks to avoid reuse. For any created or resized bundle accumulate serial names and signed batch quantities by batch and warehouse and assign the bundle name. Unchanged bundles do not feed these accumulators.

**Conditions**

- The row is eligible and unbundled for creation. Only returned bundle documents update pick history.

**Settings**

- Stock Settings `auto_create_serial_and_batch_bundle_for_outward` enables new bundle creation.
- Stock Settings `auto_create_serial_and_batch_bundle_for_outward` defaults to on.

**Evidence** [stock_entry.py L2898–2932](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2898-L2932) `StockEntry.make_serial_and_batch_bundle_for_outward`; [stock_settings.json L357–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L357-L363) `<module>`

**Tests cited** `TestStockEntry.test_auto_picked_batches_differ_across_rows`, `TestStockEntry.test_transfer_with_picked_and_auto_picked_rows_keeps_batch_qty`

---

<a id="e-stk-entry-118"></a>

### E-STK-ENTRY-118 · Inward subcontract reservation pool

`calculation` · trigger `validate` · applies to Stock Entry · confidence high

For Return Raw Material to Customer, Subcontracting Delivery or Subcontracting Return gather distinct populated inward order detail links. Join submitted reservations for those voucher details to tracking entries with positive availability, grouped into lists by detail in reservation creation then child index order. No references yield an empty pool. Other purposes return empty serial and batch maps.

**Conditions**

- One of the three inward purposes has tracked items.

**Formula**

Available = delivered quantity for Subcontracting Return, otherwise reserved child quantity less delivered quantity.

**Evidence** [stock_entry.py L2934–2955](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2934-L2955) `StockEntry.set_serial_batch_fields_for_subcontracting_inward`; [stock_entry.py L2981–3010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2981-L3010) `StockEntry.get_reserved_entries_by_scio_detail`

---

<a id="e-stk-entry-119"></a>

### E-STK-ENTRY-119 · Honor unchanged bundles first

`state` · trigger `validate` · applies to Stock Entry · confidence high

Index bundled rows whose absolute stock quantity equals the absolute cached bundle total by bundle. Fetch their child entries by parent ordered by index and consume each absolute quantity from the associated inward detail pool, restricting to its serial if present and its batch. No matching rows leave the pool untouched.

**Conditions**

- [E-STK-ENTRY-118](/kb/rules/e-stk-entry-1/#e-stk-entry-118) is active with unchanged bundles.

**Evidence** [stock_entry.py L3012–3033](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3012-L3033) `StockEntry.take_bundled_entries`; [stock_entry.py L6160–6164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6160-L6164) `is_bundle_resized`

---

<a id="e-stk-entry-120"></a>

### E-STK-ENTRY-120 · Draw reserved tracking

`calculation` · trigger `called-by:set_serial_batch_fields_for_subcontracting_inward,take_bundled_entries` · applies to Stock Entry · confidence high

Traverse reservation entries until remaining demand rounds nonpositive at Serial and Batch Entry quantity precision. Skip availability rounding nonpositive, serials already selected in this draw and mismatches to either supplied filter. Subtract the unrounded lesser of demand and availability from both and append serials and sum batch amounts independently.

**Conditions**

- A reservation list and quantity are supplied, optionally with accepted serials and batch.

**Formula**

Draw = minimum of available quantity and remaining demand.

**Evidence** [stock_entry.py L6184–6204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6184-L6204) `take_reserved_entries`

---
