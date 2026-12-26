---
title: "E-MFG-BOM-PLAN: rules 241 to 367"
description: "Rule catalogue for Bills of material, production planning and scheduling, part 3 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 6 for [Bills of material, production planning and scheduling](/kb/manufacturing/e-mfg-bom-plan/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-mfg-bom-plan-241"></a>

### E-MFG-BOM-PLAN-241 · BOM list page title

`report` · trigger `called-by:framework web list view` · applies to BOM · confidence high

The public BOM list context sets its page title to the words Bill of Materials and adds nothing else.

**Evidence** [bom.py L1769–1770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1769-L1770) `get_list_context`

---

<a id="e-mfg-bom-plan-242"></a>

### E-MFG-BOM-PLAN-242 · Which BOM table is read and how rows are grouped

`data-model` · trigger `called-by:get_bom_items_as_dict` · applies to BOM · confidence high

BOM item reads check read permission only when the caller passes `ignore_permissions` as false (the default is true). By default rows are grouped by item, stock unit and operation, and `fetch_exploded` (default on) reads the exploded list, otherwise the direct component rows. A BOM that tracks semi-finished goods always reads direct rows, grouped by item, operation row and stock unit. A secondary item request reads the secondary item rows, grouped by item and secondary item type, whatever the other options say. Columns that are not summed take the value of one row of each group, and rows are ordered by row position.

**Refused when**

- `ignore_permissions` is false and the user may not read the BOM: framework permission error.

**Porting notes**

- The query relies on the database returning arbitrary values for non-grouped columns, for example the rate, warehouse or sub-assembly BOM of merged rows; a port must choose the row explicitly.

**Evidence** [bom.py L1778–1800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1778-L1800) `get_bom_items_as_dict`; [bom.py L1824–1830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1824-L1830) `get_bom_items_as_dict`

**Tests cited** `TestBOM.test_get_items_as_dict_only_checks_permission_when_asked`

---

<a id="e-mfg-bom-plan-243"></a>

### E-MFG-BOM-PLAN-243 · Scaled quantities, amounts and stock filter of BOM item reads

`calculation` · trigger `called-by:get_bom_items_as_dict` · applies to BOM · confidence high

Each returned quantity and stock quantity is the sum over the grouped rows of row quantity divided by BOM `quantity`, times the requested `qty` (default 1), computed from the rows rather than stored per-unit figures and not rounded. Only stock items are returned unless `include_non_stock_items` is set; a direct-row read also keeps phantom rows. Direct-row reads return `rate` as `base_rate`, divided by `conversion_factor` (1 when empty or zero) when `fetch_qty_in_stock_uom` is on (the default), and sum stock quantity, or the row-unit `qty` when it is off. Exploded reads always sum `stock_qty` and return the exploded row rate. Every row also carries the Item Default warehouse, expense account and buying cost center of the company.

**Porting notes**

- For direct rows the `amount` expression multiplies stock quantity by the row's own `rate` column (BOM currency, per row unit), not by the returned company-currency stock-unit rate, so it is inconsistent when the unit or currency differs.

**Formula**

qty = sum(row quantity / bom.quantity) * qty; amount = sum(stock_qty / bom.quantity) * rate * qty

**Evidence** [bom.py L1803–1848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1803-L1848) `get_bom_items_as_dict`; [bom.py L1860–1876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1860-L1876) `get_bom_items_as_dict`

**Tests cited** `TestBOM.test_get_items_rate_in_stock_uom`, `TestBOM.test_get_items_exploded`

---

<a id="e-mfg-bom-plan-244"></a>

### E-MFG-BOM-PLAN-244 · Secondary rows returned for a BOM

`data-model` · trigger `called-by:get_bom_items_as_dict` · applies to BOM · confidence high

A secondary item read returns, per group, the item description, `cost_allocation_per`, the process loss quantity scaled to the requested quantity, `secondary_item_type`, the row name, `valuation_type` and `manual_rate` (the row `base_cost` divided by its `stock_qty`, empty when that quantity is 0). It returns no rate or amount. Only stock items are returned unless `include_non_stock_items` is set.

**Formula**

process_loss_qty = sum(process_loss_qty / bom.quantity) * qty; manual_rate = base_cost / stock_qty

**Evidence** [bom.py L1849–1859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1849-L1859) `get_bom_items_as_dict`; [bom.py L1827–1832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1827-L1832) `get_bom_items_as_dict`

---

<a id="e-mfg-bom-plan-245"></a>

### E-MFG-BOM-PLAN-245 · Merging rows and expanding phantoms

`calculation` · trigger `called-by:get_bom_items_as_dict` · applies to BOM · confidence high

The grouped rows are collected into a dictionary keyed by item code; a secondary item read uses item and secondary item type (empty string if none). A row with an operation row number is keyed by item and operation row, and a row with an operation name is keyed by item and operation, the name taking precedence. A phantom row (`is_phantom_item`) is not returned itself: its `bom_no` is read with the same options for the row's scaled stock quantity, and each returned entry is added under its own key. When a key already exists, only `qty` is added to it; amount and all other values stay those of the first entry.

**Evidence** [bom.py L1878–1911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1878-L1911) `get_bom_items_as_dict`

**Tests cited** `TestBOM.test_get_items_explodes_phantom_row_by_stock_qty`

---

<a id="e-mfg-bom-plan-246"></a>

### E-MFG-BOM-PLAN-246 · Company defaults on BOM items

`defaulting` · trigger `called-by:get_bom_items_as_dict` · applies to BOM · confidence high

After collecting the entries, an `expense_account` or `cost_center` that is empty or belongs to a different company is replaced by the company's `stock_adjustment_account` or `cost_center` respectively. A `default_warehouse` that is empty or belongs to a different company is set to no warehouse.

**Evidence** [bom.py L1913–1939](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1913-L1939) `get_bom_items_as_dict`

---

<a id="e-mfg-bom-plan-247"></a>

### E-MFG-BOM-PLAN-247 · BOM items service

`permission` · trigger `api:erpnext.manufacturing.doctype.bom.bom.get_bom_items` · applies to BOM · confidence high

With BOM read permission, returns items including non stock ones for a quantity (default 1, exploded by default), sorted by item code.

**Evidence** [bom.py L1942–1951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1942-L1951) `get_bom_items`

**Tests cited** `TestBOM.test_get_items_list`

---

<a id="e-mfg-bom-plan-248"></a>

### E-MFG-BOM-PLAN-248 · A finished row of a Stock Entry must match its BOM

`validation` · trigger `validate` · applies to Stock Entry, BOM · confidence high

On validating a Stock Entry, every item row that is a finished item (`is_finished_item`) and has a `bom_no` is checked, using `original_item` when set and otherwise the item code. The BOM must be usable (see [E-MFG-BOM-PLAN-250](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-250)). The item must then be a raw material of that BOM, one of its secondary items, or its finished item or that item's template; all comparisons ignore letter case. With no item only the usability check applies.

**Refused when**

- The BOM does not involve the item: refused, naming the BOM and item.

**Evidence** [bom.py L1954–1968](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1954-L1968) `validate_bom_no`; [bom.py L1988–1992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1988-L1992) `_bom_produces_item`; [stock_entry.py L3237–3241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3237-L3241) `StockEntry.validate_bom`; [stock_entry.py L396–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L396-L396) `StockEntry.validate`

---

<a id="e-mfg-bom-plan-249"></a>

### E-MFG-BOM-PLAN-249 · BOM must produce the item

`validation` · trigger `validate` · applies to BOM, Work Order, Production Plan, Master Production Schedule · confidence high

A production BOM check requires that the BOM is usable (see [E-MFG-BOM-PLAN-250](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-250)) and that its `item` equals the given item or the item's template (`variant_of`), ignoring letter case. It runs for each BOM component row that has a `bom_no`, for the `bom_no` of a Work Order, for the rows of a Production Plan and for the rows of a Master Production Schedule that have a BOM.

**Refused when**

- The BOM does not produce the item or its template: refused, naming the BOM and item.

**Evidence** [bom.py L1971–1975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1971-L1975) `validate_production_bom`; [bom.py L1988–1992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1988-L1992) `_bom_produces_item`; [bom.py L977–979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L977-L979) `BOM.validate_materials`; [work_order.py L341–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L341-L342) `WorkOrder.validate`; [production_plan.py L283–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L283-L286) `ProductionPlan.validate_boms`; [master_production_schedule.py L80–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L80-L81) `MasterProductionSchedule.validate_items`

**Tests cited** `TestBOM.test_sub_bom_that_only_consumes_the_row_item_is_rejected`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-250"></a>

### E-MFG-BOM-PLAN-250 · BOM must be active and submitted

`validation` · trigger `called-by:validate_production_bom; called-by:validate_bom_no` · applies to BOM · confidence high

A BOM referred to by another document through these checks is loaded and refused if it is not active. It is also refused if its `docstatus` is not 1, except when the framework runs in test mode. A BOM that does not exist fails when it is loaded.

**Refused when**

- The BOM is inactive.
- The BOM is not submitted (not enforced in test mode).

**Evidence** [bom.py L1978–1985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1978-L1985) `get_usable_bom`

---

<a id="e-mfg-bom-plan-251"></a>

### E-MFG-BOM-PLAN-251 · BOM tree view data

`report` · trigger `api:erpnext.manufacturing.doctype.bom.bom.get_children` · applies to BOM, Item · confidence high

The tree view returns the rows of one chosen BOM in row order. A missing parent, or a parent equal to the root label BOM, counts as no selection: a message asks the user to select a BOM and nothing is returned. The user needs permission on that BOM. The Item details (image, description, stock unit, item name, subcontracting flag) are read with the user's own list permissions and merged into each row, each row also carries the BOM `quantity` as the parent quantity, and a row is expandable when it has a sub BOM.

**Refused when**

- No BOM is selected: a message asks the user to select one and no rows are returned.
- The user lacks permission on the BOM: a permission error is raised.

**Edge cases**

- Each row must find its item among the Items the user may list. If the user may not list a component item, the whole call fails with an unhandled error instead of omitting the row.

**Evidence** [bom.py L1995–2033](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1995-L2033) `get_children`

**Tests cited** `TestBOM.test_bom_tree_returns_item_image_as_stored`

---

<a id="e-mfg-bom-plan-252"></a>

### E-MFG-BOM-PLAN-252 · Additional costs of a manufacture entry

`posting` · trigger `called-by:StockEntry.get_items; called-by:JobCard.make_stock_entry_for_semi_fg_item` · applies to Stock Entry · confidence high

Additional costs of a Manufacture entry are rebuilt from nothing: all existing `additional_costs` rows are removed, then the non stock item cost and the operation costs are added, both using the company's `default_operating_cost_account` as expense account. Get Items runs this for a Manufacture entry that has a BOM and a work order, before the process loss and finished item rows are set. Producing a semi-finished good from a Job Card runs it after recalculating the Work Order operating cost in memory.

**Evidence** [bom.py L2036–2045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2036-L2045) `add_additional_cost`; [stock_entry.py L4555–4563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4555-L4563) `StockEntry.get_items`; [job_card.py L2492–2495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2492-L2495) `JobCard.make_stock_entry_for_semi_fg_item`

---

<a id="e-mfg-bom-plan-253"></a>

### E-MFG-BOM-PLAN-253 · Rows used for non stock item cost

`data-model` · trigger `called-by:add_additional_cost` · applies to Stock Entry · confidence high

Non stock item cost is read from the Work Order's BOM (`bom_no` of the order, not of the entry). Without a Job Card, the exploded rows are used when the order has `use_multi_level_bom`, else the direct component rows. With a Job Card, the direct component rows that belong to the card (see [E-MFG-BOM-PLAN-255](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-255)) are used. Phantom rows are skipped, and amounts of repeated items are summed.

**Edge cases**

- A phantom direct row is skipped without expanding it here, so when direct rows are used the non stock components inside a phantom sub-assembly are not charged.

**Evidence** [bom.py L2048–2066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2048-L2066) `add_non_stock_items_cost`

---

<a id="e-mfg-bom-plan-254"></a>

### E-MFG-BOM-PLAN-254 · Non stock item cost amount

`calculation` · trigger `called-by:add_additional_cost` · applies to Stock Entry · confidence high

Of the collected items, only those whose Item has `is_stock_item` off (empty counts as off) are charged. For direct rows the company-currency `base_amount` is summed; for exploded rows the `amount`. Each sum is multiplied by the entry `fg_completed_qty` and divided by the BOM `quantity`, and the total is added as one unrounded Non stock items cost row against the given expense account. No row is added when the total is 0.

**Porting notes**

- For a Job Card entry that makes a semi-finished good, the entry quantity is in semi-finished units but is divided by the quantity of the Work Order BOM.

**Formula**

cost = sum over non stock items(amount * fg_completed_qty / bom.quantity)

**Evidence** [bom.py L2065–2092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2065-L2092) `add_non_stock_items_cost`; [bom.py L2049–2057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2049-L2057) `add_non_stock_items_cost`

---

<a id="e-mfg-bom-plan-255"></a>

### E-MFG-BOM-PLAN-255 · Which components a job card carries

`data-model` · trigger `called-by:add_non_stock_items_cost` · applies to Job Card · confidence high

A BOM row with an operation row number or an operation name is charged to a Job Card only if it is the card's own material: when both the row and the card have `operation_row_id`, the two numbers must be equal, otherwise the operation names must be equal. A row with neither is charged only on a card whose `finished_good` is the order's `production_item`.

**Evidence** [bom.py L2095–2099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2095-L2099) `_is_job_card_row`; [job_card.py L1674–1677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1674-L1677) `JobCard.is_own_material`

---

<a id="e-mfg-bom-plan-256"></a>

### E-MFG-BOM-PLAN-256 · Splitting operation cost by component

`calculation` · trigger `called-by:add_operating_cost_component_wise` · applies to Stock Entry · confidence high

An operation cost is split over the workstation cost components in row order in proportion to their `operating_cost` rates. The running share is the amount times the cumulative rate divided by the total rate, rounded to the precision of the Landed Cost Taxes and Charges `amount` field; each component gets that rounded running value minus what was already allocated, rounded again, so the shares add up to the rounded amount.

**Formula**

share = round(amount * cumulative rate / total rate) - allocated

**Evidence** [bom.py L2102–2111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2102-L2111) `_split_by_component_rate`

---

<a id="e-mfg-bom-plan-257"></a>

### E-MFG-BOM-PLAN-257 · Component wise operating cost rows

`posting` · trigger `called-by:add_operations_cost` · applies to Stock Entry · confidence high

Only a Work Order entry can be split by component. Its operations are taken in order (for a Job Card only the row equal to the card's `operation_id`). A row without `actual_operation_time` is ignored. A row is split only if its `actual_operating_cost` is non-zero, the total component rate is non-zero and the amount still to absorb (see [E-MFG-BOM-PLAN-260](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-260)) is greater than 0. One cost row per component is then added, even for a zero share, with the component's expense account for the entry's company or else the default operating cost account, and with `has_operating_cost`, the `operation_id`, the `operating_component` and the consumed `qty`.

**Evidence** [bom.py L2114–2160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2114-L2160) `add_operating_cost_component_wise`; [bom.py L2234–2237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2234-L2237) `get_component_account`

---

<a id="e-mfg-bom-plan-258"></a>

### E-MFG-BOM-PLAN-258 · Operations without components after a split

`posting` · trigger `called-by:add_operations_cost` · applies to Stock Entry · confidence high

If at least one operation was split into components, every processed operation that has actual operation time but no component rate then gets one ordinary operating cost row (see [E-MFG-BOM-PLAN-261](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-261)). Operations without actual operation time get no row in this case. The function returns whether any component rows were added; when none were, it adds nothing and the fallback rules apply.

**Evidence** [bom.py L2118–2131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2118-L2131) `add_operating_cost_component_wise`; [bom.py L2160–2166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2160-L2166) `add_operating_cost_component_wise`

---

<a id="e-mfg-bom-plan-259"></a>

### E-MFG-BOM-PLAN-259 · Workstation cost components

`data-model` · trigger `called-by:add_operating_cost_component_wise` · applies to BOM · confidence high

The cost components of an operation are the Workstation Cost rows with `operating_cost` greater than 0, in row order, of the operation's workstation, or of its workstation type when it has no workstation.

**Evidence** [bom.py L2169–2179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2169-L2179) `_get_operating_components`

---

<a id="e-mfg-bom-plan-260"></a>

### E-MFG-BOM-PLAN-260 · Operation cost still to be absorbed

`calculation` · trigger `called-by:add_operations_cost` · applies to Stock Entry · confidence high

The cost of one operation for an entry depends on its `completed_qty`. When that is 0, the amount is `planned_operating_cost` divided by the order `qty` (0 if the order has no quantity), times the entry `fg_completed_qty`, with no cap and without deducting earlier entries. Otherwise the remaining cost is `actual_operating_cost` minus the cost already consumed, and the remaining quantity is `completed_qty` minus the largest quantity consumed by any component. Consumption is read from submitted Manufacture entries of the order for the same BOM and operation. If the remaining quantity is 0 or less, nothing is charged. The entry quantity (less `process_loss_qty` on a Job Card entry, rounded to the finished quantity precision) is capped at the remaining quantity, and the amount is remaining cost divided by remaining quantity times that quantity.

**Formula**

amount = (actual_operating_cost - consumed_cost) / remaining_qty * min(remaining_qty, qty)

**Evidence** [bom.py L2188–2207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2188-L2207) `_get_operation_cost_and_qty`; [stock_entry.py L6449–6470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6449-L6470) `get_consumed_operating_cost`

---

<a id="e-mfg-bom-plan-261"></a>

### E-MFG-BOM-PLAN-261 · Single operating cost row

`posting` · trigger `called-by:add_operations_cost` · applies to Stock Entry · confidence high

An operation amount greater than 0 is added as one cost row described as operating cost per Work Order or BOM, rounded to the precision of the cost amount field, flagged `has_operating_cost`, and carrying the `operation_id` and the consumed `qty` so that later entries can deduct it. A zero or negative amount adds no row.

**Evidence** [bom.py L2182–2185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2182-L2185) `_add_operation_cost`; [bom.py L2210–2220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2210-L2220) `_append_operating_cost`

---

<a id="e-mfg-bom-plan-262"></a>

### E-MFG-BOM-PLAN-262 · Finished-good based operating cost of the BOM tree

`posting` · trigger `called-by:add_operations_cost` · applies to Stock Entry · confidence high

When there is no Job Card and the order uses the multi-level BOM, the per-unit operating cost of the order's whole BOM tree, counting only the own cost of BOMs without operations (the top BOM included), is multiplied by the entry `fg_completed_qty` and added as one rounded operating cost row flagged `has_operating_cost`. No row is added when that unit cost is 0.

**Evidence** [bom.py L2223–2230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2223-L2230) `_add_fg_based_operating_cost`; [bom.py L2657–2661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2657-L2661) `_get_unit_operating_cost`; [bom.py L2210–2220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2210-L2220) `_append_operating_cost`

---

<a id="e-mfg-bom-plan-263"></a>

### E-MFG-BOM-PLAN-263 · Semi-finished good entries take no order-level additional or corrective cost

`validation` · trigger `called-by:add_operations_cost` · applies to Stock Entry, Job Card · confidence high

A Job Card whose `finished_good` is set and differs from the order's `production_item` makes a semi-finished good. Its entry receives neither the Work Order's additional operating cost nor its corrective operation cost; operation and non stock item costs are still added.

**Evidence** [bom.py L2240–2242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2240-L2242) `makes_semi_finished_good`; [bom.py L2249–2250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2249-L2250) `_add_additional_operating_cost`; [bom.py L2317–2322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2317-L2322) `add_operations_cost`

---

<a id="e-mfg-bom-plan-265"></a>

### E-MFG-BOM-PLAN-265 · Operating costs added to a Manufacture entry: entry gate and source choice

`calculation` · trigger `called-by:add_additional_cost` · applies to Stock Entry, Work Order, Job Card · confidence high

When additional costs are built for a Manufacture Stock Entry of a Work Order (`work_order`), the system first works out the remaining operating cost of the order for the entry's BOM (`bom_no`). Only when that figure is not zero are operating cost rows added. The system first tries the split by workstation cost component (`add_operating_cost_component_wise`); if that reports it added rows, the only further operating cost is the finished-good based cost of the BOM tree. In every case, whether or not the figure was zero, the Work Order's additional operating cost and then the corrective operation cost are considered afterwards.

**Conditions**

- A Work Order is given; the only caller, `add_additional_cost`, reads the order's company before this step.
- The finished-good based cost of the BOM tree is added only when there is no Job Card, the order uses the multi-level BOM (`use_multi_level_bom`) and the tree unit cost is non-zero; BOMs with operations contribute no own cost to it.

**Steps**

1. Get the remaining operating cost for the Work Order and `bom_no` (see [E-STK-ENTRY-240](/kb/rules/e-stk-entry-2/#e-stk-entry-240) and [E-STK-ENTRY-241](/kb/rules/e-stk-entry-3/#e-stk-entry-241)).
2. If it is non-zero, call `add_operating_cost_component_wise`, passing the Job Card when there is one.
3. If components were added, call `_add_fg_based_operating_cost`; otherwise follow the fallback rules.
4. Always call `_add_additional_operating_cost`, then evaluate the corrective cost.

**Edge cases**

- A negative remaining cost counts as non-zero and runs the branch.
- When the operations of the order leave a remaining figure of 0, the figure falls back to the BOM `base_operating_cost` divided by its `quantity`, so the branch can still run although every operation is fully absorbed.

**Evidence** [bom.py L2266–2297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2266-L2297) `add_operations_cost`; [bom.py L2036–2045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2036-L2045) `add_additional_cost`; [stock_entry.py L6483–6509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6483-L6509) `get_remaining_operating_cost`; [stock_entry.py L4555–4558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4555-L4558) `StockEntry`; [job_card.py L2490–2495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2490-L2495) `JobCard`; [bom.py L2223–2230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2223-L2230) `_add_fg_based_operating_cost`

---

<a id="e-mfg-bom-plan-266"></a>

### E-MFG-BOM-PLAN-266 · Fallback operating cost rows when no component split applies

`calculation` · trigger `called-by:add_operations_cost` · applies to Stock Entry, Work Order, Job Card · confidence high

If the component split added nothing and no Job Card is involved, the choice depends on the Work Order. When the order has operations and does not use the sub-assembly operating cost, each operation is charged separately and then the finished-good based cost of the BOM tree is added. Otherwise a single row is added for the remaining operating cost multiplied by the finished good quantity of the entry (`fg_completed_qty`). If a Job Card is involved, only the Work Order operations whose row name equals the card's `operation_id` are charged, and no finished-good based cost is added.

**Conditions**

- The remaining operating cost is non-zero.
- `add_operating_cost_component_wise` returned false.
- The finished-good based cost of the BOM tree is added only when there is no Job Card, the order uses the multi-level BOM (`use_multi_level_bom`) and the tree unit cost is non-zero; BOMs with operations contribute no own cost to it.

**Settings**

- Manufacturing Settings `set_op_cost_and_secondary_items_from_sub_assemblies`: together with the Work Order's `use_multi_level_bom` and a BOM number, forces the single row built from the BOM-tree unit cost.

**Edge cases**

- When no Job Card is involved and the component split added nothing, a Work Order without operations takes the single row (with a Job Card there is no operation to loop over, so this step adds no row); its remaining cost then comes from the BOM (`base_operating_cost` divided by `quantity`) when the BOM quantity is non-zero.
- The single row is rounded to the precision of the additional cost amount field by the appending helper.

**Formula**

row amount = remaining_operating_cost * fg_completed_qty

**Evidence** [bom.py L2274–2295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2274-L2295) `add_operations_cost`; [stock_entry.py L6473–6480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6473-L6480) `uses_sub_assembly_operating_cost`; [stock_entry.py L6504–6509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6504-L6509) `get_remaining_operating_cost`; [bom.py L2210–2220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2210-L2220) `_append_operating_cost`; [bom.py L2223–2230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2223-L2230) `_add_fg_based_operating_cost`

**Tests cited** `TestJobCard.test_operating_cost_without_workstation_costs_is_charged_per_unit`

---

<a id="e-mfg-bom-plan-267"></a>

### E-MFG-BOM-PLAN-267 · Work Order additional operating cost on a Manufacture entry

`calculation` · trigger `called-by:add_operations_cost` · applies to Stock Entry, Work Order, Job Card · confidence high

The Work Order's additional operating cost (`additional_operating_cost`) is spread evenly over the ordered quantity (`qty`) and charged for the finished good quantity of the entry (`fg_completed_qty`). The row is described as Additional Operating Cost, is booked to the operating cost expense account, and is not rounded by this step. Nothing is added when there is no Work Order, the additional cost or ordered quantity is zero or empty, or the entry comes from a Job Card that makes a semi-finished good (a `finished_good` that differs from the order's `production_item`).

**Conditions**

- Runs for every Manufacture entry that reaches the operating cost step, independently of the operating-cost branches.

**Formula**

amount = additional_operating_cost / qty * fg_completed_qty

**Evidence** [bom.py L2245–2263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2245-L2263) `_add_additional_operating_cost`; [bom.py L2240–2242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2240-L2242) `makes_semi_finished_good`; [bom.py L2297–2297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2297-L2297) `add_operations_cost`

**Tests cited** `TestWorkOrder.test_semi_fg_additional_operating_cost_is_booked_once`

---

<a id="e-mfg-bom-plan-268"></a>

### E-MFG-BOM-PLAN-268 · Corrective operation cost on a Manufacture entry

`calculation` · trigger `called-by:add_operations_cost` · applies to Stock Entry, Work Order, Job Card · confidence high

Unused corrective operation cost of the Work Order is spread over the finished good quantity that is completed by job cards but not yet produced, and charged for the entry's `fg_completed_qty`. It applies only when the order has a non-zero `corrective_operation_cost`, the entry does not make a semi-finished good, and the corrective-cost setting is on. The row is flagged `has_corrective_cost`, described as Corrective Operation Cost, booked to the operating cost expense account, and not rounded here.

**Conditions**

- A Work Order is given and `corrective_operation_cost` is non-zero.
- Not a Job Card whose `finished_good` differs from `production_item`.

**Settings**

- Manufacturing Settings `add_corrective_operation_cost_in_finished_good_valuation`, read as an integer flag; off or empty means no corrective cost is added.

**Edge cases**

- There is no guard for `max_qty` being zero (division fails) or negative (the amount changes sign).
- A negative remainder, when more has been booked than the order now carries, produces a negative row.

**Formula**

quantity left = completed capacity - produced_qty; amount = (corrective_operation_cost - amount already booked) / quantity left * fg_completed_qty

**Evidence** [bom.py L2317–2335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2317-L2335) `add_operations_cost`; [bom.py L2338–2343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2338-L2343) `_corrective_cost_enabled`; [bom.py L2240–2242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2240-L2242) `makes_semi_finished_good`

**Tests cited** `TestJobCard.test_if_corrective_jc_ops_cost_is_added_to_manufacture_stock_entry`, `TestWorkOrder.test_semi_fg_corrective_operation_cost_is_spread_over_finished_good_qty`

---

<a id="e-mfg-bom-plan-269"></a>

### E-MFG-BOM-PLAN-269 · Completed capacity used to spread corrective cost

`calculation` · trigger `called-by:add_operations_cost` · applies to Work Order, Job Card · confidence high

The quantity over which corrective cost is spread is taken from submitted, non-corrective Job Cards of the Work Order: the total completed quantity (`total_completed_qty`) is summed per operation and the smallest of those sums is used. When the order tracks semi-finished goods, only job cards whose `finished_good` is the order's `production_item` are counted. With no matching job cards the value is 0. The order's produced quantity (`produced_qty`) is then subtracted.

**Conditions**

- `docstatus` of the Job Card is 1 and `is_corrective_job_card` is 0.

**Steps**

1. Filter Job Cards by work order, submitted state and non-corrective flag.
2. Optionally restrict to the finished good when `track_semi_finished_goods` is set.
3. Group by operation, sum, and take the minimum, defaulting to 0.

**Evidence** [bom.py L2299–2315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2299-L2315) `add_operations_cost.get_max_operation_quantity`; [bom.py L2323–2323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2323-L2323) `add_operations_cost`

---

<a id="e-mfg-bom-plan-270"></a>

### E-MFG-BOM-PLAN-270 · Corrective cost already booked for a Work Order

`calculation` · trigger `called-by:add_operations_cost; called-by:_subcontracted_corrective_cost_per_unit` · applies to Work Order, Stock Entry, Subcontracting Receipt · confidence high

The corrective cost already consumed is the sum of `amount` over additional-cost rows (Landed Cost Taxes and Charges) flagged `has_corrective_cost` that sit either on a submitted Manufacture Stock Entry of the Work Order, or on a submitted Subcontracting Receipt and carry that Work Order in `work_order`. An empty sum counts as 0. Because only submitted documents count, drafts and cancelled documents release their share.

**Steps**

1. Select Stock Entry names with `docstatus` 1, this `work_order` and purpose Manufacture.
2. Sum the flagged rows belonging to those entries or to submitted receipt rows of this order.

**Edge cases**

- Negative rows on return receipts reduce the consumed total because amounts are summed as stored.

**Evidence** [bom.py L2346–2360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2346-L2360) `_utilised_corrective_cost`; [bom.py L2363–2373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2363-L2373) `_manufacture_stock_entries`

**Tests cited** `TestWorkOrder.test_returned_corrective_operation_cost_is_booked_again`

---

<a id="e-mfg-bom-plan-271"></a>

### E-MFG-BOM-PLAN-271 · Work Order costs booked on subcontracted final-operation receipt rows

`calculation` · trigger `called-by:SubcontractingReceipt.set_work_order_costs` · applies to Subcontracting Receipt, Work Order · confidence high

For each Work Order whose final operation was subcontracted, the system builds additional-cost rows per receipt item row: an Additional Operating Cost share and a Corrective Operation Cost share (flagged `has_corrective_cost`). Each row names the Work Order, the receipt item row and the Company's `default_operating_cost_account` as expense account. The additional cost per unit is the order's `additional_operating_cost` divided by its `qty`. A share type is emitted only when its per-unit value is non-zero, and then for every item row, even if that row's rounded share is 0. Amounts are rounded to the precision of the additional-cost amount field in the company currency.

**Conditions**

- Caller passes a map of receipt item row to quantity, in the order the rows are to be processed.

**Edge cases**

- The order quantity is not guarded against zero.

**Formula**

additional_per_unit = additional_operating_cost / qty

**Evidence** [bom.py L2376–2418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2376-L2418) `get_subcontracted_work_order_costs`

**Tests cited** `TestWorkOrder.test_subcontracted_final_operation_books_work_order_costs`, `TestWorkOrder.test_work_order_costs_are_booked_on_process_loss_qty_too`

---

<a id="e-mfg-bom-plan-272"></a>

### E-MFG-BOM-PLAN-272 · Which receipt rows receive Work Order costs, and how a user-picked account survives

`automation` · trigger `validate (additional cost rebuild); api:set_missing_values` · applies to Subcontracting Receipt, Work Order · confidence high

On a Subcontracting Receipt that is not a return against another receipt, previously generated Work Order cost rows (those with `work_order`) are removed and rebuilt. A receipt item qualifies when it has a Job Card, a row name and accepted plus process loss quantity above 0, and the card has a Work Order and its `finished_good` equals its `production_item`. The quantity used is `qty` plus `process_loss_qty`. An expense account the user had chosen on an earlier generated row is carried over, matched by Work Order, item row (by order only for a new document) and corrective flag.

**Evidence** [subcontracting_receipt.py L870–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L870-L875) `SubcontractingReceipt.set_additional_costs`; [subcontracting_receipt.py L879–898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L879-L898) `SubcontractingReceipt.set_work_order_costs`; [subcontracting_receipt.py L919–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L919-L944) `SubcontractingReceipt.get_final_operation_qty`; [bom.py L2376–2384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2376-L2384) `get_subcontracted_work_order_costs`

**Tests cited** `TestWorkOrder.test_work_order_costs_are_replaced_on_save`

---

<a id="e-mfg-bom-plan-273"></a>

### E-MFG-BOM-PLAN-273 · Cumulative rounding when splitting a per-unit cost over rows

`calculation` · trigger `called-by:get_subcontracted_work_order_costs` · applies to Subcontracting Receipt, Work Order · confidence high

A per-unit cost is split over an ordered list of quantities by rounding the running total rather than each share. For each quantity the cumulative quantity is updated, the cumulative cost is rounded to the given precision, and the share is that rounded total minus what was already allocated, rounded again. The shares therefore add up exactly to the rounded cost of the total quantity.

**Formula**

share i = round(round(rate * (quantities up to i), p) - amount allocated before i, p)

**Evidence** [bom.py L2421–2429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2421-L2429) `_split_per_unit_cost`

---

<a id="e-mfg-bom-plan-274"></a>

### E-MFG-BOM-PLAN-274 · Corrective cost per unit for a subcontracted receipt

`calculation` · trigger `called-by:get_subcontracted_work_order_costs` · applies to Subcontracting Receipt, Work Order · confidence high

The corrective cost per unit on a subcontracted receipt is the order's corrective operation cost not yet booked, divided by the quantity still to be received, but never by less than the quantity on this receipt. The quantity still to be received is the order's `qty` minus what submitted receipts have already received. The result is 0 when the order has no `corrective_operation_cost` or the corrective-cost setting is off.

**Settings**

- Manufacturing Settings `add_corrective_operation_cost_in_finished_good_valuation`.

**Edge cases**

- `receipt_qty` is the sum over all receipt rows of this order.
- The Work Order quantity is used because subcontracted job cards record no completed quantity.

**Formula**

remaining_qty = max(qty - received, receipt_qty); per_unit = (corrective_operation_cost - booked) / remaining_qty

**Evidence** [bom.py L2432–2440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2432-L2440) `_subcontracted_corrective_cost_per_unit`; [bom.py L2338–2343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2338-L2343) `_corrective_cost_enabled`; [bom.py L2385–2385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2385-L2385) `get_subcontracted_work_order_costs`

**Tests cited** `TestWorkOrder.test_rejected_return_leaves_the_corrective_cost_to_later_receipts`

---

<a id="e-mfg-bom-plan-275"></a>

### E-MFG-BOM-PLAN-275 · Quantity already received for a subcontracted final operation

`calculation` · trigger `called-by:_subcontracted_corrective_cost_per_unit` · applies to Subcontracting Receipt, Work Order · confidence high

Received quantity is the sum of `qty` plus `process_loss_qty` over submitted Subcontracting Receipt Items whose Job Card belongs to the Work Order, is subcontracted (`is_subcontracted`), is not corrective, and makes the order's `production_item`. Return rows are included (reducing the total) unless the return takes goods from the original row's rejected warehouse; such a return takes back no Work Order costs. An empty sum is 0.

**Conditions**

- The original row is found through `subcontracting_receipt_item`; a row is kept if it has no original rejected warehouse or its `warehouse` differs from it.

**Evidence** [bom.py L2443–2465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2443-L2465) `_subcontracted_qty_received`

**Tests cited** `TestWorkOrder.test_rejected_return_leaves_the_corrective_cost_to_later_receipts`

---

<a id="e-mfg-bom-plan-276"></a>

### E-MFG-BOM-PLAN-276 · BOM comparison: guards and result shape

`report` · trigger `api:erpnext.manufacturing.doctype.bom.bom.get_bom_diff` · applies to BOM · confidence high

The BOM comparison compares two BOMs. It refuses identical names, loads both and requires read permission on each. It takes the framework's field-level difference of the two documents and then discards its row-level results (`row_changed`, `added`, `removed`), recomputing them for the BOM child tables. The parent field changes (including name and document status) are kept.

**Conditions**

- Called by the BOM comparison tool page.

**Refused when**

- Both arguments name the same BOM: refused with a message naming the two.
- The user lacks read permission on either BOM (framework permission error).

**Evidence** [bom.py L2469–2489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2469-L2489) `get_bom_diff`; [version.py L205–225](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L205-L225) `get_diff`

**Tests cited** `TestBOM.test_get_bom_diff_checks_both_boms`

---

<a id="e-mfg-bom-plan-277"></a>

### E-MFG-BOM-PLAN-277 · BOM comparison: matching of child rows

`report` · trigger `called-by:get_bom_diff` · applies to BOM · confidence high

Only four child tables are compared: operations (matched by `operation`), items, secondary items and exploded items (each matched by `item_code`); other fields and tables are skipped. Old rows are grouped by the identifier. In a first pass each new row removes the first old row of the same identifier that has no field difference from it. Remaining new rows are then paired, in order, with the next remaining old row of the same identifier. A new row with no candidate is reported as added, a pair with field differences as changed (table, zero-based position in the second BOM, identifier, changed fields), and old rows left over as removed.

**Steps**

1. Skip fields that are not table fields or not one of the four tables.
2. Bucket the first BOM's rows by identifier.
3. Consume exact matches first.
4. Pair the rest positionally; classify added, changed, removed.

**Edge cases**

- Repeated rows of one item are therefore kept distinct.

**Evidence** [bom.py L2492–2518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2492-L2518) `diff_table_field`; [bom.py L2521–2524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2521-L2524) `pop_unchanged_row`; [bom.py L2527–2536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2527-L2536) `collect_row_changes`

**Tests cited** `TestBOM.test_bom_diff_preserves_repeated_rows`

---

<a id="e-mfg-bom-plan-278"></a>

### E-MFG-BOM-PLAN-278 · Item search for BOM item fields

`report` · trigger `api:erpnext.manufacturing.doctype.bom.bom.item_query; client` · applies to BOM, Item · confidence high

The item picker of the BOM form returns Items that are not disabled and whose end of life is after today (an empty end of life counts as 3099-12-31). With search text, an item matches when any of the Item search fields (or only the name when none are configured) contains the text, or when one of its barcodes contains it. Results respect the user's permissions, are ordered by `idx` descending then name then item name, and are paged by the given start and page length. Name, item name, item group, description and the other search fields are returned as lists.

**Conditions**

- Every caller filter is applied as a condition on the Item: field equals value, or operator and value when the supplied value is a list.
- If the filters name an `item_code` whose Item is not a template (`has_variants` off), templates are also excluded from the results.

**Edge cases**

- The barcode lookup is done separately and its item codes are added to the OR conditions.
- A supplied `item_code` filter is also applied as an ordinary equality filter along with all other filters.

**Evidence** [bom.py L2539–2595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2539-L2595) `item_query`

**Tests cited** `TestBOM.test_bom_item_query`, `TestBOM.test_bom_item_query_matches_item_code_colliding_with_another_barcode`, `TestBOM.test_bom_item_query_with_operator_filters`

---

<a id="e-mfg-bom-plan-279"></a>

### E-MFG-BOM-PLAN-279 · Item filters on the BOM form

`validation` · trigger `client` · applies to BOM · confidence high

In the BOM form the finished item picker offers only stock items for an ordinary BOM and only non-stock items for a phantom BOM; for a phantom BOM it also excludes fixed assets. The raw material picker offers only items with `include_item_in_manufacturing` set that are not fixed assets. These restrictions exist in the browser search; the search routine itself applies only what is passed to it.

**Evidence** [bom.js L73–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L73-L97) `<module>`; [bom.js L433–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L433-L438) `<module>`; [bom.py L2579–2584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2579-L2584) `item_query`

---

<a id="e-mfg-bom-plan-280"></a>

### E-MFG-BOM-PLAN-280 · Creating a variant BOM from a template BOM

`automation` · trigger `api:erpnext.manufacturing.doctype.bom.bom.make_variant_bom` · applies to BOM · confidence medium

A variant BOM is mapped from a submitted BOM and returned unsaved. Raw material rows whose item is a template (`has_variants`) are not copied, and a row's `bom_no` is not copied. Other parent fields and child tables follow the framework's default mapping. The new BOM then takes the variant item, its item name, description, stock unit as `uom` and its `allow_alternative_item` setting.

**Conditions**

- The source BOM must be submitted (document status 1).
- The framework checks create permission on the new BOM and read permission on the source.
- Offered in the BOM form for a BOM with `has_variants`.

**Refused when**

- The source BOM is not submitted: mapping is refused by the framework.

**Edge cases**

- A target document may be passed in, in which case the mapping writes into it instead of a new BOM.

**Open questions**

- The mapping code excludes `bom_no` from copying, but the framework mapper in this checkout appears to back-fill an empty excluded link to BOM with the source document name; which value the returned rows actually carry was not established.

**Evidence** [bom.py L2598–2643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2598-L2643) `make_variant_bom`; [bom.py L2608–2619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2608-L2619) `make_variant_bom.postprocess`; [bom.js L374–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L374-L382) `<module>`

**Tests cited** `TestBOM.test_generated_variant_bom`

---

<a id="e-mfg-bom-plan-281"></a>

### E-MFG-BOM-PLAN-281 · Variant rows replace template rows with quantities scaled to the BOM quantity

`calculation` · trigger `called-by:make_variant_bom` · applies to BOM · confidence high

For each variant chosen in place of a template row, a new raw material row is appended to the variant BOM. Its quantity is the dialog quantity, which is per one unit of the finished good, multiplied by the source BOM's `quantity` (1 when empty), and its stock quantity is that quantity times the row's `conversion_factor`, rounded to the stock quantity field precision. Rows copied from the source are not rescaled.

**Steps**

1. Remember how many rows were mapped.
2. Append variant rows with `add_variant_item`.
3. Rescale only the appended rows.

**Formula**

row.qty = dialog quantity * (source.quantity or 1); row.stock_qty = round(row.qty * conversion_factor)

**Evidence** [bom.py L2621–2625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2621-L2625) `make_variant_bom.postprocess`; [bom.js L660–671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L660-L671) `<module>`

**Tests cited** `TestBOM.test_variant_bom_keeps_qty_per_unit_of_the_template`

---

<a id="e-mfg-bom-plan-282"></a>

### E-MFG-BOM-PLAN-282 · Values of an appended variant raw material row

`defaulting` · trigger `called-by:make_variant_bom` · applies to BOM · confidence medium

Each chosen variant row takes the item's details, the warehouse and operation from the dialog, and the dialog unit of measure or the item's stock unit, with that unit's conversion factor. Stock quantity and required quantity are dialog quantity times conversion factor, rounded to the Work Order Item required quantity precision. A missing source warehouse is filled from the item's default warehouse for the company. The rate is obtained from the source BOM's costing method per stock unit, multiplied by the BOM `conversion_rate` (1 when empty), then stored per row unit (rate times conversion factor, rounded to the BOM Item rate precision); the amount is required quantity times the per-stock-unit rate.

**Conditions**

- The variant list may arrive as JSON text and is parsed.

**Edge cases**

- The amount set here is not recalculated when the appended row quantity is afterwards multiplied by the source BOM quantity.

**Open questions**

- The rate is converted to company currency before being stored on a BOM row; whether the BOM's later validation replaces it was not established here.

**Evidence** [work_order.py L3630–3661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3630-L3661) `add_variant_item`; [work_order.py L3670–3683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3670-L3683) `_variant_row_qty`; [work_order.py L3686–3700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3686-L3700) `get_raw_material_rate`; [bom.py L2621–2625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2621-L2625) `make_variant_bom.postprocess`

**Tests cited** `TestBOM.test_variant_bom_keeps_the_template_row_uom`

---

<a id="e-mfg-bom-plan-284"></a>

### E-MFG-BOM-PLAN-284 · Operating cost per unit of a BOM tree, in company currency

`calculation` · trigger `called-by:_add_fg_based_operating_cost; called-by:get_remaining_operating_cost; called-by:StockEntry` · applies to BOM, Work Order, Stock Entry · confidence high

The per-unit operating cost of a BOM tree is its own operating cost per unit plus, for every submitted sub-assembly row, that row's stock quantity divided by the parent quantity times the sub-assembly's per-unit cost, applied recursively. The total is converted with the top BOM's `conversion_rate` (1 when empty or zero) and added to any starting cost passed in. A BOM quantity of zero or empty counts as 1. When the caller asks to skip BOMs that have operations, such a BOM contributes no own cost but its sub-assemblies are still counted.

**Edge cases**

- Each sub-BOM is computed once and reused.
- Only the top BOM's conversion rate is applied, so child costs are assumed to be in the same currency.
- Process loss does not reduce the divisor.

**Formula**

unit(bom) = own operating cost/quantity + sum(stock_qty/quantity * unit(child)); result = op_cost + unit(root) * conversion_rate

**Evidence** [bom.py L2646–2650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2646-L2650) `get_op_cost_from_sub_assemblies`; [bom.py L2653–2672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2653-L2672) `_get_unit_operating_cost`

**Tests cited** `TestBOM.test_operating_cost_from_sub_assemblies_covers_the_whole_tree`, `TestBOM.test_operating_cost_from_sub_assemblies_is_in_company_currency`

---

<a id="e-mfg-bom-plan-285"></a>

### E-MFG-BOM-PLAN-285 · Process loss quantity of a BOM secondary item row

`calculation` · trigger `called-by:BOM.set_process_loss_qty; called-by:BOM._set_own_cost_secondary_items` · applies to BOM · confidence high

The process loss quantity of a secondary item row is its stock quantity times the process loss percentage divided by 100, rounded to the precision of the process loss quantity field, and capped at the row's stock quantity because rounding could otherwise exceed it.

**Formula**

loss = min(round(stock_qty * process_loss_per / 100), stock_qty)

**Evidence** [bom.py L2675–2680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2675-L2680) `get_secondary_process_loss_qty`; [bom.py L1334–1338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1334-L1338) `BOM._set_own_cost_secondary_items`; [bom.py L1627–1628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1627-L1628) `BOM.set_process_loss_qty`

**Tests cited** `TestBOM.test_valuation_rate_secondary_item_loss_rounded_above_its_qty_is_capped`

---

<a id="e-mfg-bom-plan-286"></a>

### E-MFG-BOM-PLAN-286 · Good quantity of a BOM used for costs and for explosion

`calculation` · trigger `called-by:BOM costing and explosion` · applies to BOM · confidence high

A BOM's good quantity is its quantity minus its process loss quantity; if that is not positive, the quantity itself is used, or 1 when the quantity is empty or zero. When a sub-assembly's components are spread over the units it yields (explosion), a phantom BOM ignores its process loss and uses its quantity (or 1); any other BOM uses the good quantity.

**Formula**

good = quantity - process_loss_qty if &gt; 0 else (quantity or 1)

**Evidence** [bom.py L2683–2685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2683-L2685) `get_good_qty`; [bom.py L2688–2690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2688-L2690) `get_exploded_good_qty`; [bom.py L57–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L57-L57) `BOMTree.__create_tree`

**Tests cited** `TestBOM.test_sub_assembly_cost_is_per_good_unit_after_process_loss`, `TestBOM.test_exploded_items_ignore_phantom_process_loss`

---

<a id="e-mfg-bom-plan-287"></a>

### E-MFG-BOM-PLAN-287 · Secondary items gathered from all sub-assembly levels

`calculation` · trigger `called-by:StockEntry.get_secondary_items; called-by:get_sub_assembly_secondary_qty` · applies to BOM, Work Order, Stock Entry · confidence high

Secondary items of the sub-assemblies of a BOM are collected for a given quantity of its item. For every submitted row with a sub-assembly BOM (in row order), the required stock quantity (row stock quantity times quantity divided by BOM quantity, 1 if empty) is totalled per sub-assembly BOM, not per item. Each sub-BOM is then made in excess of its process loss: needed quantity times its quantity divided by its exploded good quantity. Its secondary item rows are fetched for that amount and the walk recurses with the same amount. A row reached by two paths has its quantity and process loss quantity added. The top BOM's own secondary rows are not included.

**Edge cases**

- Rows are keyed by the BOM Secondary Item row name.
- Items that are not stock items are not returned by the fetch used here.
- Within one sub-assembly BOM, rows of the same item and secondary item type are first merged into one entry under one row name.

**Formula**

quantity made = needed sub-assembly quantity * bom.quantity / exploded good quantity of that BOM

**Evidence** [bom.py L2693–2729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2693-L2729) `get_secondary_items_from_sub_assemblies`; [bom.py L1798–1831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1798-L1831) `get_bom_items_as_dict`; [bom.py L1849–1859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1849-L1859) `get_bom_items_as_dict`; [bom.py L1878–1882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1878-L1882) `get_bom_items_as_dict`

**Tests cited** `TestWorkOrder.test_sub_assembly_from_two_boms_takes_each_bom_yield`, `TestWorkOrder.test_co_product_of_a_sub_assembly_reached_through_two_paths_is_one_row`

---

<a id="e-mfg-bom-plan-288"></a>

### E-MFG-BOM-PLAN-288 · When sub-assembly secondary items are used on a Manufacture entry

`automation` · trigger `called-by:StockEntry.get_bom_secondary_items; called-by:StockEntry._add_items_for_disassembly_from_bom` · applies to Stock Entry · confidence medium

When a Stock Entry derives secondary items from its BOM, it takes those of the sub-assembly BOMs (see [E-MFG-BOM-PLAN-287](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-287)) if the setting is on, the entry has a work order and the order uses the multi-level BOM; otherwise it takes the BOM's own secondary rows. In both cases each quantity is reduced by its process loss quantity and rounded to the Stock Entry row quantity precision, the source warehouse (`from_warehouse`) is blanked, and entries with a resulting quantity of 0 or less are dropped.

**Settings**

- Manufacturing Settings `set_op_cost_and_secondary_items_from_sub_assemblies`.

**Open questions**

- In the sub-assembly branch this function does not fetch the top BOM's own secondary rows; no other step on this path that adds them was found.

**Evidence** [stock_entry.py L5034–5060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5034-L5060) `StockEntry.get_secondary_items`; [stock_entry.py L4733–4733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4733-L4733) `StockEntry.get_bom_secondary_items`; [stock_entry.py L4373–4373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4373-L4373) `StockEntry._add_items_for_disassembly_from_bom`; [bom.py L2693–2694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2693-L2694) `get_secondary_items_from_sub_assemblies`

**Tests cited** `TestWorkOrder.test_set_op_cost_and_secondary_items_from_sub_assemblies`

---

<a id="e-mfg-bom-plan-289"></a>

### E-MFG-BOM-PLAN-289 · Backflush basis of raw material consumption

`defaulting` · trigger `called-by:StockEntry.get_backflush_based_on` · applies to Stock Entry, BOM · confidence high

The basis on which raw materials are consumed is the BOM's `backflush_based_on` when a BOM is given and the value is set; otherwise it is the Manufacturing Settings value `backflush_raw_materials_based_on`.

**Settings**

- BOM `backflush_based_on`.
- Manufacturing Settings `backflush_raw_materials_based_on`.

**Evidence** [bom.py L2732–2742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2732-L2742) `get_backflush_based_on`; [stock_entry.py L4648–4651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4648-L4651) `StockEntry.get_backflush_based_on`

**Tests cited** `TestWorkOrder.test_backflush_based_on_in_bom`

---

<a id="e-mfg-bom-plan-290"></a>

### E-MFG-BOM-PLAN-290 · BOM Creator save pipeline

`state` · trigger `validate` · applies to BOM Creator · confidence high

On every save (and on submit) a BOM Creator design is processed in this order: parts whose item changed are reset; a newly attached or changed design file is imported; the design name is filled; an empty item group is defaulted; the part tree is normalised; 3D model attachments, referenced BOMs, the finished good and the operations-enabled condition are checked; the operation plan is validated; revision change flags, material costs and finally the status are recalculated.

**Conditions**

- Import runs only when `design_file` changed and is set.

**Steps**

1. reset_parts_with_changed_item
2. import_design_file when applicable
3. set_design_name and item group default
4. set_part_structure, validate_part_models, validate_existing_boms
5. validate_finished_good, validate_operations_enabled_in_manufacturing_settings
6. OperationPlan validation, set_revision_changes, MaterialCost.set_costs, set_status

**Settings**

- Stock Settings `item_group` is the default `item_group`.

**Evidence** [bom_creator.py L87–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L87-L102) `BOMCreator.validate`

---

<a id="e-mfg-bom-plan-291"></a>

### E-MFG-BOM-PLAN-291 · Submit and cancel of a BOM Creator design

`state` · trigger `before_submit; on_submit; before_cancel; on_cancel` · applies to BOM Creator · confidence high

Before submission, operations on parts require a routing (see [E-MFG-BOM-PLAN-297](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-297)). After submission and after cancellation, the design named in `previous_revision` (if any) has its status recalculated and saved, so that it becomes Superseded when a revision is submitted and reopens when that revision is cancelled. During cancellation, before it is written, the design's own status is recalculated, which gives Cancelled because `docstatus` is already 2.

**Evidence** [bom_creator.py L104–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L104-L105) `BOMCreator.before_submit`; [bom_creator.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L107-L108) `BOMCreator.on_submit`; [bom_creator.py L126–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L126-L127) `BOMCreator.before_cancel`; [bom_creator.py L129–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L129-L130) `BOMCreator.on_cancel`; [bom_creator.py L152–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L152-L154) `BOMCreator.update_previous_revision_status`; [bom_creator.py L136–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L136-L137) `BOMCreator.get_status`

**Tests cited** `TestBOMCreator.test_cancelling_a_revision_reopens_the_previous_revision`, `TestBOMCreator.test_cancelled_design_gets_status_cancelled`

---

<a id="e-mfg-bom-plan-292"></a>

### E-MFG-BOM-PLAN-292 · Checks when a submitted design is edited

`validation` · trigger `before_update_after_submit; on_update_after_submit` · applies to BOM Creator · confidence high

Saving changes to a submitted design first requires that the design may still change and that no imported CAD part was removed, then repeats the finished good check, part tree normalisation, changed-item reset, 3D model, referenced BOM, operations-enabled and operation plan validations, and recalculates revision flags and costs. The design file is not re-imported and the design name and item group are not re-defaulted. After the update the status is recalculated and written immediately with notification.

**Evidence** [bom_creator.py L110–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L110-L121) `BOMCreator.before_update_after_submit`; [bom_creator.py L123–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L123-L124) `BOMCreator.on_update_after_submit`; [bom_creator.py L147–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L147-L150) `BOMCreator.set_status`

**Tests cited** `TestBOMCreator.test_saving_a_submitted_design_refreshes_its_status`

---

<a id="e-mfg-bom-plan-293"></a>

### E-MFG-BOM-PLAN-293 · BOM Creator status derivation

`state` · trigger `validate; before_cancel; on_update_after_submit; called-by:create_boms; called-by:BOM.update_bom_creator_status` · applies to BOM Creator · confidence high

The status is derived, in this order: a draft is Draft; a cancelled design is Cancelled; a submitted design that has a submitted design naming it as `previous_revision` is Superseded; one whose required BOMs all exist (see [E-MFG-BOM-PLAN-337](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-337)) is Completed; otherwise a stored In Progress or Failed is kept and anything else becomes Submitted. Saving the status writes it to the database and notifies the client.

**Steps**

1. docstatus 0, then 2, then newer revision, then completeness, then sticky job states.

**Edge cases**

- Completed overrides a stored In Progress or Failed.

**Evidence** [bom_creator.py L132–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L132-L145) `BOMCreator.get_status`; [bom_creator.py L147–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L147-L150) `BOMCreator.set_status`; [bom_plan.py L66–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L66-L68) `BOMPlan.has_all_boms`

**Tests cited** `TestBOMCreator.test_finished_run_does_not_stay_in_progress`, `TestBOMCreator.test_cancelling_the_top_bom_reopens_the_creator_and_keeps_sub_assembly_boms`

---

<a id="e-mfg-bom-plan-295"></a>

### E-MFG-BOM-PLAN-295 · Design name default and requirement

`defaulting` · trigger `validate` · applies to BOM Creator · confidence high

An empty design name is taken from the finished good's item name, or the item code when the item has no name. If there is still no name (no finished good either) the save is refused.

**Refused when**

- Neither a design name nor a finished good is set (after any design file import): the user is asked to set one of them.

**Evidence** [bom_creator.py L156–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L156-L161) `BOMCreator.set_design_name`; [bom_creator.py L92–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L92-L92) `BOMCreator.validate`

---

<a id="e-mfg-bom-plan-296"></a>

### E-MFG-BOM-PLAN-296 · Phantom flag must agree with finished good and per-operation production

`validation` · trigger `validate; before_update_after_submit` · applies to BOM Creator · confidence high

A phantom design cannot also use per-operation item production (`track_semi_finished_goods`). When a finished good is set, a phantom design requires a non-stock item and a non-phantom design requires a stock item.

**Refused when**

- The design is both phantom and set to produce an item at each operation.
- A phantom design whose finished good is a stock item.
- A non-phantom design whose finished good is not a stock item.

**Edge cases**

- The stock-item checks are skipped while no finished good is chosen.

**Evidence** [bom_creator.py L163–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L163-L176) `BOMCreator.validate_finished_good`

**Tests cited** `TestBOMCreator.test_phantom_finished_good_must_be_a_non_stock_item`, `TestBOMCreator.test_finished_good_changed_after_submit_must_match_phantom_setting`

---

<a id="e-mfg-bom-plan-297"></a>

### E-MFG-BOM-PLAN-297 · Operations on parts require a routing at submission

`validation` · trigger `before_submit` · applies to BOM Creator · confidence high

A design cannot be submitted when any part row has an operation but the design has no routing, unless the design is phantom or produces an item at each operation.

**Refused when**

- A part row names an operation and no `routing` is set: the row number, item and operation are reported.

**Edge cases**

- The check is not repeated when a submitted design is edited, so operations added after submission are not refused by it.

**Evidence** [bom_creator.py L178–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L178-L189) `BOMCreator.validate_operations_have_routing`; [bom_creator.py L110–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L110-L121) `BOMCreator.before_update_after_submit`

**Tests cited** `TestBOMCreator.test_submit_rejects_item_operation_without_routing`

---

<a id="e-mfg-bom-plan-298"></a>

### E-MFG-BOM-PLAN-298 · Operations may not be introduced while operations are disabled

`validation` · trigger `validate; before_update_after_submit` · applies to BOM Creator · confidence high

A design that uses operations is refused when the manufacturing setting that enables operations and job cards is off, unless the previously saved version already used operations. A design uses operations when it is not phantom and it tracks semi-finished goods, has a routing, or has any part row with an operation.

**Settings**

- Manufacturing Settings `enable_operations_and_job_cards`.

**Refused when**

- Operations are newly used while the setting is off; the message names the offending field and links to the settings.

**Evidence** [bom_creator.py L191–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L191-L207) `BOMCreator.validate_operations_enabled_in_manufacturing_settings`; [bom_creator.py L209–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L209-L220) `BOMCreator.get_operations_field_label`

**Tests cited** `TestBOMCreator.test_new_design_with_operations_needs_operations_enabled`, `TestBOMCreator.test_design_with_operations_saves_after_operations_disabled`

---

<a id="e-mfg-bom-plan-300"></a>

### E-MFG-BOM-PLAN-300 · Reading the design file

`integration` · trigger `called-by:BOMCreator.import_design_file` · applies to BOM Creator · confidence high

The attached design file is looked up by its URL among files the user may read. Its file name extension (case-insensitive) must be `step`, `stp` or `csv`; the content is decoded as UTF-8, replacing invalid bytes, and handed to the matching reader.

**Refused when**

- No readable file exists for the URL (permission error).
- The extension is not one of the supported ones.

**Evidence** [bom_creator.py L565–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L565-L578) `read_design_file`; [bom_creator.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L20-L20) `<module>`; [utils.py L485–498](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/file/utils.py#L485-L498) `find_file_by_url`

**Tests cited** `TestBOMCreator.test_design_file_must_be_readable_by_the_user`, `TestBOMCreator.test_design_file_must_be_a_step_or_csv_file`

---

<a id="e-mfg-bom-plan-301"></a>

### E-MFG-BOM-PLAN-301 · Importing a design file replaces the part list but keeps user work

`automation` · trigger `validate` · applies to BOM Creator · confidence high

Importing keeps an existing design name and part number and otherwise takes them from the file. Current rows are remembered by their part path, all rows are removed, the file's parts are appended, hand-added rows are re-appended, and operation and material rows are re-pointed from old node numbers to the new numbers of the same paths.

**Steps**

1. Read the file.
2. Index old rows by path; keep rows whose `source` is Manual.
3. Append CAD parts depth first.
4. Append manual parts.
5. Remap operation plan nodes.

**Evidence** [bom_creator.py L222–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L222-L238) `BOMCreator.import_design_file`

**Tests cited** `TestBOMCreator.test_importing_step_file_creates_parts_linked_to_their_assembly`, `TestBOMCreator.test_new_design_file_keeps_the_mapping_of_each_repeated_part`

---

<a id="e-mfg-bom-plan-302"></a>

### E-MFG-BOM-PLAN-302 · Rows created from a design file

`defaulting` · trigger `called-by:BOMCreator.import_design_file` · applies to BOM Creator · confidence high

Each part of the design file becomes a row, appended depth first, numbered by its position in appending order and carrying its parent row's number, part number, part name, description, the file quantity as `design_quantity`, source CAD File and `do_not_explode` set. If an old row existed at the same path (see [E-MFG-BOM-PLAN-305](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-305)), its item mapping is copied back over these values (item code and name, unit, exclude flag, explode flag, BOM, phantom flag, supplier sourcing, operation and instruction), and its quantity is kept when it differed from its own design quantity. Nothing else of the old row is carried over, so its `conversion_factor`, `model_file` and `placements` are lost.

**Formula**

qty = old.qty if old and old.qty differs from old design quantity else file quantity

**Evidence** [bom_creator.py L240–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L240-L260) `BOMCreator.append_cad_parts`; [bom_creator.py L634–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L634-L638) `get_quantity`; [bom_creator.py L641–645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L641-L645) `get_mapping`; [bom_creator.py L22–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L22-L33) `<module>`; [bom_creator.py L610–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L610-L611) `get_path_name`; [bom_creator.py L329–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L329-L330) `BOMCreator.reset_parts_with_changed_item`; [bom_creator.py L313–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L313-L313) `BOMCreator.validate_part_models`; [bom_creator.py L319–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L319-L319) `BOMCreator.validate_part_models`

**Tests cited** `TestBOMCreator.test_new_revision_keeps_edited_quantity_until_the_design_changes_it`

---

<a id="e-mfg-bom-plan-303"></a>

### E-MFG-BOM-PLAN-303 · Hand-added parts survive a re-import

`automation` · trigger `called-by:BOMCreator.import_design_file` · applies to BOM Creator · confidence high

After the file parts are appended, each manual row is re-appended with all its own values under the new node of its former parent path (the top level if it had none). If that parent no longer exists, the row is dropped with a warning naming the part; its descendants are then dropped too.

**Edge cases**

- Manual rows are processed in their original order, so a manual child listed before its manual parent finds no parent yet and is dropped.

**Evidence** [bom_creator.py L262–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L262-L279) `BOMCreator.append_manual_parts`

---

<a id="e-mfg-bom-plan-304"></a>

### E-MFG-BOM-PLAN-304 · Normalising part numbers, node numbers and tree flags

`defaulting` · trigger `validate; before_update_after_submit` · applies to BOM Creator · confidence high

Every part row gets a part number (the item code if blank) and, when blank, a part name from the row's item name or the item master. Rows without a node number receive numbers after the current highest. Every non-zero parent number must exist. A row is marked expandable when some row names it as parent. Finally the tree is walked to reject cycles.

**Refused when**

- A row has neither part number nor item.
- A row points to a parent node number that does not exist.
- A part is found inside its own assembly.

**Edge cases**

- Uniqueness of node numbers is not checked here.

**Evidence** [bom_creator.py L281–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L281-L301) `BOMCreator.set_part_structure`; [bom_creator.py L303–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L303-L309) `BOMCreator.set_part_number`; [bom_creator.py L581–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L581-L596) `get_part_paths`

---

<a id="e-mfg-bom-plan-305"></a>

### E-MFG-BOM-PLAN-305 · Part paths identify a part across imports and revisions

`data-model` · trigger `called-by:set_part_structure; called-by:set_revision_changes; called-by:get_revision_changes; called-by:import_design_file; called-by:append_manual_parts` · applies to BOM Creator · confidence high

A part is identified by the chain of names from the top of the tree down to it. A part's name in the chain is its part number, with a bracketed occurrence count appended from the second sibling under the same parent having that part number, counted in row order. If walking up from a row takes more steps than there are rows, the tree contains a loop and the operation is refused.

**Refused when**

- A loop in parent links: the part is reported as inside its own assembly.

**Evidence** [bom_creator.py L581–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L581-L596) `get_part_paths`; [bom_creator.py L599–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L599-L607) `get_path_names`; [bom_creator.py L610–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L610-L611) `get_path_name`; [bom_creator.py L227–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L227-L235) `BOMCreator.import_design_file`; [bom_creator.py L263–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L263-L263) `BOMCreator.append_manual_parts`

---

<a id="e-mfg-bom-plan-306"></a>

### E-MFG-BOM-PLAN-306 · 3D model attachments and placements

`validation` · trigger `validate; before_update_after_submit` · applies to BOM Creator · confidence high

A part's model file, if attached, must end in step, stp, stl or glb (case-insensitive). Its placements value, if present, must parse as a JSON list.

**Refused when**

- The model file has another extension.
- The placements value is not a list.

**Evidence** [bom_creator.py L311–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L311-L320) `BOMCreator.validate_part_models`; [bom_creator.py L21–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L21-L21) `<module>`

**Tests cited** `TestBOMCreator.test_part_model_must_be_a_supported_3d_file`

---

<a id="e-mfg-bom-plan-307"></a>

### E-MFG-BOM-PLAN-307 · Changing a part's item clears values carried from the old item

`automation` · trigger `validate; before_update_after_submit` · applies to BOM Creator · confidence high

For a row that existed at the last save and whose item code differs from the saved one, including a row that had no item before and is now mapped: if both the unit of measure and the conversion factor equal the saved values, the conversion factor is set to 0 so that it is derived again; if the BOM reference equals the saved one, it is cleared. A unit, factor or BOM that the user changed in the same edit is kept. Rows without a saved version are untouched.

**Edge cases**

- A BOM chosen on a part before it had an item is cleared when the item is first set, unless the BOM is changed in the same save.

**Evidence** [bom_creator.py L322–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L322-L332) `BOMCreator.reset_parts_with_changed_item`

**Tests cited** `TestBOMCreator.test_changed_part_item_resets_uom_and_bom`

---

<a id="e-mfg-bom-plan-308"></a>

### E-MFG-BOM-PLAN-308 · Referenced sub-assembly BOMs must be usable

`validation` · trigger `validate; before_update_after_submit` · applies to BOM Creator · confidence high

Every part row that has a BOM, is to be exploded (`do_not_explode` off) and is not excluded must reference a submitted, active BOM of exactly that row's item.

**Refused when**

- The referenced BOM does not exist, belongs to another item, is not submitted, or is inactive (row, BOM and item are reported).

**Edge cases**

- Only the row's own exclude flag is consulted, so a row below an excluded assembly is still checked.

**Evidence** [bom_creator.py L334–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L334-L357) `BOMCreator.validate_existing_boms`

**Tests cited** `TestBOMCreator.test_existing_bom_must_belong_to_the_part_item`

---

<a id="e-mfg-bom-plan-309"></a>

### E-MFG-BOM-PLAN-309 · A submitted design can change only before BOMs are made

`state` · trigger `before_update_after_submit` · applies to BOM Creator · confidence high

An edit of a submitted design is allowed only when the status derived from the previously saved version is Submitted or Failed. Completed, In Progress and Superseded designs require a new revision.

**Refused when**

- The design has any other status: the user is told to make a new revision.

**Evidence** [bom_creator.py L359–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L359-L367) `BOMCreator.validate_design_can_change`

**Tests cited** `TestBOMCreator.test_design_with_created_boms_cannot_be_changed`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-310"></a>

### E-MFG-BOM-PLAN-310 · Imported parts cannot be removed after submission

`validation` · trigger `before_update_after_submit` · applies to BOM Creator · confidence high

All rows of source CAD File in the previously saved design must still be present (matched by node number with source CAD File). Manual rows may be removed.

**Conditions**

- A previous saved version exists; otherwise nothing is checked.

**Refused when**

- One or more imported parts were removed; their part numbers are listed.

**Evidence** [bom_creator.py L369–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L369-L384) `BOMCreator.validate_cad_parts_unchanged`

**Tests cited** `TestBOMCreator.test_parts_from_submitted_design_file_cannot_be_removed`, `TestBOMCreator.test_parts_check_on_update_after_submit_needs_no_previous_version`

---

<a id="e-mfg-bom-plan-311"></a>

### E-MFG-BOM-PLAN-311 · Change flags relative to the previous revision

`calculation` · trigger `validate; before_update_after_submit` · applies to BOM Creator · confidence high

For a design with a previous revision, each row is compared by part path with the previous design's design quantities: a path not present before is marked Added, a different design quantity is marked Quantity Changed, and otherwise the flag is cleared.

**Edge cases**

- A user override of an imported part's quantity is not a change because the file quantity is compared.

**Formula**

design quantity = design_quantity if non-zero else qty

**Evidence** [bom_creator.py L386–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L386-L399) `BOMCreator.set_revision_changes`; [bom_creator.py L401–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L401-L407) `BOMCreator.get_previous_parts`; [bom_creator.py L614–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L614-L616) `get_part_quantities`; [bom_creator.py L630–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L630-L631) `get_design_quantity`

**Tests cited** `TestBOMCreator.test_part_added_to_a_submitted_revision_is_marked_added`

---

<a id="e-mfg-bom-plan-312"></a>

### E-MFG-BOM-PLAN-312 · List of differences from the previous revision

`report` · trigger `api:BOMCreator.get_revision_changes; client` · applies to BOM Creator · confidence high

The comparison requires a previous revision and read permission on it. Parts are matched by path. It returns parts added, removed and quantity changed; each entry holds part number, part name, the path joined with a greater-than sign, the previous design quantity and the current one (empty on the side where the part does not exist). Previous rows are read in row order.

**Refused when**

- The design has no previous revision.
- The user may not read the previous revision.

**Evidence** [bom_creator.py L409–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L409-L430) `BOMCreator.get_revision_changes`; [bom_creator.py L401–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L401-L407) `BOMCreator.get_previous_parts`; [bom_creator.py L619–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L619-L627) `get_change`; [bom_creator.py L630–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L630-L631) `get_design_quantity`

**Tests cited** `TestBOMCreator.test_revision_changes_need_read_permission_on_the_previous_revision`, `TestBOMCreator.test_new_revision_keeps_mapping_materials_and_shows_changes`

---

<a id="e-mfg-bom-plan-313"></a>

### E-MFG-BOM-PLAN-313 · Making a new revision of a design

`state` · trigger `api:BOMCreator.make_new_revision; client` · applies to BOM Creator · confidence medium

A new revision requires write permission, a submitted design and no other draft or submitted revision of it. The design is copied with fields marked not to be copied left empty, set to draft with revision number one higher and `previous_revision` pointing to the original, inserted, and its name returned. The naming series and the stock unit of each part row are also flagged not to be copied and are filled afresh.

**Refused when**

- The design is not submitted.
- A newer revision (draft or submitted) already exists.

**Edge cases**

- A cancelled revision does not block a new one.
- The not-copied fields include status, error log, raw material cost, amended-from, the per-row BOM-created marker and revision change flag.

**Evidence** [bom_creator.py L432–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L432-L446) `BOMCreator.make_new_revision`; [document.py L4044–4083](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4044-L4083) `copy_doc`; [bom_creator.json L1–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L1-L150) `<module>`; [bom_creator.json L230–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.json#L230-L379) `<module>`

**Tests cited** `TestBOMCreator.test_new_revision_keeps_mapping_materials_and_shows_changes`

---

<a id="e-mfg-bom-plan-314"></a>

### E-MFG-BOM-PLAN-314 · Which plan builds the BOMs, and which parts it uses

`data-model` · trigger `called-by:create_boms; called-by:get_status; called-by:create_items` · applies to BOM Creator · confidence high

A design that produces an item at each operation (`track_semi_finished_goods`) builds its BOMs from the operation and material tables; otherwise it builds them from the part tree. The parts in use are the part rows whose node number the chosen plan reports as used.

**Evidence** [bom_creator.py L448–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L448-L449) `BOMCreator.get_bom_plan`; [bom_creator.py L451–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L451-L453) `BOMCreator.get_used_parts`

---

<a id="e-mfg-bom-plan-315"></a>

### E-MFG-BOM-PLAN-315 · Item suggestions for unmapped parts

`integration` · trigger `api:BOMCreator.get_suggested_items; client` · applies to BOM Creator · confidence high

Suggestions are computed for every part row that has no item and is not excluded from the BOM, whether or not the plan uses it.

**Evidence** [bom_creator.py L455–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L455-L458) `BOMCreator.get_suggested_items`

**Tests cited** `TestBOMCreator.test_suggested_items_skip_mapped_and_excluded_parts`

---

<a id="e-mfg-bom-plan-317"></a>

### E-MFG-BOM-PLAN-317 · Creating missing items for parts in use

`automation` · trigger `api:BOMCreator.create_items; client` · applies to BOM Creator, Item · confidence high

With write permission on the design and create permission on Item, each part row in use by the plan that has no item is mapped by part number: an Item whose code equals the part number is reused with its stock unit, otherwise one is created (see [E-MFG-BOM-PLAN-318](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-318)), once per part number. The row receives the item and its stock unit as unit of measure. The design is then saved, which runs its normal save checks, and the codes of the newly created items are returned.

**Conditions**

- Only rows in use by the plan and lacking `item_code`.

**Refused when**

- Missing write permission on the design or create permission on Item.

**Edge cases**

- The lookup of an existing item filters only on its code, so a disabled item with that code is reused.
- On a submitted design the save is allowed only while the design may still change (see [E-MFG-BOM-PLAN-309](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-309)).

**Evidence** [bom_creator.py L460–478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L460-L478) `BOMCreator.create_items`; [bom_creator.py L648–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L648-L653) `get_items_by_code`; [bom_creator.py L111–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L111-L111) `BOMCreator.before_update_after_submit`

**Tests cited** `TestBOMCreator.test_create_items_makes_items_only_for_parts_used_in_boms`

---

<a id="e-mfg-bom-plan-318"></a>

### E-MFG-BOM-PLAN-318 · Defaults of an item created from a part

`defaulting` · trigger `called-by:BOMCreator.create_items` · applies to Item · confidence high

A created item uses the part number as its code, the part name (or the code) as item name, the part description (else the part name, else the code) as description, the chosen item group and stock unit, and is flagged as a stock item included in manufacturing. It is inserted under normal permission checks.

**Evidence** [bom_creator.py L656–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L656-L672) `make_item`

---

<a id="e-mfg-bom-plan-319"></a>

### E-MFG-BOM-PLAN-319 · Request to create BOMs: checks and background job

`automation` · trigger `api:BOMCreator.enqueue_create_boms; client` · applies to BOM Creator · confidence high

Requesting BOM creation requires submit permission on the design and on BOM, the preconditions and plan problem checks to pass, then sets the status to In Progress, clears the error log, and queues the creation on the short queue with a 600 second timeout, after the request commits, under a job id built from the design name with duplicates suppressed.

**Steps**

1. Check permissions.
2. validate_can_create_boms and the plan's validate_can_make_boms.
3. Write status and clear `error_log` with notification.
4. Enqueue `create_boms` and tell the user the BOMs are being created.

**Refused when**

- Missing submit permission on the design or on BOM.
- A creation job for this design is queued or started: the request is refused and the user is told to wait for the status to change.

**Edge cases**

- A request is not refused merely because the status is In Progress: if no job with the design's job id is queued or started, the request is accepted again. After queuing, an alert tells the user that the BOMs are being created and that the status changes when they are ready.

**Porting notes**

- The form additionally refuses to request creation while it has unsaved changes.

**Evidence** [bom_creator.py L484–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L484-L502) `BOMCreator.enqueue_create_boms`; [bom_creator.py L480–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L480-L482) `BOMCreator.create_boms_job_id`; [bom_creator.py L514–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L514-L515) `BOMCreator.validate_can_create_boms`

**Tests cited** `TestBOMCreator.test_create_boms_needs_permission_to_submit_boms`, `TestBOMCreator.test_boms_are_created_in_the_background_from_the_saved_creator`, `TestBOMCreator.test_create_boms_waits_for_a_running_job_and_retries_a_stuck_one`

---

<a id="e-mfg-bom-plan-322"></a>

### E-MFG-BOM-PLAN-322 · Preconditions for creating BOMs from a design

`validation` · trigger `called-by:enqueue_create_boms` · applies to BOM Creator · confidence high

BOMs can be requested only for a submitted design whose status is neither Superseded nor Completed and for which no creation job is queued or running.

**Refused when**

- The design is not submitted.
- The design is superseded by a newer revision.
- BOMs already exist from this design; they must be cancelled first.
- A creation job for this design is queued or started.

**Evidence** [bom_creator.py L504–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L504-L515) `BOMCreator.validate_can_create_boms`

**Tests cited** `TestBOMCreator.test_create_boms_needs_submitted_design`, `TestBOMCreator.test_create_boms_waits_for_a_running_job_and_retries_a_stuck_one`

---

<a id="e-mfg-bom-plan-323"></a>

### E-MFG-BOM-PLAN-323 · Background BOM creation and failure recovery

`automation` · trigger `called-by:enqueue_create_boms (background job)` · applies to BOM Creator · confidence high

The job sets the design to In Progress with an empty `error_log` and creates all BOMs through the plan. On any exception the transaction is rolled back, the design is set to Failed with the traceback in `error_log`, the client is notified and the exception is not raised again. On success the status is set to Submitted and then recalculated and saved, normally becoming Completed.

**Porting notes**

- All BOMs of a design are created in one database transaction; the failure status is written after the rollback.

**Evidence** [bom_creator.py L517–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L517-L529) `BOMCreator.create_boms`; [bom_creator.py L147–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L147-L150) `BOMCreator.set_status`

**Tests cited** `TestBOMCreator.test_failed_run_keeps_the_error_and_a_later_run_clears_it`

---

<a id="e-mfg-bom-plan-324"></a>

### E-MFG-BOM-PLAN-324 · Items of a BOM as a tree for copying into a design

`report` · trigger `api:erpnext.manufacturing.doctype.bom_creator.bom_creator.get_bom_tree; client` · applies to BOM, BOM Creator · confidence high

Given a BOM the user may read, the routine returns its raw material rows with quantity per one unit of the BOM (row quantity divided by BOM quantity, 1 if empty), unit, conversion factor, phantom and supplier-sourced flags. When sub-assemblies are requested, each row with a BOM not already on the current path is expanded into its children (each needing read permission) and returned as not exploding any BOM; a row without BOM is marked do-not-explode, and an unexpanded row with BOM keeps its BOM and flag.

**Refused when**

- The user may not read the requested BOM or an expanded sub-assembly BOM.

**Edge cases**

- A BOM that already appears on the path above is not expanded again, so recursion cannot loop.
- Expansion ignores the source row's own do-not-explode flag.

**Evidence** [bom_creator.py L532–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L532-L535) `get_bom_tree`; [bom_creator.py L538–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L538-L562) `get_bom_rows`

**Tests cited** `TestBOMCreator.test_items_from_a_bom_come_as_a_tree_for_one_unit`, `TestBOMCreator.test_items_of_a_sub_assembly_bom_need_read_permission_on_it`

---

<a id="e-mfg-bom-plan-325"></a>

### E-MFG-BOM-PLAN-325 · CSV design file: header mapping and required columns

`validation` · trigger `called-by:read_design_file` · applies to BOM Creator · confidence high

A CSV design file must have a header row and at least one more row. Headers are matched after trimming and lower-casing: level, item number, part number, part name, description, and quantity or qty; other columns are ignored. A level or item number column, a part number or part name column, and a quantity column are required. Completely empty data rows are skipped. The file supplies no design name or part number for the design itself.

**Refused when**

- The file has fewer than two rows.
- Neither a Level nor an Item Number column.
- Neither a Part Number nor a Part Name column.
- No Quantity column.

**Edge cases**

- When both a quantity and a qty column are present, the value of the later column is used.

**Evidence** [bom_csv_file.py L20–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_csv_file.py#L20-L28) `read_bom_csv_file`; [bom_csv_file.py L31–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_csv_file.py#L31-L43) `validate_columns`; [bom_csv_file.py L9–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_csv_file.py#L9-L17) `<module>`

**Tests cited** `TestBOMCreator.test_csv_file_needs_a_quantity_column`

---

<a id="e-mfg-bom-plan-326"></a>

### E-MFG-BOM-PLAN-326 · CSV part values and depth

`defaulting` · trigger `called-by:read_bom_csv_file` · applies to BOM Creator · confidence high

Part number and part name are trimmed and each substitutes for the other when blank; description is trimmed; quantity is converted to a number, with an empty, zero or unreadable value becoming 1. Depth is the level cell as an integer when it is not empty; otherwise it is one more than the number of dots in the item number.

**Edge cases**

- The CSV reader turns empty cells into missing values, so a blank level cell falls back to the item number; with no item number the depth is 1.
- Negative quantities are kept.
- A data row with neither part number nor part name is not refused by the reader; both stay blank.
- A level cell that is not a number reads as 0, which the tree builder then refuses.

**Formula**

depth = int(level) if level present else count('.', item_number) + 1

**Evidence** [bom_csv_file.py L46–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_csv_file.py#L46-L56) `get_part`; [bom_csv_file.py L59–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_csv_file.py#L59-L63) `get_depth`; [csvutils.py L121–128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/csvutils.py#L121-L128) `read_csv_content`

**Tests cited** `TestBOMCreator.test_csv_file_with_a_blank_level_uses_the_item_number`, `TestBOMCreator.test_csv_file_with_levels_or_item_numbers_gives_same_tree`

---

<a id="e-mfg-bom-plan-327"></a>

### E-MFG-BOM-PLAN-327 · CSV rows form a tree by depth

`validation` · trigger `called-by:read_bom_csv_file` · applies to BOM Creator · confidence high

Rows are read in order. A row at depth 1 is a top-level part; a deeper row becomes a child of the latest row one level up. The depth must be at least 1 and at most one more than the depth of the preceding chain.

**Refused when**

- A depth below 1 or skipping a level; the reported row number counts the header as row 1 and counts only non-empty data rows.

**Evidence** [bom_csv_file.py L66–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_csv_file.py#L66-L81) `build_tree`

**Tests cited** `TestBOMCreator.test_csv_file_with_level_gap_is_rejected`

---

<a id="e-mfg-bom-plan-328"></a>

### E-MFG-BOM-PLAN-328 · STEP file: single or multiple roots

`integration` · trigger `called-by:read_design_file` · applies to BOM Creator · confidence high

A STEP file is read into an assembly tree. If parsing fails with a missing-match, index, key or value error, the file is reported as incomplete or damaged. With exactly one root product its name becomes the design name, its number the design part number and its children the parts; with several roots they all become top-level parts and the design gets no name or number.

**Refused when**

- The file is incomplete or damaged.

**Evidence** [step_file.py L21–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L21-L35) `read_step_file`

**Tests cited** `TestBOMCreator.test_step_file_gives_assembly_tree_with_quantities`, `TestBOMCreator.test_incomplete_step_file_is_rejected_with_a_message`

---

<a id="e-mfg-bom-plan-329"></a>

### E-MFG-BOM-PLAN-329 · STEP argument parsing

`integration` · trigger `called-by:StepProductStructure` · applies to BOM Creator · confidence high

An entity's argument list is read up to its closing parenthesis, skipping spaces and commas. A value is a quoted string, a nested list, an entity reference (a hash followed by digits, returned as a number), or a bare token; a token immediately followed by an opening parenthesis is treated as a typed wrapper and returns the inner list, and the tokens `$` and `*` mean no value. In strings a doubled quote is one quote. Further escape sequences in strings are decoded as described in [E-MFG-BOM-PLAN-330](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-330). A bare token runs up to the next comma or parenthesis, is stripped of surrounding spaces and is kept as text: numbers are not converted and no string escapes are decoded. When a token is followed by an opening parenthesis, the word before it is discarded.

**Edge cases**

- An unterminated list or string raises an index or value error that the caller reports as a damaged file.

**Evidence** [step_file.py L43–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L43-L56) `StepArguments.read_list`; [step_file.py L58–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L58-L70) `StepArguments.read_value`; [step_file.py L72–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L72-L82) `StepArguments.read_string`; [step_file.py L84–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L84-L87) `StepArguments.read_reference`; [step_file.py L89–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L89-L97) `StepArguments.read_token`; [step_file.py L99–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L99-L101) `StepArguments.skip_spaces`

---

<a id="e-mfg-bom-plan-330"></a>

### E-MFG-BOM-PLAN-330 · STEP string escapes

`integration` · trigger `called-by:StepArguments.read_string` · applies to BOM Creator · confidence high

A quoted STEP string is decoded in three successive passes. First, each X2 escape (one or more groups of four uppercase hexadecimal digits closed by the X0 marker) is turned into UTF-16 big-endian characters. Second, each X escape (two uppercase hexadecimal digits) is turned into one Latin-1 character. Third, each doubled backslash becomes a single backslash. An escape written with lowercase digits is left as literal text.

**Refused when**

- The decoding of an escape sequence, or any other value, index, key or attribute error raised while the file is read, is refused with a notice that the STEP file is incomplete or damaged.

**Edge cases**

- An X2 sequence that is not valid UTF-16 raises a value error inside decoding, which the file reader reports as a damaged file.

**Evidence** [step_file.py L104–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L104-L107) `decode_step_string`; [step_file.py L16–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L16-L17) `<module>`; [step_file.py L22–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L22-L25) `read_step_file`

---

<a id="e-mfg-bom-plan-331"></a>

### E-MFG-BOM-PLAN-331 · STEP product structure and quantities

`calculation` · trigger `called-by:read_step_file` · applies to BOM Creator · confidence high

The file is scanned for product, product definition, product definition formation (including the specified-source form) and assembly usage entities only; all other entities are ignored, and a repeated entity number replaces the earlier one. For each assembly usage entity the fourth argument is taken as the parent definition and the fifth as the child definition. The quantity of a child inside its parent is the number of usage entities that link that pair; no quantity value is read from the file, and children keep the order in which each pair first appears.

**Edge cases**

- An assembly usage entity with fewer than five arguments makes the file be reported as damaged.

**Evidence** [step_file.py L111–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L111-L123) `StepProductStructure.__init__`; [step_file.py L10–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L10-L13) `<module>`; [step_file.py L22–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L22-L25) `read_step_file`

---

<a id="e-mfg-bom-plan-332"></a>

### E-MFG-BOM-PLAN-332 · STEP root products and tree limits

`validation` · trigger `called-by:read_step_file` · applies to BOM Creator · confidence high

When the file has no assembly usage links, every product definition is a root; otherwise the roots are the definitions that have children and are not a child of another, so unrelated single parts are left out. Each root is expanded with quantity 1. Every expanded node is counted, over all roots together, and a shared sub-assembly counts again each time it appears; expansion is refused as soon as the count is greater than 5000.

**Refused when**

- No root exists: the file has no product structure.
- An assembly contains itself.
- More than 5000 parts are expanded.

**Edge cases**

- If every assembly is also a child of another (a closed loop), no root is found and the file is refused as having no product structure.

**Evidence** [step_file.py L125–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L125-L139) `StepProductStructure.root_definitions`; [step_file.py L141–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L141-L146) `StepProductStructure.get_tree`; [step_file.py L148–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L148-L166) `StepProductStructure.get_node`; [step_file.py L18–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L18-L18) `<module>`

**Tests cited** `TestBOMCreator.test_step_file_with_more_parts_than_the_limit_is_rejected`, `TestBOMCreator.test_step_file_with_shared_subassemblies_stops_at_the_part_limit`

---

<a id="e-mfg-bom-plan-333"></a>

### E-MFG-BOM-PLAN-333 · STEP product attributes

`data-model` · trigger `called-by:StepProductStructure.get_node` · applies to BOM Creator · confidence high

A part's details come from following its definition to the formation and then the product: the product's first three arguments give part number, part name and description, with number and name substituting for each other when blank.

**Refused when**

- A referenced entity is missing or of the wrong type.

**Evidence** [step_file.py L168–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L168-L178) `StepProductStructure.get_product`; [step_file.py L180–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L180-L188) `StepProductStructure.get_arguments`

**Tests cited** `TestBOMCreator.test_step_file_with_a_damaged_reference_is_rejected_with_a_message`

---

<a id="e-mfg-bom-plan-334"></a>

### E-MFG-BOM-PLAN-334 · Node zero is the finished good; BOM quantities

`data-model` · trigger `called-by:BOM plans` · applies to BOM Creator, BOM · confidence high

In a BOM plan node number 0 stands for the finished good and maps to the design's item code; any other node maps to the item of that part row. The finished good BOM is made for the design quantity (1 when empty or zero); every other BOM is made for quantity 1.

**Evidence** [bom_plan.py L12–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L12-L14) `BOMPlan.__init__`; [bom_plan.py L16–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L16-L20) `BOMPlan.get_node_item`; [bom_plan.py L22–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L22-L23) `BOMPlan.get_bom_quantity`

**Tests cited** `TestBOMCreator.test_finished_good_bom_is_made_for_the_finished_good_quantity`

---

<a id="e-mfg-bom-plan-335"></a>

### E-MFG-BOM-PLAN-335 · Plan problems block BOM creation together

`validation` · trigger `called-by:enqueue_create_boms; called-by:make_boms` · applies to BOM Creator, BOM · confidence high

Before BOMs are made, the plan collects all its problems and, if there are any, refuses with the whole list at once. Each plan type supplies its own node list, problems, build order and BOM builder.

**Refused when**

- The plan has one or more problems; all are listed.
- The base plan type is asked for its BOM node list: not implemented (each plan type must supply it).
- The base plan type is asked for its problems: not implemented.
- The base plan type is asked for its build order: not implemented.
- The base plan type is asked to build a BOM: not implemented.

**Evidence** [bom_plan.py L37–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L37-L40) `BOMPlan.validate_can_make_boms`; [bom_plan.py L25–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L25-L26) `BOMPlan.get_bom_node_ids`; [bom_plan.py L28–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L28-L29) `BOMPlan.get_problems`; [bom_plan.py L31–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L31-L32) `BOMPlan.get_bom_order`; [bom_plan.py L34–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L34-L35) `BOMPlan.make_bom`

**Tests cited** `TestBOMCreator.test_create_boms_lists_every_problem`

---

<a id="e-mfg-bom-plan-336"></a>

### E-MFG-BOM-PLAN-336 · One BOM per item, reusing BOMs already made from the design

`automation` · trigger `called-by:create_boms` · applies to BOM Creator, BOM · confidence high

BOMs are made in the plan's order (components before assemblies). Submitted BOMs previously created from this design are loaded first, keyed by item, the latest created winning; an item that already has one, or that was made earlier in the run, gets no second BOM.

**Conditions**

- A design not yet saved has no existing BOMs.

**Edge cases**

- Whether an existing BOM is still active is not checked.

**Evidence** [bom_plan.py L42–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L42-L50) `BOMPlan.make_boms`; [bom_plan.py L52–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L52-L64) `BOMPlan.get_existing_boms`

---

<a id="e-mfg-bom-plan-337"></a>

### E-MFG-BOM-PLAN-337 · Design is complete when every planned item has its BOM

`state` · trigger `called-by:get_status` · applies to BOM Creator, BOM · confidence high

All BOMs exist when every node the plan would build maps to an item and each of those items has a submitted BOM made from this design.

**Evidence** [bom_plan.py L66–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L66-L68) `BOMPlan.has_all_boms`; [bom_plan.py L52–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L52-L64) `BOMPlan.get_existing_boms`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-338"></a>

### E-MFG-BOM-PLAN-338 · Header of a BOM generated from a design

`defaulting` · trigger `called-by:make_bom` · applies to BOM Creator, BOM · confidence high

A generated BOM has the node's item and quantity, BOM type Production, alternative items allowed, links to the design and part row, and the phantom flag of the part (of the design for the finished good). Company, costing method, project, currency, conversion rate and buying price list are copied when set, and the design's default warehouse becomes the default source warehouse. The price list conversion rate and the warehouse-based rate flag are not copied.

**Evidence** [bom_plan.py L70–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L70-L92) `BOMPlan.new_bom`; [bom_plan.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L8-L8) `<module>`

**Tests cited** `TestBOMCreator.test_default_source_warehouse_is_set_on_the_boms`

---

<a id="e-mfg-bom-plan-339"></a>

### E-MFG-BOM-PLAN-339 · Raw material row of a generated BOM

`defaulting` · trigger `called-by:make_bom` · applies to BOM Creator, BOM · confidence high

A generated row has the item, quantity and unit, allows alternatives and is included in manufacturing. If a BOM was made or reused for the item in this design it is linked and exploded; otherwise, for a part row, the part's do-not-explode choice applies and its BOM is linked only when exploding. For part rows, the phantom flag applies only when a design BOM was linked, the supplier-sourced flag is copied, and the conversion factor is the part's only when the unit matches the part's unit (else 0 so the BOM derives it).

**Evidence** [bom_plan.py L94–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L94-L122) `BOMPlan.get_bom_item`

**Tests cited** `TestBOMCreator.test_raw_material_keeps_its_own_bom`, `TestBOMCreator.test_assembly_uses_existing_bom_instead_of_a_new_one`, `TestBOMCreator.test_changed_unit_of_measure_gets_its_own_conversion_factor`

---

<a id="e-mfg-bom-plan-340"></a>

### E-MFG-BOM-PLAN-340 · Generated BOMs are inserted and submitted without permission checks

`permission` · trigger `called-by:make_bom` · applies to BOM Creator, BOM · confidence high

Each generated BOM is inserted and submitted with permission checks ignored; the permission gate is the one applied when creation was requested. All normal BOM validation and submit processing still runs.

**Evidence** [bom_plan.py L124–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L124-L128) `BOMPlan.submit_bom`

---

<a id="e-mfg-bom-plan-341"></a>

### E-MFG-BOM-PLAN-341 · Operation plan: grouping and operation numbers

`data-model` · trigger `validate; called-by:BOM plans` · applies to BOM Creator · confidence high

Operation rows and material rows of a design are grouped by the BOM node they belong to (`bom_node_id`, where empty means 0, the finished good). The BOMs of the plan are node 0 plus every node that has operations or materials, in ascending order. The design produces an item at each operation when `track_semi_finished_goods` is set. Operation rows without an `operation_id` receive numbers after the highest existing one, in row order.

**Evidence** [operation_plan.py L14–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L14-L22) `OperationPlan.__init__`; [operation_plan.py L24–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L24-L26) `OperationPlan.bom_node_ids`; [operation_plan.py L28–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L28-L29) `OperationPlan.get_bom_node_ids`; [operation_plan.py L31–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L31-L33) `OperationPlan.produces_item_at_each_operation`; [operation_plan.py L43–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L43-L48) `OperationPlan.set_operation_ids`

---

<a id="e-mfg-bom-plan-342"></a>

### E-MFG-BOM-PLAN-342 · Operation plan validation order

`validation` · trigger `validate; before_update_after_submit` · applies to BOM Creator · confidence high

On every save, for all designs, operation numbers are assigned, each operation row's BOM node and output node must exist, and each material row is validated.

**Refused when**

- An operation row refers to a design part node that does not exist.

**Evidence** [operation_plan.py L35–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L35-L41) `OperationPlan.validate`; [operation_plan.py L50–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L50-L52) `OperationPlan.validate_operation`; [operation_plan.py L87–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L87-L89) `OperationPlan.validate_node`

---

<a id="e-mfg-bom-plan-343"></a>

### E-MFG-BOM-PLAN-343 · Each material row has exactly one source and a valid operation

`validation` · trigger `validate; before_update_after_submit` · applies to BOM Creator · confidence high

A material row must name exactly one of a design part, an item, or an earlier operation's output. Its BOM node and part node must exist, and its operation, if set, must be an operation of that BOM node.

**Refused when**

- None or more than one source is chosen.
- The BOM node or part node does not exist.
- The operation does not belong to that BOM.

**Evidence** [operation_plan.py L54–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L54-L69) `OperationPlan.validate_material`; [operation_plan.py L87–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L87-L89) `OperationPlan.validate_node`

**Tests cited** `TestBOMCreator.test_material_needs_exactly_one_source`

---

<a id="e-mfg-bom-plan-344"></a>

### E-MFG-BOM-PLAN-344 · Using the output of an earlier operation

`validation` · trigger `validate; before_update_after_submit` · applies to BOM Creator · confidence high

A material that consumes another operation's output is allowed only when each operation produces an item. The source must be an operation of the same BOM, the row must name its own consuming operation, and the source must come earlier in the operation row order than the consumer.

**Refused when**

- The design does not produce an item at each operation.
- The source is not an operation of this BOM or no consuming operation is set.
- The source operation is the same as or later than the consuming one.

**Evidence** [operation_plan.py L71–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L71-L85) `OperationPlan.validate_previous_output`

**Tests cited** `TestBOMCreator.test_operation_output_is_used_only_when_each_operation_makes_an_item`

---

<a id="e-mfg-bom-plan-345"></a>

### E-MFG-BOM-PLAN-345 · Items produced and consumed in an operation plan

`data-model` · trigger `called-by:operation plan BOM building` · applies to BOM Creator · confidence high

The last operation of a BOM node produces that node's own item; an earlier one produces the item of its chosen output node, or else its directly named output item. A material resolves to its part node's item, to the output item of its source operation (none if that operation is not found), or to its own item. A BOM node is described by the design name (node 0) or the part name or number.

**Evidence** [operation_plan.py L91–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L91-L95) `OperationPlan.get_output_item`; [operation_plan.py L97–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L97-L108) `OperationPlan.get_material_item`; [operation_plan.py L110–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L110-L114) `OperationPlan.get_bom_name`

**Tests cited** `TestBOMCreator.test_output_of_a_missing_operation_gives_no_item`

---

<a id="e-mfg-bom-plan-346"></a>

### E-MFG-BOM-PLAN-346 · Operation plan problems per BOM

`validation` · trigger `called-by:enqueue_create_boms; called-by:make_boms` · applies to BOM Creator · confidence high

Problems are collected for each BOM node: no item mapped; neither materials nor operations; an operation without workstation type, with time of zero or less, or (when producing an item at each operation and not last) without an output item; and, once per BOM, a material with no resolvable item.

**Refused when**

- The BOM node has no item.
- It has no raw materials or operations.
- An operation lacks a workstation type.
- An operation has no positive time.
- A non-final operation has no output item.
- Some raw material has no item.

**Evidence** [operation_plan.py L116–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L116-L122) `OperationPlan.get_problems`; [operation_plan.py L138–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L138-L156) `OperationPlan.get_bom_problems`; [operation_plan.py L158–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L158-L170) `OperationPlan.get_operation_problems`

---

<a id="e-mfg-bom-plan-347"></a>

### E-MFG-BOM-PLAN-347 · Operation plan cannot make two BOMs for one item

`validation` · trigger `called-by:enqueue_create_boms; called-by:make_boms` · applies to BOM Creator · confidence high

Two BOM nodes mapped to the same item are reported as a problem, since only one BOM is made per item. Unmapped nodes are not compared.

**Refused when**

- Two BOM nodes share an item.

**Evidence** [operation_plan.py L124–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L124-L136) `OperationPlan.get_duplicate_problems`

**Tests cited** `TestBOMCreator.test_operation_plan_refuses_two_boms_for_one_item`, `TestBOMCreator.test_unmapped_parts_are_not_reported_as_mapped_to_one_item`

---

<a id="e-mfg-bom-plan-348"></a>

### E-MFG-BOM-PLAN-348 · Operation plan build order and cycle refusal

`validation` · trigger `called-by:make_boms` · applies to BOM Creator · confidence high

BOMs are ordered depth first so that any BOM node whose item another node consumes is built before it, starting from the nodes in ascending order. A node consumes its material items and, when producing per operation, the output items of all its operations except the last. A node's consumption of its own item is ignored. A dependency loop between different nodes is refused.

**Refused when**

- A BOM uses itself through one or more other BOMs as a raw material.

**Edge cases**

- A node that lists its own item as a raw material is not reported by this check.

**Evidence** [operation_plan.py L172–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L172-L196) `OperationPlan.get_bom_order`; [operation_plan.py L176–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L176-L191) `OperationPlan.get_bom_order.visit`; [operation_plan.py L198–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L198-L203) `OperationPlan.get_items_used`

---

<a id="e-mfg-bom-plan-349"></a>

### E-MFG-BOM-PLAN-349 · Building an operation-plan BOM

`automation` · trigger `called-by:make_boms` · applies to BOM Creator, BOM · confidence high

The BOM has operations when the node has any, and tracks semi-finished goods when it has operations and the design produces per operation. Operations are added in row order, then materials, and the BOM is inserted and submitted.

**Evidence** [operation_plan.py L205–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L205-L223) `OperationPlan.make_bom`

**Tests cited** `TestBOMCreator.test_each_operation_makes_an_item_that_the_next_operation_uses`, `TestBOMCreator.test_sub_assembly_gets_its_own_bom_used_in_the_finished_good_bom`, `TestBOMCreator.test_item_outside_the_design_gets_its_own_sub_assembly_bom`

---

<a id="e-mfg-bom-plan-350"></a>

### E-MFG-BOM-PLAN-350 · Operation rows of a generated BOM

`calculation` · trigger `called-by:OperationPlan.make_bom` · applies to BOM Creator, BOM · confidence high

Each BOM operation takes operation, workstation type and time. When producing per operation it also gets the output item, an output quantity of the row's output quantity (1 when empty or zero) times the BOM quantity, the final-finished-good flag on the last operation, and for earlier operations the BOM made for the output item, if any.

**Formula**

finished_good_qty = (output_quantity or 1) * BOM quantity

**Evidence** [operation_plan.py L225–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L225-L242) `OperationPlan.get_bom_operation`

**Tests cited** `TestBOMCreator.test_operation_output_quantity_is_for_one_finished_good`

---

<a id="e-mfg-bom-plan-351"></a>

### E-MFG-BOM-PLAN-351 · Material rows of a generated operation-plan BOM

`calculation` · trigger `called-by:OperationPlan.make_bom` · applies to BOM Creator, BOM · confidence high

A material row's quantity is the design quantity times the BOM quantity, in its unit or the item's stock unit, built like other generated raw material rows. Output of an earlier operation is never exploded and has no BOM. A row tied to an operation records the operation's one-based position when producing per operation, otherwise the operation name.

**Formula**

qty = material.qty * BOM quantity

**Evidence** [operation_plan.py L244–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L244-L259) `OperationPlan.get_material_bom_item`; [operation_plan.py L261–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L261-L264) `OperationPlan.get_stock_uoms`

**Tests cited** `TestBOMCreator.test_output_of_an_earlier_operation_is_not_exploded`

---

<a id="e-mfg-bom-plan-352"></a>

### E-MFG-BOM-PLAN-352 · Parts used by an operation plan

`data-model` · trigger `called-by:BOMCreator.get_used_parts` · applies to BOM Creator · confidence high

The parts in use are those named as a material's part, as an operation's output node, or as a BOM node, excluding the finished good node 0.

**Edge cases**

- The exclude-from-BOM flag of a part is not consulted by this list.

**Evidence** [operation_plan.py L266–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L266-L270) `OperationPlan.get_used_node_ids`

---

<a id="e-mfg-bom-plan-353"></a>

### E-MFG-BOM-PLAN-353 · Re-pointing operation plan rows after a re-import

`automation` · trigger `called-by:BOMCreator.import_design_file` · applies to BOM Creator · confidence high

Operation rows (BOM node, output node) and material rows (BOM node, part node) are moved to the new node numbers of the same parts. A row referring to a part no longer present is deleted with a warning. Then material rows whose source operation no longer exists are deleted, rows whose consuming operation no longer exists have it cleared, and both tables are renumbered from 1.

**Edge cases**

- Zero node references (finished good) are left as they are.
- A material that consumes an operation output but whose consuming operation was removed keeps the source and has the operation cleared, which validation then refuses (see [E-MFG-BOM-PLAN-344](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-344)).

**Evidence** [operation_plan.py L272–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L272-L288) `OperationPlan.remap_nodes`; [operation_plan.py L290–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/operation_plan.py#L290-L304) `OperationPlan.remap_row`

---

<a id="e-mfg-bom-plan-354"></a>

### E-MFG-BOM-PLAN-354 · Part tree: children and parts in use

`data-model` · trigger `called-by:BOM plans` · applies to BOM Creator · confidence high

Excluded rows are left out of the tree, which removes their whole branch. Parts in use are all rows reachable from the finished good through non-excluded rows. BOMs are needed for the finished good and for each used part that has children.

**Evidence** [part_tree_plan.py L14–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/part_tree_plan.py#L14-L19) `PartTreePlan.__init__`; [part_tree_plan.py L21–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/part_tree_plan.py#L21-L28) `PartTreePlan.get_used_node_ids`; [part_tree_plan.py L30–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/part_tree_plan.py#L30-L31) `PartTreePlan.get_bom_node_ids`

**Tests cited** `TestBOMCreator.test_part_tree_leaves_out_excluded_parts_and_their_branch`

---

<a id="e-mfg-bom-plan-355"></a>

### E-MFG-BOM-PLAN-355 · Part tree problems: mapping completeness

`validation` · trigger `called-by:enqueue_create_boms; called-by:make_boms` · applies to BOM Creator · confidence high

A part tree cannot produce BOMs while the finished good has no item, has no raw materials, or any used part has no item. Duplicate, differing-assembly and cycle problems are added to the same list.

**Refused when**

- The finished good is not mapped to an item.
- The finished good has no raw materials.
- Some used parts have no item (listed by name or number).

**Evidence** [part_tree_plan.py L33–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/part_tree_plan.py#L33-L53) `PartTreePlan.get_problems`

---

<a id="e-mfg-bom-plan-356"></a>

### E-MFG-BOM-PLAN-356 · Same item twice among siblings where one is an assembly

`validation` · trigger `called-by:PartTreePlan.get_problems` · applies to BOM Creator · confidence medium

Within one assembly, two rows mapped to the same item are a problem if either of them has children; identical leaf parts may repeat (their quantities are merged later).

**Refused when**

- Sibling parts share an item and at least one is an assembly.

**Edge cases**

- The check iterates every child group, including groups under excluded rows. From the code, a duplicate inside such an unreached group can add a key to the collection being iterated and raise a runtime error.

**Evidence** [part_tree_plan.py L55–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/part_tree_plan.py#L55-L71) `PartTreePlan.get_duplicate_problems`; [part_tree_plan.py L16–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/part_tree_plan.py#L16-L19) `PartTreePlan.__init__`

---

<a id="e-mfg-bom-plan-357"></a>

### E-MFG-BOM-PLAN-357 · Assemblies of one item must have the same materials

`validation` · trigger `called-by:PartTreePlan.get_problems` · applies to BOM Creator · confidence high

When two used assemblies are mapped to the same item, their merged material lists (item, unit and total quantity, order-independent) must be equal. Other differences such as linked BOMs or operations are not compared.

**Refused when**

- Assemblies mapped to one item have different raw materials.

**Evidence** [part_tree_plan.py L73–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/part_tree_plan.py#L73-L94) `PartTreePlan.get_assembly_problems`

**Tests cited** `TestBOMCreator.test_assemblies_of_one_item_need_the_same_raw_materials`

---

<a id="e-mfg-bom-plan-358"></a>

### E-MFG-BOM-PLAN-358 · A part may not be the item of its own assembly chain

`validation` · trigger `called-by:PartTreePlan.get_problems` · applies to BOM Creator · confidence high

No used part may be mapped to the same item as the finished good or any assembly above it.

**Refused when**

- A part's item equals the item of one of its ancestors.

**Evidence** [part_tree_plan.py L96–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/part_tree_plan.py#L96-L115) `PartTreePlan.get_cycle_problems`

**Tests cited** `TestBOMCreator.test_part_mapped_to_its_own_assembly_is_refused`

---

<a id="e-mfg-bom-plan-359"></a>

### E-MFG-BOM-PLAN-359 · Part tree build order and BOM contents

`automation` · trigger `called-by:make_boms` · applies to BOM Creator, BOM · confidence high

Assemblies are built bottom up, the finished good last. Each BOM gets one row per distinct item and unit among the node's children with quantities added, multiplied by the BOM quantity; the first such part supplies the other attributes. Its operation is used only when the BOM has operations, which only the finished good BOM can.

**Steps**

1. Depth-first visit of children that have children, then the node.
2. New BOM header; routing for the finished good only.
3. Append merged rows and submit.

**Formula**

row quantity = sum(part.qty of same item and unit) * bom_quantity

**Evidence** [part_tree_plan.py L117–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/part_tree_plan.py#L117-L128) `PartTreePlan.get_bom_order`; [part_tree_plan.py L120–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/part_tree_plan.py#L120-L125) `PartTreePlan.get_bom_order.visit`; [part_tree_plan.py L130–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/part_tree_plan.py#L130-L141) `PartTreePlan.make_bom`; [part_tree_plan.py L151–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/part_tree_plan.py#L151-L158) `PartTreePlan.merge_rows`

**Tests cited** `TestBOMCreator.test_part_tree_makes_a_bom_for_every_assembly`, `TestBOMCreator.test_part_tree_adds_quantities_of_parts_mapped_to_one_item`, `TestBOMCreator.test_parts_of_one_item_in_different_units_stay_separate_bom_rows`, `TestBOMCreator.test_part_tree_uses_edited_quantity_and_added_material`

---

<a id="e-mfg-bom-plan-360"></a>

### E-MFG-BOM-PLAN-360 · Routing on the finished good BOM of a part tree

`defaulting` · trigger `called-by:PartTreePlan.make_bom` · applies to BOM Creator, BOM · confidence high

For a non-phantom design that has a routing or any part with an operation, the finished good BOM gets that routing, is marked with operations and transfers material against the Work Order.

**Evidence** [part_tree_plan.py L143–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/part_tree_plan.py#L143-L149) `PartTreePlan.set_routing`

**Tests cited** `TestBOMCreator.test_finished_good_bom_gets_the_operations_of_the_routing`

---

<a id="e-mfg-bom-plan-361"></a>

### E-MFG-BOM-PLAN-361 · Item matching: parts considered and overall flow

`integration` · trigger `called-by:get_suggested_items` · applies to BOM Creator, Item · confidence high

Item suggestions are asked for the part rows that have no item and are not excluded. Of these, matching considers the rows that have a part number or a part name; with none, the result is empty. Parts with identical part number, part name and description are matched once. A known match (earlier design or item code) wins, and fuzzy candidates are scored only otherwise. The result maps each part row to its match and omits rows without one.

**Evidence** [item_matcher.py L19–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L19-L20) `ItemMatcher.__init__`; [item_matcher.py L22–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L22-L36) `ItemMatcher.get_matches`; [item_matcher.py L156–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L156-L157) `get_part_key`; [bom_creator.py L455–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L455-L458) `BOMCreator.get_suggested_items`

---

<a id="e-mfg-bom-plan-362"></a>

### E-MFG-BOM-PLAN-362 · Items available for matching

`report` · trigger `called-by:ItemMatcher.get_matches` · applies to BOM Creator, Item · confidence high

Only items the user can list that are not disabled and not templates are used. Codes are compared by a key that lower-cases and drops everything but digits and latin letters; names only for items that have an item name.

**Evidence** [item_matcher.py L38–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L38-L54) `ItemMatcher.set_items`; [item_matcher.py L160–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L160-L161) `get_code_key`

**Tests cited** `TestBOMCreator.test_item_matcher_skips_items_the_user_cannot_read`

---

<a id="e-mfg-bom-plan-363"></a>

### E-MFG-BOM-PLAN-363 · Reusing the item chosen in earlier designs

`report` · trigger `called-by:ItemMatcher.get_matches` · applies to BOM Creator, Item · confidence high

Designs the user can list that are not cancelled are searched for rows with the same part numbers that already have an item. The item from the most recently modified design wins, and only items in the available set count.

**Evidence** [item_matcher.py L56–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L56-L72) `ItemMatcher.get_earlier_items`

**Tests cited** `TestBOMCreator.test_item_matcher_reuses_the_item_of_the_part_in_an_earlier_design`, `TestBOMCreator.test_item_matcher_skips_designs_the_user_cannot_read`

---

<a id="e-mfg-bom-plan-364"></a>

### E-MFG-BOM-PLAN-364 · Certain matches by history or item code

`calculation` · trigger `called-by:ItemMatcher.get_matches` · applies to BOM Creator, Item · confidence high

A part gets a score of 100, pre-selected, from the earlier design item (basis Earlier Design), else from an item whose code equals the part number, else from the only item whose code key equals the part number's key (basis Item Code). If several items share the key there is no certain match.

**Edge cases**

- A part with an empty key can match an item whose code has no latin letters or digits, if exactly one such item exists.

**Evidence** [item_matcher.py L74–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L74-L83) `ItemMatcher.get_known_match`; [item_matcher.py L160–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L160-L161) `get_code_key`

**Tests cited** `TestBOMCreator.test_item_matcher_maps_a_part_number_written_without_punctuation`

---

<a id="e-mfg-bom-plan-365"></a>

### E-MFG-BOM-PLAN-365 · Fuzzy candidates by code and name

`calculation` · trigger `called-by:ItemMatcher.get_matches` · applies to BOM Creator, Item · confidence high

Candidates come from comparing the part number key with item code keys and the normalised part name with normalised item names, using a similarity ratio. For each comparison at most 5 results scoring at least 50 are kept. A name score replaces a code score only when strictly higher. If the sets of numbers in the two strings differ (leading zeros ignored), the score is capped at one point below 90. An empty query yields nothing.

**Evidence** [item_matcher.py L85–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L85-L96) `ItemMatcher.get_candidates`; [item_matcher.py L98–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L98-L110) `ItemMatcher.get_closest`; [item_matcher.py L12–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L12-L15) `<module>`; [item_matcher.py L169–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L169-L170) `get_numbers`; [item_matcher.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L12-L12) `<module>`

**Tests cited** `TestBOMCreator.test_item_matcher_does_not_tick_an_item_with_other_numbers`, `TestBOMCreator.test_item_matcher_ticks_a_number_written_with_a_leading_zero`

---

<a id="e-mfg-bom-plan-366"></a>

### E-MFG-BOM-PLAN-366 · Name normalisation for matching

`calculation` · trigger `called-by:ItemMatcher` · applies to BOM Creator, Item · confidence high

A name is normalised by the fuzzy library's default processing, separated at every boundary between digits and letters, split into words and re-joined in alphabetical order, so that word order does not matter.

**Evidence** [item_matcher.py L164–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L164-L166) `get_name_key`

**Tests cited** `TestBOMCreator.test_item_matcher_ticks_an_item_name_with_the_words_in_another_order`

---

<a id="e-mfg-bom-plan-367"></a>

### E-MFG-BOM-PLAN-367 · Description evidence raises a candidate score

`calculation` · trigger `called-by:ItemMatcher.get_best_match` · applies to BOM Creator, Item · confidence high

For the candidate items only, descriptions are loaded and stripped of markup. The part name plus stripped part description is compared with each using a token-set ratio, capped at one point below 90; when this exceeds the candidate's code or name score it replaces it, with basis Description. Without text on either side the description score is 0.

**Evidence** [item_matcher.py L112–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L112-L118) `ItemMatcher.get_descriptions`; [item_matcher.py L120–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L120-L128) `ItemMatcher.get_best_match`; [item_matcher.py L138–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L138-L144) `ItemMatcher.get_description_score`; [item_matcher.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L12-L12) `<module>`

**Tests cited** `TestBOMCreator.test_item_matcher_suggests_a_description_match_without_ticking_it`

---
