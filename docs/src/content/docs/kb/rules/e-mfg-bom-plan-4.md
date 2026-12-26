---
title: "E-MFG-BOM-PLAN: rules 368 to 492"
description: "Rule catalogue for Bills of material, production planning and scheduling, part 4 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 6 for [Bills of material, production planning and scheduling](/kb/manufacturing/e-mfg-bom-plan/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-mfg-bom-plan-368"></a>

### E-MFG-BOM-PLAN-368 · Choosing and pre-selecting the best candidate

`calculation` · trigger `called-by:ItemMatcher.get_matches` · applies to BOM Creator, Item · confidence high

Candidates are sorted by score, then item code, then basis, all descending. If the best scores under 70 nothing is suggested. It is pre-selected only when it scores at least 90 and no other candidate has an equal score. The reported score is rounded to a whole number.

**Evidence** [item_matcher.py L130–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L130-L136) `ItemMatcher.get_best_match`; [item_matcher.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L12-L13) `<module>`; [item_matcher.py L147–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L147-L153) `get_match`

**Tests cited** `TestBOMCreator.test_item_matcher_does_not_tick_one_of_two_equal_matches`, `TestBOMCreator.test_item_matcher_skips_a_part_without_a_close_item`

---

<a id="e-mfg-bom-plan-369"></a>

### E-MFG-BOM-PLAN-369 · Material cost recalculation on a design

`calculation` · trigger `validate; before_update_after_submit` · applies to BOM Creator · confidence high

On each save the design's exchange rates, row conversion factors and part rates are recalculated, and the raw material cost is taken from the part tree; for a design that produces an item at each operation it is then replaced by the cost of the operation plan materials.

**Evidence** [material_cost.py L15–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/material_cost.py#L15-L16) `MaterialCost.__init__`; [material_cost.py L18–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/material_cost.py#L18-L23) `MaterialCost.set_costs`

---

<a id="e-mfg-bom-plan-370"></a>

### E-MFG-BOM-PLAN-370 · Currency and exchange rate of a design

`calculation` · trigger `called-by:MaterialCost.set_costs` · applies to BOM Creator · confidence high

An empty design currency becomes the company currency, whose `conversion_rate` is 1. For a foreign currency the buying rate to company currency is obtained, without passing a date, when the stored rate is 0 or 1, or when the currency of a saved design changed; otherwise the stored rate is kept.

**Settings**

- Currency Exchange Settings `disabled`: when on, no external rate is fetched.

**Edge cases**

- The rate lookup returns 0 when there is no stored rate and Currency Exchange Settings is disabled; the 0 is stored, and the material rate lookup then divides by 1 instead.

**Evidence** [material_cost.py L25–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/material_cost.py#L25-L34) `MaterialCost.set_exchange_rates`; [utils.py L134–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L134-L137) `get_exchange_rate`; [material_cost.py L166–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/material_cost.py#L166-L166) `MaterialCost.get_rate`

**Tests cited** `TestBOMCreator.test_currency_change_refreshes_the_exchange_rate`

---

<a id="e-mfg-bom-plan-371"></a>

### E-MFG-BOM-PLAN-371 · Price list exchange rate of a design

`calculation` · trigger `called-by:MaterialCost.set_costs` · applies to BOM Creator · confidence high

Unless costing is by price list with a buying price list chosen, the price list conversion rate is 1. Otherwise the price list currency is recorded; the rate is 1 if it is the company currency, else fetched (buying) when the stored rate is 0 or 1 or the price list currency of a saved design changed.

**Edge cases**

- When the basis is not Price List or no list is chosen, only the rate is reset; a previously recorded price list currency is left as it is.

**Evidence** [material_cost.py L36–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/material_cost.py#L36-L50) `MaterialCost.set_exchange_rates`

---

<a id="e-mfg-bom-plan-372"></a>

### E-MFG-BOM-PLAN-372 · Unit conversion and stock quantity of design parts

`calculation` · trigger `called-by:MaterialCost.set_costs` · applies to BOM Creator · confidence high

For each mapped row the stock unit is read from the item. The conversion factor is the item's own unit table value for the row's unit, else the factor already on the row. If there is no unit, the unit is the stock unit, or no factor is known, the unit is set to the stock unit with factor 1. Stock quantity is quantity times factor, unrounded.

**Edge cases**

- An unknown unit is replaced by the stock unit while the quantity is kept unchanged.
- Template and global unit conversions are not consulted.

**Formula**

stock_qty = qty * conversion_factor

**Evidence** [material_cost.py L52–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/material_cost.py#L52-L63) `MaterialCost.set_conversion_factors`; [material_cost.py L168–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/material_cost.py#L168-L179) `MaterialCost.get_uom_factors`; [material_cost.py L181–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/material_cost.py#L181-L192) `MaterialCost.get_stock_uoms`

**Tests cited** `TestBOMCreator.test_unit_of_measure_sets_stock_quantity_and_amount`, `TestBOMCreator.test_stock_unit_without_a_conversion_row_gets_factor_one`

---

<a id="e-mfg-bom-plan-373"></a>

### E-MFG-BOM-PLAN-373 · Cost roll-up of the part tree

`calculation` · trigger `called-by:MaterialCost.set_costs` · applies to BOM Creator · confidence high

Rate and amount are reset on all rows. Only mapped, non-excluded rows take part, grouped under their parent (top level is node 0). The design's raw material cost is the rolled-up cost of the top level times the design quantity (1 if empty). Rows under an unmapped or excluded assembly are never visited and add nothing.

**Edge cases**

- Base rate and base amount of rows not visited are not reset.

**Formula**

raw_material_cost = cost(0) * (qty or 1)

**Evidence** [material_cost.py L65–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/material_cost.py#L65-L74) `MaterialCost.set_part_rates`

**Tests cited** `TestBOMCreator.test_assembly_cost_is_the_cost_of_its_raw_materials`

---

<a id="e-mfg-bom-plan-374"></a>

### E-MFG-BOM-PLAN-374 · Rate and amount of each part

`calculation` · trigger `called-by:MaterialCost.set_part_rates` · applies to BOM Creator · confidence high

A row's rate is, in order of precedence: for an assembly with costed children, the sum of the children times its conversion factor; else, if its BOM is known and it is to be exploded and not supplier sourced, the BOM cost per good unit times conversion factor divided by the design conversion rate; else the material rate lookup. Amount is rate times quantity; base rate and base amount are these times the conversion rate, each rounded to its field precision. The amounts are added unrounded.

**Edge cases**

- A row with costed child rows takes the children's sum even when it is marked do-not-explode or supplier sourced.

**Formula**

amount = rate * qty; base_rate = round(rate * conversion_rate); base_amount = round(amount * conversion_rate)

**Evidence** [material_cost.py L76–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/material_cost.py#L76-L101) `MaterialCost.get_part_cost`

**Tests cited** `TestBOMCreator.test_part_using_an_existing_bom_costs_the_bom`, `TestBOMCreator.test_rates_are_converted_to_the_creator_currency`

---

<a id="e-mfg-bom-plan-375"></a>

### E-MFG-BOM-PLAN-375 · Cost per good unit of a referenced BOM

`calculation` · trigger `called-by:MaterialCost.set_part_rates` · applies to BOM Creator · confidence high

For BOMs named on rows that are to be exploded, the unit cost is the BOM's company-currency total cost divided by its good quantity: quantity minus process loss, or the quantity (1 if empty) when that is not positive. No filter on submission or activity is applied here.

**Formula**

unit cost = base_total_cost / good quantity

**Evidence** [material_cost.py L103–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/material_cost.py#L103-L113) `MaterialCost.get_bom_costs`; [material_cost.py L195–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/material_cost.py#L195-L197) `get_good_quantity`

---

<a id="e-mfg-bom-plan-376"></a>

### E-MFG-BOM-PLAN-376 · Material rate lookup for design parts and materials

`calculation` · trigger `called-by:MaterialCost` · applies to BOM Creator · confidence high

The rate follows the design's costing method, with the design's company, the default warehouse and its warehouse-based-rate flag. A price list rate is multiplied by the price list conversion rate, and the result of any method is divided by the design conversion rate to give design currency.

**Edge cases**

- A supplier-sourced flag is passed to the lookup but the lookup routine does not read it, so supplier-sourced leaf parts still get a rate.

**Formula**

rate = lookup * (plc_conversion_rate if Price List) / conversion_rate

**Evidence** [material_cost.py L146–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/material_cost.py#L146-L166) `MaterialCost.get_rate`; [bom.py L1652–1685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1652-L1685) `get_bom_item_rate`

**Tests cited** `TestBOMCreator.test_rate_is_taken_from_the_default_warehouse`

---

<a id="e-mfg-bom-plan-378"></a>

### E-MFG-BOM-PLAN-378 · Material cost of an operation-plan design

`calculation` · trigger `called-by:MaterialCost.set_costs` · applies to BOM Creator · confidence high

For a design that produces an item at each operation, material rows are grouped by BOM node, and the cost of the materials of node 0, rolled up through part nodes (see [E-MFG-BOM-PLAN-379](/kb/rules/e-mfg-bom-plan-4/#e-mfg-bom-plan-379)), is multiplied by the design quantity (1 if empty). Operation costs are not included.

**Edge cases**

- Materials of a BOM node that no material row under node 0 reaches through a design part, for example a node reached only as an operation output, are not counted.

**Formula**

material cost = cost(node 0) * (qty or 1)

**Evidence** [material_cost.py L115–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/material_cost.py#L115-L124) `MaterialCost.get_operation_plan_cost`; [material_cost.py L128–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/material_cost.py#L128-L134) `MaterialCost.get_material_cost`

**Tests cited** `TestBOMCreator.test_operation_plan_cost_counts_sub_assembly_materials`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-379"></a>

### E-MFG-BOM-PLAN-379 · Roll-up of operation-plan material rows

`calculation` · trigger `called-by:MaterialCost.get_operation_plan_cost` · applies to BOM Creator · confidence high

For each material row of a node, rows fed by an earlier operation and rows pointing at an unmapped part are skipped. A part with its own material list is costed recursively from that list (each node at most once on a path); another part uses the rate computed for it in the part tree; a plain item is looked up with its unit (stock unit if blank) and the item's factor (1 if none). Each rate times the row quantity is added.

**Edge cases**

- The recursive or part rate is not multiplied by a unit conversion factor here.

**Formula**

cost = sum(rate * qty)

**Evidence** [material_cost.py L126–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/material_cost.py#L126-L144) `MaterialCost.get_material_cost`

**Tests cited** `TestBOMCreator.test_operation_plan_cost_counts_sub_assembly_materials`

---

<a id="e-mfg-bom-plan-380"></a>

### E-MFG-BOM-PLAN-380 · Retention of cost-update logs

`automation` · trigger `scheduler:log cleanup` · applies to BOM Update Log · confidence medium

The log cleanup routine of BOM Update Log removes, with their references, logs of type Update Cost created more than the given number of days ago (90 when not given). Replace BOM logs are never removed by it.

**Conditions**

- Runs only if the framework's log cleanup is configured to call it for this document type.

**Steps**

1. Select matching names.
2. In batches, delete attached files, rows referring to the logs (comments, versions, to-dos, shares, view logs, follows, notifications), then the logs.

**Open questions**

- This application's hooks do not register BOM Update Log among the default log clearing types, so the schedule depends on site configuration.

**Evidence** [bom_update_log.py L47–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L47-L56) `BOMUpdateLog.clear_old_logs`; [__init__.py L22–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/__init__.py#L22-L36) `clear_logs_with_references`; [__init__.py L12–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/__init__.py#L12-L20) `<module>`

---

<a id="e-mfg-bom-plan-381"></a>

### E-MFG-BOM-PLAN-381 · Documents linked on the BOM dashboard

`data-model` · trigger `client` · applies to BOM · confidence high

The BOM form's connections panel lists documents that refer to the BOM through `bom_no`, except Item (through `default_bom`) and purchase order, receipt and invoice (through `bom`). They are grouped as Stock (Item, Stock Entry, Quality Inspection), Manufacture (BOM, Work Order, Job Card) and Subcontract (the three purchase documents). Creating new records from the panel is disabled for Item, the purchase documents, Job Card, Stock Entry and BOM.

**Evidence** [bom_dashboard.py L4–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom_dashboard.py#L4-L30) `get_data`

---

<a id="e-mfg-bom-plan-382"></a>

### E-MFG-BOM-PLAN-382 · BOM Update Log validation: checks by update type and status reset

`validation` · trigger `validate` · applies to BOM Update Log · confidence high

Every time a BOM Update Log is validated, the checks depend on its `update_type`. For `Replace BOM` the system checks, in this order, that both BOMs are given, that they differ, that the pair is compatible, and that the current BOM is not used by an operation of a BOM that tracks semi-finished goods. For any other type (that is, `Update Cost`) it only checks that no other cost update is in progress. When the checks pass, `status` is set to `Queued`, whatever it was before.

**Conditions**

- The log is being saved or submitted; logs are normally created and submitted in one step by `create_bom_update_log`.

**Steps**

1. Branch on `update_type`.
2. Run the checks of that branch; any failure stops the save.
3. Set `status` to `Queued`.

**Evidence** [bom_update_log.py L58–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L58-L67) `BOMUpdateLog.validate`; [bom_update_tool.py L98–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.py#L98-L114) `create_bom_update_log`

**Tests cited** `TestBOMUpdateLog.test_bom_update_log_validate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-383"></a>

### E-MFG-BOM-PLAN-383 · Discarding a BOM Update Log marks it Cancelled

`state` · trigger `on_discard` · applies to BOM Update Log · confidence high

When a draft BOM Update Log is discarded, the system writes `Cancelled` straight into its `status` field. Nothing else changes and no queued work is stopped by this step.

**Evidence** [bom_update_log.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L69-L70) `BOMUpdateLog.on_discard`

---

<a id="e-mfg-bom-plan-384"></a>

### E-MFG-BOM-PLAN-384 · BOM replacement needs both the current and the new BOM

`validation` · trigger `validate` · applies to BOM Update Log · confidence high

For a `Replace BOM` log, the save is refused unless both `current_bom` and `new_bom` are filled. The refusal is raised as the specific error class `BOMMissingError`. The check does nothing for other update types.

**Refused when**

- `current_bom` or `new_bom` is empty on a replacement: the user is told, as a mandatory-field error, to give both the current and the new BOM.

**Evidence** [bom_update_log.py L72–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L72-L78) `BOMUpdateLog.validate_boms_are_specified`

---

<a id="e-mfg-bom-plan-385"></a>

### E-MFG-BOM-PLAN-385 · BOM replacement: the two BOMs must differ

`validation` · trigger `validate` · applies to BOM Update Log · confidence high

For a BOM replacement the system compares `current_bom` and `new_bom` after turning each into text (a missing value becomes an empty string) and refuses the save when they are equal.

**Refused when**

- The current and the new BOM are the same: the user is told they cannot be the same.

**Evidence** [bom_update_log.py L80–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L80-L82) `BOMUpdateLog.validate_same_bom`

---

<a id="e-mfg-bom-plan-386"></a>

### E-MFG-BOM-PLAN-386 · BOM replacement: compatibility of current and new BOM

`validation` · trigger `validate` · applies to BOM Update Log · confidence high

For a BOM replacement the system reads both BOM records and applies three checks in order. Both must produce the same item (`item`). The new BOM must be submitted (`docstatus` 1) and active (`is_active`). Both must have the same `company` and the same `currency`. No such state check is made on the current BOM, so a draft, cancelled or inactive current BOM can be replaced.

**Refused when**

- The two BOMs are not for the same item: the user is told so.
- The new BOM is not submitted or not active: the user is told the new BOM must be submitted and active.
- Company or currency differ: the user is told both BOMs must share company and currency.

**Edge cases**

- A BOM name that does not exist is treated as an empty record; it then fails the item check, or, if both are missing, the check on the new BOM.

**Evidence** [bom_update_log.py L84–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L84-L103) `BOMUpdateLog.validate_bom_items`

**Tests cited** `TestBOMUpdateLog.test_replace_refuses_unusable_new_bom`

---

<a id="e-mfg-bom-plan-387"></a>

### E-MFG-BOM-PLAN-387 · BOM replacement refused for operation BOMs of semi-finished-goods BOMs

`validation` · trigger `validate` · applies to BOM Update Log, BOM · confidence high

A replacement is refused when the current BOM is set as the BOM of an operation (`BOM Operation` field `bom_no`) in any BOM that is not cancelled (`docstatus` below 2) and has `track_semi_finished_goods` set. The distinct names of those BOMs are listed to the user, who is told to amend them so that the operation materials are fetched again.

**Refused when**

- At least one non-cancelled BOM tracking semi-finished goods uses the current BOM on an operation: the user is told which BOMs and to amend them instead.

**Evidence** [bom_update_log.py L105–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L105-L127) `BOMUpdateLog.validate_not_a_semi_finished_goods_operation_bom`

**Tests cited** `TestBOMUpdateLog.test_replace_refuses_semi_finished_goods_operation_boms`

---

<a id="e-mfg-bom-plan-388"></a>

### E-MFG-BOM-PLAN-388 · Only one BOM cost update may be started while another is fresh

`validation` · trigger `validate` · applies to BOM Update Log · confidence high

When an `Update Cost` log is validated, the system reads one BOM Update Log of type `Update Cost` whose `status` is `Queued` or `In Progress`. The query states no ordering, so the framework default for this document type applies (newest created first), and it filters neither on document state nor on the log being saved. If the log read has a `modified` date less than one day before today (in practice, today), the save is refused with a link to it. An unfinished log last modified on an earlier date does not block.

**Refused when**

- A queued or running cost update was modified today: the user is told an update is already in progress and to wait until the linked log is complete.

**Edge cases**

- A draft log that was saved but not submitted also has status Queued, so it blocks others, and submitting it on the same day finds itself and is refused.
- If several unfinished logs exist, only the newest created is judged, even if an older one was modified more recently.

**Porting notes**

- Progress of a running job is written with direct update queries that set only the given fields, so the block is based on when the log was last saved as a document. This read takes no lock, so two requests at the same moment can both pass.

**Evidence** [bom_update_log.py L129–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L129-L144) `BOMUpdateLog.validate_bom_cost_update_in_progress`; [bom_update_log.json L136–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.json#L136-L137) `<module>`; [query.py L1345–1350](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1345-L1350) `Engine._apply_default_order_by`

---

<a id="e-mfg-bom-plan-389"></a>

### E-MFG-BOM-PLAN-389 · Submitting a BOM Update Log queues the background job

`automation` · trigger `on_submit` · applies to BOM Update Log · confidence high

Submitting a BOM Update Log does not change any BOM directly; it queues a background job that runs after the database transaction commits (immediately when the test flag is on). For `Replace BOM` the job is `run_replace_bom_job`, given the current and new BOM names, with a time limit of 40000 seconds. For `Update Cost` the job is `process_boms_cost_level_wise`, placed on the `long` queue.

**Porting notes**

- Requires a job queue that can defer dispatch until commit.

**Evidence** [bom_update_log.py L146–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L146-L164) `BOMUpdateLog.on_submit`

---

<a id="e-mfg-bom-plan-390"></a>

### E-MFG-BOM-PLAN-390 · BOM replacement job: status life cycle and failure handling

`state` · trigger `called-by:BOMUpdateLog.on_submit` · applies to BOM Update Log · confidence high

The replacement job first sets the log `status` to `In Progress` and commits (outside tests), then switches on automatic commit for large write volumes and runs `replace_bom` with the two BOM names and the log name. On success `status` becomes `Completed`. Any exception is passed to `handle_exception`, which fails the log. In all cases automatic commit is switched off again and, outside tests, the transaction is committed.

**Conditions**

- Queued by submitting a `Replace BOM` log.

**Steps**

1. Set `In Progress` and commit.
2. Enable automatic commit on many writes and replace the BOM.
3. Set `Completed`, or on error fail the log.
4. Disable automatic commit and commit.

**Porting notes**

- Because intermediate commits may happen during a large replacement, a failure part way can leave some parent BOMs already rewritten; the rollback only undoes what was not yet committed.

**Evidence** [bom_update_log.py L167–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L167-L189) `run_replace_bom_job`

**Tests cited** `TestBOMUpdateLog.test_bom_update_log_completion`

---

<a id="e-mfg-bom-plan-391"></a>

### E-MFG-BOM-PLAN-391 · BOM cost update: start of the first level or of the next level

`automation` · trigger `called-by:BOMUpdateLog.on_submit, resume_bom_cost_update_jobs` · applies to BOM Update Log · confidence high

The cost update works level by level from the bottom of the BOM tree. When the log passed in still has `status` `Queued`, level 0 consists of the leaf BOMs returned by `get_leaf_boms`; if there are none the log is set to `Completed` and nothing else happens, otherwise `status` becomes `In Progress`, `current_level` 0 and `processed_boms` an empty JSON object. Otherwise the call resumes: without a list of parent BOMs it does nothing, and with one the level becomes `current_level` plus 1 and those parents are the BOMs to process. The log fields are written and committed, then the batch jobs are queued.

**Steps**

1. Choose the BOM set and level.
2. Write the progress fields to the log and commit.
3. Call `queue_bom_cost_jobs`.
4. On any exception call `handle_exception`, which fails the log.

**Evidence** [bom_update_log.py L192–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L192-L228) `process_boms_cost_level_wise`

**Tests cited** `TestBOMUpdateLog.test_update_cost_without_leaf_boms_completes`

---

<a id="e-mfg-bom-plan-392"></a>

### E-MFG-BOM-PLAN-392 · BOM cost update batches of one level

`automation` · trigger `called-by:process_boms_cost_level_wise` · applies to BOM Update Log · confidence high

The BOMs of one level are split into consecutive batches of at most 7000 names, numbered from 1. For each batch a child row is inserted in `bom_batches` with the level, the batch number and `status` `Pending`, and a job `update_cost_in_level` with that batch is queued on the `long` queue, so batches of a level can run in parallel.

**Edge cases**

- An empty list queues nothing and creates no rows.

**Porting notes**

- The job is queued without waiting for commit, although the batch row it must update is only inserted in the current transaction; a fast worker could run before the row is visible. A port should commit the row before dispatch.

**Evidence** [bom_update_log.py L231–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L231-L255) `queue_bom_cost_jobs`

---

<a id="e-mfg-bom-plan-393"></a>

### E-MFG-BOM-PLAN-393 · Scheduled resume of cost updates: when a level is complete

`automation` · trigger `scheduler:cron 0/15 * * * *` · applies to BOM Update Log · confidence high

A scheduled job, wired to run every 15 minutes, reads all `Update Cost` logs with `status` `In Progress`. For each it reads the batch rows of the log's `current_level`. The log is skipped when there are no batch rows for that level or when any row is still `Pending`.

**Edge cases**

- The function's own description speaks of 5 minutes, while the schedule wiring says every 15 minutes; the wiring decides.
- A batch job that died without raising leaves its row `Pending`, and the log then stays `In Progress` for ever.

**Porting notes**

- No lock is taken on the log, so overlapping scheduler runs could advance the same level twice.

**Evidence** [bom_update_log.py L258–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L258-L286) `resume_bom_cost_update_jobs`; [hooks.py L543–548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L543-L548) `<module>`

---

<a id="e-mfg-bom-plan-394"></a>

### E-MFG-BOM-PLAN-394 · Scheduled resume: advance to the parent level or complete the log

`state` · trigger `scheduler:cron 0/15 * * * *` · applies to BOM Update Log · confidence high

When every batch of the current level is done, the system combines the updated BOMs with those processed earlier and asks `get_next_higher_level_boms` for the parents that are now ready. If there are none, the log `status` becomes `Completed`, `processed_boms` is emptied and all batch rows of the log are deleted. If there are parents, the status stays `In Progress`, the accumulated processed set is saved as JSON, and `process_boms_cost_level_wise` is called with a freshly loaded log to start the next level. The status and processed set are committed before the next step.

**Conditions**

- The log is an `In Progress` cost update and no batch of its current level is `Pending`.

**Edge cases**

- An exception while computing the parents is not caught here, so it stops the loop over the remaining logs.

**Evidence** [bom_update_log.py L287–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L287-L311) `resume_bom_cost_update_jobs`

**Tests cited** `TestBOMUpdateLog.test_update_cost_reaches_parents_of_inactive_child`

---

<a id="e-mfg-bom-plan-395"></a>

### E-MFG-BOM-PLAN-395 · Collecting the BOMs finished in a cost-update level

`calculation` · trigger `called-by:resume_bom_cost_update_jobs` · applies to BOM Update Log · confidence high

The processed set of a cost-update log is read from its `processed_boms` JSON (an empty object when blank). For every batch row of the level, the BOM names stored in `boms_updated` are appended to the list of current BOMs and marked as processed. The function returns both the list of this level's BOMs and the enlarged processed set.

**Evidence** [bom_update_log.py L314–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L314-L330) `get_processed_current_boms`

---

<a id="e-mfg-bom-plan-396"></a>

### E-MFG-BOM-PLAN-396 · Replacing a BOM in all parent BOMs

`posting` · trigger `called-by:run_replace_bom_job` · applies to BOM, BOM Update Log · confidence high

Replacement first repoints every non-cancelled reference from the current BOM to the new BOM, then clears the cached `bom_children` tree and takes all ancestors of the new BOM, ordered so that each BOM comes after its children. Each ancestor is loaded without a row lock. Its exploded item rows are rebuilt: the stored rows are deleted and reinserted in item-code order, with amount equal to `stock_qty` times rate and consumption per unit equal to `stock_qty` divided by the BOM `quantity`. Its cost is then recalculated with operation, raw material, secondary item and exploded rows saved (workstation hour rates are not refreshed), the header is written directly to the database, and a version record is stored that names the BOM Update Log as the source. Ancestors are updated even when they are submitted.

**Conditions**

- The log passed the replacement validations.

**Steps**

1. Repoint `bom_no` references.
2. Clear the BOM tree cache.
3. Find and order all ancestors of the new BOM.
4. For each: rebuild exploded items, recalculate cost, write, record a version.

**Refused when**

- Repointing has made the new BOM its own ancestor: the replacement job fails with a BOM recursion message.

**Edge cases**

- Parents that already used the new BOM before the replacement are recalculated as well.
- A new BOM that already contains one of the parents of the current BOM is not detected when the request is made; the recursion only shows after repointing, inside the job.

**Porting notes**

- The writes bypass the normal document save, so save hooks and validations of the parent BOMs do not run; a copy of the old state is kept in memory only to produce the version record.

**Evidence** [bom_updation_utils.py L17–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_updation_utils.py#L17-L42) `replace_bom`; [bom_updation_utils.py L94–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_updation_utils.py#L94-L102) `get_bom_links_query`; [bom.py L1173–1189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1173-L1189) `BOM.calculate_cost`; [bom.py L1374–1377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1374-L1377) `BOM.update_exploded_items`; [bom.py L1474–1490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1474-L1490) `BOM.add_exploded_items`; [bom_updation_utils.py L84–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_updation_utils.py#L84-L85) `get_ancestor_boms`

**Tests cited** `TestBOMUpdateTool.test_replace_bom`, `TestBOMUpdateLog.test_bom_replace_for_root_bom`, `TestBOMUpdateLog.test_replace_recalculates_rows_in_their_uom`

---

<a id="e-mfg-bom-plan-397"></a>

### E-MFG-BOM-PLAN-397 · Cost update of one batch of BOMs

`automation` · trigger `called-by:queue_bom_cost_jobs` · applies to BOM Update Log · confidence high

A batch job first reads the log's stored `status` and does nothing when it is `Failed`. Otherwise it updates the cost of all BOMs in the batch, then marks the batch row `Completed` and stores the batch's BOM names as JSON in `boms_updated`. An exception fails the whole log through `handle_exception`, and the batch row is left unchanged. BOMs already committed inside the batch (the update commits periodically) keep their new cost. Outside tests the transaction is committed in every case, including the early return.

**Edge cases**

- Only `Failed` stops a batch; a log marked `Cancelled` is not tested for.
- Batches of the same level that start after one batch has failed the log do nothing; batches already running are not interrupted.

**Evidence** [bom_updation_utils.py L45–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_updation_utils.py#L45-L66) `update_cost_in_level`; [bom_updation_utils.py L153–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_updation_utils.py#L153-L154) `update_cost_in_boms`

---

<a id="e-mfg-bom-plan-398"></a>

### E-MFG-BOM-PLAN-398 · All ancestors of a BOM and recursion refusal

`calculation` · trigger `called-by:replace_bom, enqueue_replace_bom` · applies to BOM · confidence high

The ancestors of a BOM are found breadth first: in each step the system selects the distinct parents that reference any BOM of the previous step, keeps those not seen before, and stops when no new parent appears. If the starting BOM turns up among its own ancestors, the operation is refused as a BOM recursion.

**Refused when**

- The starting BOM is found among its own ancestors: the user is told this is a BOM recursion.

**Edge cases**

- A BOM with no parents yields an empty list.

**Evidence** [bom_updation_utils.py L69–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_updation_utils.py#L69-L87) `get_ancestor_boms`

---

<a id="e-mfg-bom-plan-399"></a>

### E-MFG-BOM-PLAN-399 · What counts as a parent-child link between BOMs

`data-model` · trigger `called-by:get_ancestor_boms, sort_children_first` · applies to BOM, BOM Item, BOM Operation · confidence high

A BOM is a child of another BOM when it is referenced in `bom_no` either by a component row (`BOM Item`) or by an operation row (`BOM Operation`) of that BOM. Both kinds of row count only when the parent is a BOM and the row is not cancelled (`docstatus` below 2), so links from draft BOMs are included. The two result sets are combined.

**Evidence** [bom_updation_utils.py L90–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_updation_utils.py#L90-L102) `get_bom_links_query`

**Tests cited** `TestBOMUpdateLog.test_replace_needs_write_access_to_operation_linked_parents`

---

<a id="e-mfg-bom-plan-400"></a>

### E-MFG-BOM-PLAN-400 · Repointing BOM references from the old to the new BOM

`posting` · trigger `called-by:replace_bom` · applies to BOM, BOM Item, BOM Operation · confidence high

In both `BOM Item` and `BOM Operation`, every row whose `bom_no` equals the current BOM, whose parent is a BOM and which is not cancelled (`docstatus` below 2) gets the new BOM in `bom_no`. The update is made directly in the database, for draft and submitted parents alike. Rows of cancelled BOMs keep the old reference.

**Evidence** [bom_updation_utils.py L105–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_updation_utils.py#L105-L112) `update_new_bom_in_bom_items`

---

<a id="e-mfg-bom-plan-401"></a>

### E-MFG-BOM-PLAN-401 · Ordering ancestor BOMs so children are recalculated first

`calculation` · trigger `called-by:replace_bom` · applies to BOM · confidence high

Given the ancestor BOMs, the system reads the links where both parent and child are in that set and performs a topological ordering: BOMs with no pending child in the set are taken first (the most recently readied one first), and a parent becomes ready once all its children in the set have been placed. Lists with fewer than 2 entries are returned unchanged.

**Edge cases**

- BOMs that are part of a cycle never become ready and are silently left out of the result.

**Evidence** [bom_updation_utils.py L115–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_updation_utils.py#L115-L142) `sort_children_first`

---

<a id="e-mfg-bom-plan-402"></a>

### E-MFG-BOM-PLAN-402 · Recalculating the cost of a list of BOMs

`calculation` · trigger `called-by:update_cost_in_level` · applies to BOM · confidence high

For each BOM of the list the system loads it with a row lock, refreshes workstation hour rates, recalculates operation, raw material, secondary item and exploded costs with the child rows saved, and writes the header directly to the database. The total cost is operating cost plus raw material cost minus secondary items cost, and the company-currency total is rounded to the precision of `base_total_cost`. No version record is written. Outside tests it commits after the first BOM and after every 50th one from there, which also releases the locks.

**Edge cases**

- The function itself does not test whether a BOM is still submitted or active.

**Formula**

total_cost = operating_cost + raw_material_cost - secondary_items_cost

**Evidence** [bom_updation_utils.py L145–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_updation_utils.py#L145-L154) `update_cost_in_boms`; [bom.py L1173–1189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1173-L1189) `BOM.calculate_cost`

**Tests cited** `TestBOMUpdateTool.test_bom_cost`

---

<a id="e-mfg-bom-plan-403"></a>

### E-MFG-BOM-PLAN-403 · Which parent BOMs form the next cost-update level

`calculation` · trigger `called-by:resume_bom_cost_update_jobs` · applies to BOM · confidence high

The candidates are the distinct parents of the BOMs just processed. A candidate joins the next level only when every one of its child BOMs is already in the processed set; a candidate with an unprocessed child waits for a later level. The order of the result is not defined.

**Evidence** [bom_updation_utils.py L157–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_updation_utils.py#L157-L180) `get_next_higher_level_boms`; [bom_updation_utils.py L160–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_updation_utils.py#L160-L162) `get_next_higher_level_boms._all_children_are_processed`

---

<a id="e-mfg-bom-plan-404"></a>

### E-MFG-BOM-PLAN-404 · Leaf BOMs: the starting set of a cost update

`calculation` · trigger `called-by:process_boms_cost_level_wise` · applies to BOM · confidence high

A leaf BOM is a submitted, active BOM none of whose component rows references a child BOM that is itself submitted and active. A component pointing to an inactive or unsubmitted child BOM therefore does not stop its parent from being a leaf. Only component rows are considered, not operation rows.

**Evidence** [bom_updation_utils.py L183–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_updation_utils.py#L183-L207) `get_leaf_boms`

**Tests cited** `TestBOMUpdateLog.test_update_cost_reaches_parents_of_inactive_child`

---

<a id="e-mfg-bom-plan-405"></a>

### E-MFG-BOM-PLAN-405 · Dependency map used to climb BOM levels

`calculation` · trigger `called-by:get_next_higher_level_boms` · applies to BOM · confidence high

The system builds two maps from all component rows whose parent BOM and referenced child BOM are both submitted and active: child to the list of its parents, and parent to the list of its children. BOM links made through operation rows are not part of these maps.

**Evidence** [bom_updation_utils.py L210–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_updation_utils.py#L210-L245) `_generate_dependence_map`

---

<a id="e-mfg-bom-plan-406"></a>

### E-MFG-BOM-PLAN-406 · Writing progress values to a BOM Update Log

`state` · trigger `called-by:BOM update jobs` · applies to BOM Update Log · confidence high

Progress and status values are written to a BOM Update Log by a direct update query that sets exactly the given fields on the named log. When there are no values nothing is done. A commit follows only when the caller asks for it and the run is not a test.

**Porting notes**

- The direct query skips document events, permission checks and the automatic change of the last-modified time.

**Evidence** [bom_updation_utils.py L248–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_updation_utils.py#L248-L262) `set_values_in_log`

---

<a id="e-mfg-bom-plan-407"></a>

### E-MFG-BOM-PLAN-407 · Failing a BOM update after an error

`state` · trigger `called-by:run_replace_bom_job, process_boms_cost_level_wise, update_cost_in_level` · applies to BOM Update Log · confidence high

When a BOM update job raises an error, the current transaction is rolled back, an error log with the title `BOM Update Tool Error` is created, and the BOM Update Log gets `status` `Failed` with a link to it in `error_log`. No retry is scheduled.

**Evidence** [bom_updation_utils.py L265–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_updation_utils.py#L265-L270) `handle_exception`

---

<a id="e-mfg-bom-plan-408"></a>

### E-MFG-BOM-PLAN-408 · Requesting a BOM replacement: input and permission checks

`permission` · trigger `api:erpnext.manufacturing.doctype.bom_update_tool.bom_update_tool.enqueue_replace_bom` · applies to BOM Update Tool, BOM Update Log, BOM · confidence high

The replacement request takes the two names from `boms` (or else `args`), accepting a JSON string. Both `current_bom` and `new_bom` must be given; they are turned into text. The caller needs write permission on the current BOM and read permission on the new BOM. The system then collects the ancestors of both BOMs, excluding the two themselves, and requires write permission on every one, in sorted order. Only then is the log created and submitted, and it is returned.

**Refused when**

- Either BOM name is missing: the user is told to give the current and new BOM.
- No write permission on the current BOM: a permission error is raised.
- No read permission on the new BOM: a permission error is raised.
- No write permission on an ancestor of either BOM: the request is refused.
- A recursion is found while collecting ancestors: the request is refused.

**Edge cases**

- A missing write permission on any ancestor BOM also refuses the request with a permission error.
- A recursion found while collecting ancestors refuses the request.

**Evidence** [bom_update_tool.py L34–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.py#L34-L68) `enqueue_replace_bom`

**Tests cited** `TestBOMUpdateTool.test_enqueue_replace_bom_respects_company_user_permission`, `TestBOMUpdateTool.test_enqueue_replace_bom_refuses_when_an_ancestor_bom_is_outside_company_permission`, `TestBOMUpdateTool.test_enqueue_replace_bom_refuses_forbidden_missing_and_malformed_names`

---

<a id="e-mfg-bom-plan-409"></a>

### E-MFG-BOM-PLAN-409 · Requesting a BOM cost update by hand

`integration` · trigger `api:erpnext.manufacturing.doctype.bom_update_tool.bom_update_tool.enqueue_update_cost` · applies to BOM Update Tool, BOM Update Log · confidence high

A request with no arguments creates and submits a BOM Update Log of type `Update Cost` and returns it. It is behind the button of the BOM Update Tool that updates the latest price in all BOMs. The function makes no permission check of its own.

**Open questions**

- Access control rests on the framework's permission checks when the log is inserted and submitted; the function itself has none.

**Evidence** [bom_update_tool.py L71–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.py#L71-L75) `enqueue_update_cost`

**Tests cited** `TestBOMUpdateLog.test_update_cost_without_leaf_boms_completes`

---

<a id="e-mfg-bom-plan-410"></a>

### E-MFG-BOM-PLAN-410 · Daily automatic update of BOM costs

`automation` · trigger `scheduler:daily_maintenance` · applies to BOM Update Log, BOM · confidence high

Once a day, if the Manufacturing Settings switch `update_bom_costs_automatically` is on, the system reads the newest (by `creation`) cost-update log that is `Queued` or `In Progress`. A new `Update Cost` log is created and submitted when there is no such log, or when `is_older_log` says the newest one is old. Otherwise nothing happens.

**Settings**

- Manufacturing Settings `update_bom_costs_automatically` (default off) turns the daily run on.

**Edge cases**

- The creation of the new log still passes the in-progress validation, which can refuse it if the unfinished log it finds was modified today.

**Evidence** [bom_update_tool.py L78–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.py#L78-L90) `auto_update_latest_price_in_all_boms`; [hooks.py L569–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L596) `<module>`; [manufacturing_settings.json L122–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L122-L128) `<module>`

---

<a id="e-mfg-bom-plan-411"></a>

### E-MFG-BOM-PLAN-411 · Age at which an unfinished cost update is ignored

`calculation` · trigger `called-by:auto_update_latest_price_in_all_boms` · applies to BOM Update Log · confidence high

An unfinished cost-update log counts as old when the difference in days between now and its `creation` is greater than 10.

**Evidence** [bom_update_tool.py L93–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.py#L93-L95) `is_older_log`

---

<a id="e-mfg-bom-plan-412"></a>

### E-MFG-BOM-PLAN-412 · Creating a BOM Update Log

`integration` · trigger `called-by:enqueue_replace_bom, enqueue_update_cost, auto_update_latest_price_in_all_boms` · applies to BOM Update Log · confidence high

A BOM Update Log is built with `current_bom`, `new_bom` (both empty when no BOM pair is passed) and `update_type`, which defaults to `Replace BOM`, and is submitted at once. Submitting runs the validations and queues the job.

**Evidence** [bom_update_tool.py L98–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.py#L98-L114) `create_bom_update_log`

---

<a id="e-mfg-bom-plan-413"></a>

### E-MFG-BOM-PLAN-413 · Building the actual demand of a Master Production Schedule

`calculation` · trigger `api:MasterProductionSchedule.get_actual_demand` · applies to Master Production Schedule · confidence high

Getting actual demand first empties the `items` table of the schedule, then reads the demand (`get_demand_data`, the sources are described in [E-MFG-BOM-PLAN-425](/kb/rules/e-mfg-bom-plan-4/#e-mfg-bom-plan-425)) and groups it ([E-MFG-BOM-PLAN-432](/kb/rules/e-mfg-bom-plan-4/#e-mfg-bom-plan-432)). When the grouped result is empty, the call returns an empty list and saves nothing. Otherwise item details and lead times are added, the rows are appended to `items` ([E-MFG-BOM-PLAN-433](/kb/rules/e-mfg-bom-plan-4/#e-mfg-bom-plan-433)), and a schedule that already exists is saved, which runs its validations. A new schedule is only filled in memory and returns no value. The rows are rebuilt from the open documents alone: earlier rows, including any `planned_qty`, warehouse or BOM the user changed, are discarded, `planned_qty` is set back to the demanded quantity, and no forecast quantity is added. Because a saved schedule is saved again, a validation failure ([E-MFG-BOM-PLAN-414](/kb/rules/e-mfg-bom-plan-4/#e-mfg-bom-plan-414)) refuses the fetch.

**Conditions**

- Run from the Get Actual Demand button, or when a schedule is created from a Sales Forecast, where the new unsaved document is filled in memory.

**Edge cases**

- With no demand the stored rows are not removed, because nothing is saved.

**Evidence** [master_production_schedule.py L53–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L53-L68) `MasterProductionSchedule.get_actual_demand`; [sales_forecast.py L167–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L167-L170) `create_mps`; [master_production_schedule.py L395–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L395-L402) `MasterProductionSchedule.add_mps_data`; [master_production_schedule.py L224–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L224-L228) `MasterProductionSchedule.get_demand_data`

**Tests cited** `TestMasterProductionSchedule.test_actual_demand_is_pending_qty_of_selected_items`

---

<a id="e-mfg-bom-plan-414"></a>

### E-MFG-BOM-PLAN-414 · Master Production Schedule validation sequence

`validation` · trigger `validate` · applies to Master Production Schedule · confidence high

On every save the schedule first derives its `to_date`, then checks that the company matches the linked Sales Forecast, then that the forecast is not already used by another schedule, then the item rows.

**Evidence** [master_production_schedule.py L70–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L70-L74) `MasterProductionSchedule.validate`

---

<a id="e-mfg-bom-plan-415"></a>

### E-MFG-BOM-PLAN-415 · Schedule rows: unit of measure and BOM checks

`validation` · trigger `validate` · applies to Master Production Schedule · confidence high

For each distinct pair of item and unit (`uom`) in the rows, a conversion factor to the stock unit must exist. For each distinct pair of item and `bom_no`, the BOM must pass the production BOM check: it is active, it is submitted, and its item is the row item or the row item's template, compared without regard to letter case.

**Refused when**

- A stock item has no conversion factor for the row's unit, on the item, its template or between the units: the user is told the factor is missing.
- The row BOM is not active: the user is told it must be active.
- The row BOM is not submitted (not enforced under tests): the user is told it must be submitted.
- The BOM belongs to neither the item nor its template: the user is told so.

**Edge cases**

- Rows without item or unit skip the unit check; rows without BOM skip the BOM check. A unit equal to the stock unit has factor 1. A non-stock item without a factor is not refused.

**Evidence** [master_production_schedule.py L76–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L76-L81) `MasterProductionSchedule.validate_items`; [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`; [bom.py L1971–1975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1971-L1975) `validate_production_bom`; [bom.py L1978–1985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1978-L1985) `get_usable_bom`; [bom.py L1988–1992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1988-L1992) `_bom_produces_item`

**Tests cited** `TestMasterProductionSchedule.test_row_uom_needs_a_conversion_factor`, `TestMasterProductionSchedule.test_row_bom_must_belong_to_the_item`, `TestMasterProductionSchedule.test_row_bom_must_make_the_item`

---

<a id="e-mfg-bom-plan-416"></a>

### E-MFG-BOM-PLAN-416 · A Sales Forecast feeds only one Master Production Schedule

`validation` · trigger `validate` · applies to Master Production Schedule, Sales Forecast · confidence high

When `sales_forecast` is set, the system locks that Sales Forecast record and refuses the save if any other Master Production Schedule, whatever its state, already links the same forecast.

**Refused when**

- Another schedule already uses the forecast: the user is told which one.

**Porting notes**

- The row lock on the forecast serialises concurrent saves so that two schedules cannot be created for one forecast.

**Evidence** [master_production_schedule.py L83–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L83-L97) `MasterProductionSchedule.validate_sales_forecast_not_used`

---

<a id="e-mfg-bom-plan-417"></a>

### E-MFG-BOM-PLAN-417 · Schedule company must match the Sales Forecast company

`validation` · trigger `validate` · applies to Master Production Schedule, Sales Forecast · confidence high

When `sales_forecast` is set, the company of that forecast must equal the schedule's `company`.

**Refused when**

- The two companies differ: the user is told both companies, the forecast and the schedule.

**Evidence** [master_production_schedule.py L99–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L99-L112) `MasterProductionSchedule.validate_company`

---

<a id="e-mfg-bom-plan-418"></a>

### E-MFG-BOM-PLAN-418 · Derivation of the schedule To Date

`defaulting` · trigger `validate, called-by:create_mps` · applies to Master Production Schedule · confidence high

The candidate dates are every `delivery_date` of the item rows, plus the current `to_date` if set, or otherwise the period end dates of the linked forecast. If there is at least one candidate, `to_date` becomes the latest of them. The date therefore only moves later: a user value earlier than a row date is replaced, and forecast dates are consulted only while `to_date` is empty.

**Edge cases**

- With no dates at all `to_date` stays empty.

**Evidence** [master_production_schedule.py L114–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L114-L122) `MasterProductionSchedule.set_to_date`; [sales_forecast.py L164–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L164-L169) `create_mps`

**Tests cited** `TestMasterProductionSchedule.test_to_date_is_kept_on_save`, `TestMasterProductionSchedule.test_to_date_covers_every_row`

---

<a id="e-mfg-bom-plan-419"></a>

### E-MFG-BOM-PLAN-419 · Forecast period end dates used for To Date

`calculation` · trigger `called-by:set_to_date` · applies to Master Production Schedule, Sales Forecast · confidence high

Without a `sales_forecast` there are no forecast dates. Otherwise the system reads the `delivery_date` of the forecast's item rows, limited to the items in `select_items` when that list is filled, and the forecast `frequency`. For each row the end date is the day before the next period starts: one month after the row date for `Monthly`, otherwise 7 days after it, minus 1 day.

**Evidence** [master_production_schedule.py L124–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L124-L136) `MasterProductionSchedule.get_sales_forecast_data`; [sales_forecast.py L150–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L150-L156) `get_forecast_period`

---

<a id="e-mfg-bom-plan-420"></a>

### E-MFG-BOM-PLAN-420 · Adding item master data and lead time to demand lines

`defaulting` · trigger `called-by:get_actual_demand` · applies to Master Production Schedule · confidence high

For the grouped demand lines the system reads the item details of their items, loads the lead-time data for those items and all components below their default BOMs, and then, for every line whose item was found, copies the item code, default BOM and item name onto the line and sets `cumulative_lead_time`. The lead time is computed for the quantity of that one line (one item, delivery date and warehouse), not for the item's total demand, so two lines of one item are each timed on their own quantity.

**Edge cases**

- A line whose item is not found keeps a lead time of zero and no BOM.

**Evidence** [master_production_schedule.py L138–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L138-L150) `MasterProductionSchedule.update_item_details`

---

<a id="e-mfg-bom-plan-421"></a>

### E-MFG-BOM-PLAN-421 · Item data used by the schedule

`data-model` · trigger `called-by:update_item_details` · applies to Item · confidence high

For the demanded items the system reads the item code, the item's `default_bom` (used as the row BOM) and the item name. No filter on disabled state or BOM state is applied.

**Evidence** [master_production_schedule.py L152–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L152-L165) `MasterProductionSchedule.get_item_details`

---

<a id="e-mfg-bom-plan-422"></a>

### E-MFG-BOM-PLAN-422 · Loading lead-time data over the whole BOM tree

`calculation` · trigger `called-by:update_item_details` · applies to Item Lead Time, BOM · confidence high

Starting from each demanded item and its default BOM, the system walks the component tree: every item met is collected and every BOM is expanded only once. It then reads for all collected items their `Item Lead Time` records with `capacity_per_day`, `manufacturing_time_in_mins`, `no_of_shift`, `shift_time_in_hours`, `no_of_workstations`, `purchase_time` and `buffer_time`.

**Edge cases**

- Items without such a record simply have no lead-time data.

**Evidence** [master_production_schedule.py L167–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L167-L193) `MasterProductionSchedule.load_lead_times`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-423"></a>

### E-MFG-BOM-PLAN-423 · BOM components and quantity per unit for lead times

`calculation` · trigger `called-by:load_lead_times, get_cumulative_lead_time` · applies to BOM, BOM Item · confidence high

The components of a BOM are its component rows, read only when the BOM is submitted (`docstatus` 1); each gives the item, its own `bom_no` and a quantity per unit equal to the row `stock_qty` divided by the BOM `quantity`. The result is cached for the duration of the run. A BOM that is inactive but submitted still counts.

**Evidence** [master_production_schedule.py L195–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L195-L211) `MasterProductionSchedule.get_bom_materials`

---

<a id="e-mfg-bom-plan-424"></a>

### E-MFG-BOM-PLAN-424 · Cumulative lead time along the longest BOM path

`calculation` · trigger `called-by:update_item_details` · applies to Master Production Schedule, BOM · confidence high

The cumulative lead time of an item is its own lead time for the quantity (treated as manufactured when it has a BOM). Without a BOM that is the result. With a BOM, the longest cumulative lead time among the components is added, each component evaluated for the parent quantity times its quantity per unit. Components are assumed to run in parallel, so only the maximum counts.

**Edge cases**

- A default BOM that is not submitted yields no components but the item is still timed as manufactured, not as purchased.

**Porting notes**

- The recursion has no cycle guard and depends on BOM trees being free of recursion.

**Formula**

cumulative(item, qty) = own(item, qty) + max over components of cumulative(component, qty * qty_per_unit); 0 when there are no components

**Evidence** [master_production_schedule.py L213–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L213-L222) `MasterProductionSchedule.get_cumulative_lead_time`

**Tests cited** `TestMasterProductionSchedule.test_cumulative_lead_time_follows_the_longest_path`

---

<a id="e-mfg-bom-plan-425"></a>

### E-MFG-BOM-PLAN-425 · Demand sources of the schedule

`calculation` · trigger `called-by:get_actual_demand` · applies to Master Production Schedule · confidence high

The demand of a schedule is the list of Sales Order demand lines followed by the list of Material Request demand lines; the two are not netted against each other. Neither source is restricted by the schedule's `parent_warehouse`, and no test is made that an item is manufactured or has a BOM.

**Evidence** [master_production_schedule.py L224–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L224-L228) `MasterProductionSchedule.get_demand_data`; [master_production_schedule.py L251–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L251-L257) `MasterProductionSchedule.get_material_requests_data`; [master_production_schedule.py L301–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L301-L306) `MasterProductionSchedule.get_items_from_sales_orders`; [master_production_schedule.py L401–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L401-L401) `MasterProductionSchedule.add_mps_data`

---

<a id="e-mfg-bom-plan-426"></a>

### E-MFG-BOM-PLAN-426 · Demand from the listed Material Requests

`calculation` · trigger `called-by:get_demand_data` · applies to Master Production Schedule, Material Request · confidence high

Material Request demand is taken only from the requests listed in the schedule's `material_requests`; with none listed there is no such demand. A request line counts when its request is submitted, belongs to the schedule company, is not `Stopped`, and `stock_qty` minus `ordered_qty` (zero when empty) is above zero; that difference is the quantity and the line `schedule_date` is the demand date. The date must be on or after `from_date` and on or before `to_date`, whichever are set, and the item must be among the selected items if any. Lines are ordered by `schedule_date`.

**Edge cases**

- The request type is not restricted here.

**Formula**

qty = stock_qty - ordered_qty (stock units)

**Evidence** [master_production_schedule.py L230–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L230-L267) `MasterProductionSchedule.get_material_requests_data`

---

<a id="e-mfg-bom-plan-427"></a>

### E-MFG-BOM-PLAN-427 · Restricting demand to the selected items

`calculation` · trigger `called-by:get_material_requests_data, get_items_from_sales_orders, get_sales_order_schedules` · applies to Master Production Schedule · confidence high

When the schedule has selected items, a demand query is limited to those item codes; otherwise it is left unrestricted.

**Evidence** [master_production_schedule.py L269–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L269-L273) `MasterProductionSchedule.filter_selected_items`

---

<a id="e-mfg-bom-plan-428"></a>

### E-MFG-BOM-PLAN-428 · Combining delivery schedules with plain Sales Order lines

`calculation` · trigger `called-by:get_demand_data` · applies to Master Production Schedule, Sales Order · confidence high

For Sales Order demand the system first reads the delivery schedule entries. Any Sales Order line that has at least one schedule entry is represented only by its schedule entries, even if none survives. The delivered quantity is deducted from the entries first and only then are entries outside the schedule's date range removed. Lines without schedule entries are taken from the Sales Order lines themselves.

**Evidence** [master_production_schedule.py L275–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L275-L282) `MasterProductionSchedule.get_sales_orders_data`

**Tests cited** `TestMasterProductionSchedule.test_delivery_schedules_leave_out_delivered_and_closed_orders`, `TestMasterProductionSchedule.test_later_schedule_of_a_partly_delivered_order_stays_out_of_the_window`

---

<a id="e-mfg-bom-plan-429"></a>

### E-MFG-BOM-PLAN-429 · Demand from Sales Order lines without delivery schedules

`calculation` · trigger `called-by:get_sales_orders_data` · applies to Master Production Schedule, Sales Order · confidence high

A Sales Order line gives demand when its order is submitted, belongs to the schedule company, is neither `Closed` nor `Completed`, and `(qty - delivered_qty) * conversion_factor` is above zero; that product is the quantity in stock units and the line `delivery_date` is the demand date. The date is limited by `from_date` and `to_date` when set. If the schedule lists Sales Orders, only those are read, and a list whose rows name no order yields nothing; if the list is empty, all open orders of the company are used. Lines already covered by schedule entries are excluded, the selected-items restriction applies, and lines are ordered by `delivery_date`.

**Edge cases**

- This differs from Material Requests, where an empty list means no demand.
- Orders on hold are not excluded.

**Formula**

qty = (qty - delivered_qty) * conversion_factor

**Evidence** [master_production_schedule.py L284–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L284-L326) `MasterProductionSchedule.get_items_from_sales_orders`

**Tests cited** `TestMasterProductionSchedule.test_actual_demand_is_pending_qty_of_selected_items`

---

<a id="e-mfg-bom-plan-430"></a>

### E-MFG-BOM-PLAN-430 · Reading Sales Order delivery schedule entries

`calculation` · trigger `called-by:get_sales_orders_data` · applies to Master Production Schedule, Delivery Schedule Item, Sales Order · confidence high

Delivery schedule entries are read for orders that are submitted, of the schedule company and neither `Closed` nor `Completed`, optionally limited to the listed orders and to the selected items. Each entry carries its `stock_qty` as quantity, and the delivered quantity of its order line converted to stock units. Entries are ordered by order line and then by delivery date. No date or pending-quantity filter is applied in this query.

**Edge cases**

- If Sales Orders are listed but no row names one, the restriction is handed to the query as an empty list and, unlike the plain order lines, there is no early exit. The order field is mandatory on such a row, so this should not arise from a saved schedule.

**Open questions**

- What the query builder makes of a filter on an empty list was not established from the code.

**Evidence** [master_production_schedule.py L328–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L328-L361) `MasterProductionSchedule.get_sales_order_schedules`; [master_production_schedule.py L357–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L357-L359) `MasterProductionSchedule.get_sales_order_schedules`; [production_plan_sales_order.json L18–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sales_order/production_plan_sales_order.json#L18-L26) `<module>`

---

<a id="e-mfg-bom-plan-431"></a>

### E-MFG-BOM-PLAN-431 · Demand date window of the schedule

`calculation` · trigger `called-by:get_sales_orders_data` · applies to Master Production Schedule · confidence high

A date is inside the schedule window when it is not before `from_date` and not after `to_date`; each bound applies only when set, and both ends are inclusive.

**Edge cases**

- A delivery schedule entry without a delivery date is compared as if it were dated today, because the date conversion returns the current date for a missing value.

**Evidence** [master_production_schedule.py L363–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L363-L366) `MasterProductionSchedule.is_in_date_range`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

---

<a id="e-mfg-bom-plan-432"></a>

### E-MFG-BOM-PLAN-432 · Grouping demand by item, date and warehouse

`calculation` · trigger `called-by:get_actual_demand` · applies to Master Production Schedule · confidence high

Demand lines are merged by the combination of item, delivery date and warehouse. A new group takes the stock unit of its first line, starts with quantity and lead time zero and an order release date equal to the delivery date; the quantities of all its lines are added without rounding.

**Evidence** [master_production_schedule.py L368–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L368-L390) `MasterProductionSchedule.get_item_wise_mps_data`

---

<a id="e-mfg-bom-plan-433"></a>

### E-MFG-BOM-PLAN-433 · Writing schedule rows: release date, quantity and warehouse

`calculation` · trigger `called-by:get_actual_demand` · applies to Master Production Schedule · confidence high

Groups are sorted by delivery date, with a missing date treated as empty text. For each, `cumulative_lead_time` is rounded up to whole days, `order_release_date` is the delivery date minus that number of calendar days, `planned_qty` is the grouped quantity, `uom` is the stock unit, and an empty `warehouse` takes the schedule's `parent_warehouse`. The row is appended to `items`.

**Edge cases**

- Release dates may lie in the past; no adjustment is made.
- A mix of dated and undated lines would make the sort compare a date with text.
- The default warehouse is applied after grouping, so a line with no warehouse and a line already naming the parent warehouse stay as two rows with the same warehouse.
- Saving the schedule does not recompute `order_release_date` or the lead time, so a later manual change of a row date leaves the release date as it was.

**Formula**

order_release_date = delivery_date - ceil(cumulative_lead_time) days; planned_qty = qty

**Evidence** [master_production_schedule.py L392–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L392-L402) `MasterProductionSchedule.add_mps_data`; [master_production_schedule.py L70–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L70-L74) `MasterProductionSchedule.validate`

**Tests cited** `TestMasterProductionSchedule.test_demand_rows_keep_their_warehouse`

---

<a id="e-mfg-bom-plan-434"></a>

### E-MFG-BOM-PLAN-434 · Distinct item codes of a demand list

`data-model` · trigger `called-by:none found` · applies to Master Production Schedule · confidence high

A helper returns the item codes of a list of demand lines without repetition, in order of first appearance. No caller of it was found in the application.

**Evidence** [master_production_schedule.py L404–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L404-L410) `MasterProductionSchedule.get_distinct_items`

---

<a id="e-mfg-bom-plan-435"></a>

### E-MFG-BOM-PLAN-435 · Fetching Material Requests into the schedule

`integration` · trigger `api:run_doc_method Master Production Schedule.fetch_materials_requests` · applies to Master Production Schedule, Material Request · confidence high

The action clears `material_requests`, queries matching requests with the dialog filters, shows a notice when none is found, adds one row per request with its name and `transaction_date`, and saves the schedule if it already exists. The cleared table is saved even when nothing matched.

**Evidence** [master_production_schedule.py L412–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L412-L435) `MasterProductionSchedule.fetch_materials_requests`

**Tests cited** `TestMasterProductionSchedule.test_fetch_buttons_clear_saved_rows_when_nothing_matches`

---

<a id="e-mfg-bom-plan-436"></a>

### E-MFG-BOM-PLAN-436 · Which Material Requests the schedule can fetch

`calculation` · trigger `called-by:fetch_materials_requests` · applies to Material Request, Master Production Schedule · confidence high

Fetched requests are submitted, not `Closed` or `Completed`, and belong to the schedule company, ordered by `schedule_date`. Optional dialog filters are the request type and a `transaction_date` range (`from_date`, `to_date`). In addition the request's `schedule_date` must lie within the schedule's own `from_date` and `to_date` when set.

**Edge cases**

- `Stopped` requests are fetched here, although they give no demand later.

**Evidence** [master_production_schedule.py L437–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L437-L466) `MasterProductionSchedule.get_material_requests`

**Tests cited** `TestMasterProductionSchedule.test_fetch_material_requests_is_limited_to_company`

---

<a id="e-mfg-bom-plan-437"></a>

### E-MFG-BOM-PLAN-437 · Fetching Sales Orders into the schedule

`integration` · trigger `api:run_doc_method Master Production Schedule.fetch_sales_orders` · applies to Master Production Schedule, Sales Order · confidence high

The action clears `sales_orders`, adds one row for each matching order with its order date, delivery date, customer, status and grand total, and saves the schedule if it already exists, so an empty result also removes earlier rows.

**Evidence** [master_production_schedule.py L468–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L468-L488) `MasterProductionSchedule.fetch_sales_orders`

**Tests cited** `TestMasterProductionSchedule.test_fetch_buttons_clear_saved_rows_when_nothing_matches`

---

<a id="e-mfg-bom-plan-438"></a>

### E-MFG-BOM-PLAN-438 · Which Sales Orders the schedule can fetch

`calculation` · trigger `called-by:fetch_sales_orders` · applies to Sales Order, Master Production Schedule · confidence high

Fetched orders are submitted, not `Closed` or `Completed`, of the schedule company, listed once each and ordered by `delivery_date`. Optional filters are `customer`, an order date range (`from_date`, `to_date` against `transaction_date`) and a delivery date range (`delivery_from_date`, `delivery_to_date`). With selected items, only orders containing one of them are returned. Pending quantity is not tested.

**Evidence** [master_production_schedule.py L490–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L490-L529) `MasterProductionSchedule.get_sales_orders`

**Tests cited** `TestMasterProductionSchedule.test_fetch_sales_orders_is_limited_to_company`, `TestMasterProductionSchedule.test_get_sales_orders_lists_an_order_once`

---

<a id="e-mfg-bom-plan-439"></a>

### E-MFG-BOM-PLAN-439 · Selected items of a schedule

`data-model` · trigger `called-by:filter_selected_items, get_sales_orders` · applies to Master Production Schedule · confidence high

The selected items are the item codes of the `select_items` rows that have one. With no rows there is no selection, which callers treat as all items.

**Evidence** [master_production_schedule.py L531–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L531-L535) `MasterProductionSchedule.get_items_for_mps`

---

<a id="e-mfg-bom-plan-440"></a>

### E-MFG-BOM-PLAN-440 · Sales Forecast status follows its schedule on save

`state` · trigger `on_update` · applies to Master Production Schedule, Sales Forecast · confidence high

After a schedule is saved, if its forecast link changed, the status of the previously linked forecast is recomputed, and then that of the currently linked one. Recomputing applies only to a submitted forecast: `status` is `MPS Generated` if any Master Production Schedule links it, otherwise `Planned`.

**Evidence** [master_production_schedule.py L537–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L537-L542) `MasterProductionSchedule.on_update`; [sales_forecast.py L200–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L200-L209) `update_sales_forecast_status`

---

<a id="e-mfg-bom-plan-441"></a>

### E-MFG-BOM-PLAN-441 · Deleting a schedule releases the Sales Forecast

`state` · trigger `after_delete` · applies to Master Production Schedule, Sales Forecast · confidence high

After a schedule is deleted, the status of its linked forecast is recomputed; for a submitted forecast with no remaining schedule it returns to `Planned`.

**Evidence** [master_production_schedule.py L544–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L544-L545) `MasterProductionSchedule.after_delete`; [sales_forecast.py L200–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L200-L209) `update_sales_forecast_status`

---

<a id="e-mfg-bom-plan-442"></a>

### E-MFG-BOM-PLAN-442 · Own lead time of one item

`calculation` · trigger `called-by:get_cumulative_lead_time` · applies to Item Lead Time · confidence high

Without a lead-time record an item's own lead time is zero. A manufactured item (one with a BOM) takes the days needed to make the quantity, using the record's own shift count; a purchased item takes `purchase_time`. In both cases `buffer_time` is added. Missing values count as zero.

**Formula**

own = (manufactured ? days_needed(qty) : purchase_time) + buffer_time

**Evidence** [master_production_schedule.py L548–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L548-L557) `get_own_lead_time`

**Tests cited** `TestMasterProductionSchedule.test_lead_time_is_not_int_truncated`

---

<a id="e-mfg-bom-plan-443"></a>

### E-MFG-BOM-PLAN-443 · Days needed to manufacture a quantity

`calculation` · trigger `called-by:get_own_lead_time` · applies to Item Lead Time · confidence high

If the lead-time record has a daily capacity, the days needed are the quantity divided by it. Otherwise, if it has a time per unit (`manufacturing_time_in_mins`, taken as a whole number), the days are that time times the quantity divided by the product of the working minutes per day and the number of workstations (`no_of_workstations`, 1 when unset or zero). Otherwise the result is zero. The result is a fraction and is not rounded here.

**Formula**

days = quantity / capacity; else time * quantity / (minutes in a day * workstations)

**Evidence** [master_production_schedule.py L560–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L560-L571) `get_days_needed`

---

<a id="e-mfg-bom-plan-444"></a>

### E-MFG-BOM-PLAN-444 · Working minutes per day of a workstation

`calculation` · trigger `called-by:get_days_needed` · applies to Item Lead Time · confidence high

Working minutes per day are the shift count times the hours per shift times 60. The shift count is the count passed by the caller, else `no_of_shift`, else 1. The hours per shift are `shift_time_in_hours` cut to a whole number, or 8 when that is unset or zero.

**Formula**

minutes = shifts * hours per shift * 60

**Evidence** [master_production_schedule.py L574–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L574-L577) `get_daily_working_mins`

---

<a id="e-mfg-bom-plan-445"></a>

### E-MFG-BOM-PLAN-445 · Daily capacity, rescaled to a requested shift count

`calculation` · trigger `called-by:get_days_needed` · applies to Item Lead Time · confidence high

The daily capacity is `capacity_per_day`. When a different shift count is requested and the capacity is non-zero, it is multiplied by that count and divided by the record's `no_of_shift` (1 when unset). The only caller in the schedule asks for zero shifts, so the stored capacity is used as it is and the rescaling does not take effect there.

**Formula**

capacity = capacity_per_day * shifts / no_of_shift

**Evidence** [master_production_schedule.py L580–585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L580-L585) `get_daily_capacity`; [master_production_schedule.py L552–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L552-L553) `get_own_lead_time`

---

<a id="e-mfg-bom-plan-446"></a>

### E-MFG-BOM-PLAN-446 · Reading schedule header details for the planning report

`permission` · trigger `api:erpnext.manufacturing.doctype.master_production_schedule.master_production_schedule.get_mps_details; client` · applies to Master Production Schedule, Material Requirements Planning Report · confidence high

The call requires read permission on the named schedule and returns its name, `from_date`, `to_date`, `company` and `posting_date`. When a schedule is chosen in the filters of the Material Requirements Planning report, the form calls it and copies only `from_date` and `to_date` into the report filters; the company and the other filters are not changed.

**Refused when**

- No read permission on the schedule: a permission error is raised.

**Evidence** [master_production_schedule.py L588–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L588-L596) `get_mps_details`; [material_requirements_planning_report.js L55–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.js#L55-L71) `<module>`

**Tests cited** `TestMasterProductionSchedule.test_mps_details_need_read_permission`

---

<a id="e-mfg-bom-plan-447"></a>

### E-MFG-BOM-PLAN-447 · Deducting delivered quantity from delivery schedule entries

`calculation` · trigger `called-by:get_sales_orders_data` · applies to Delivery Schedule Item, Sales Order · confidence high

For each Sales Order line, its delivered quantity (stock units) is consumed against the line's schedule entries in the order given, earliest date first. Each entry is reduced by what is still uncovered of the delivered quantity, and only entries with a remaining quantity above zero are kept.

**Formula**

covered = min(delivered still unused, qty); qty = qty - covered

**Evidence** [master_production_schedule.py L599–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L599-L609) `deduct_delivered_qty`; [master_production_schedule.py L353–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L353-L355) `MasterProductionSchedule.get_sales_order_schedules`

---

<a id="e-mfg-bom-plan-448"></a>

### E-MFG-BOM-PLAN-448 · Data sent to the form when a Production Plan is opened

`defaulting` · trigger `onload` · applies to Production Plan · confidence high

When a plan is loaded, the Stock Settings value `enable_stock_reservation` is sent with it. For a submitted plan, the quantity still to be ordered on Work Orders is also computed and sent, for every finished-good row and for the sub-assembly rows made `In House` only; other sub-assembly rows get no entry (the computation is stated in [E-MFG-BOM-PLAN-630](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-630)).

**Settings**

- Stock Settings `enable_stock_reservation` controls whether the form shows the reserve-stock option.

**Evidence** [production_plan.py L131–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L131-L141) `ProductionPlan.onload`; [work_order_quantities.py L119–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L119-L142) `ProductionPlanWorkOrderQuantities.get_pending_quantities`

---

<a id="e-mfg-bom-plan-449"></a>

### E-MFG-BOM-PLAN-449 · Discarding a draft Production Plan

`state` · trigger `on_discard` · applies to Production Plan · confidence high

Discarding a draft plan writes `Cancelled` directly into its `status`.

**Evidence** [production_plan.py L143–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L143-L144) `ProductionPlan.on_discard`

---

<a id="e-mfg-bom-plan-450"></a>

### E-MFG-BOM-PLAN-450 · Production Plan validation sequence

`validation` · trigger `validate` · applies to Production Plan · confidence high

On every save, including submission, the plan is processed in this order: pending quantities of draft rows, process loss percentages, total planned quantity, status, relinking of temporary row names, whole-number check of `planned_qty` against `stock_uom`, row checks, Sales Order availability, clearing of source warehouses, raw-material group warehouse check, warehouse company check, switching off stock reservation when it is disabled, and automatic reservation for new plans.

**Conditions**

- `set_status` inside this sequence requires write permission on the plan.

**Porting notes**

- The order matters: statuses and totals are computed before the row checks, and disabling reservation runs before the automatic default.

**Evidence** [production_plan.py L146–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L146-L159) `ProductionPlan.validate`

---

<a id="e-mfg-bom-plan-451"></a>

### E-MFG-BOM-PLAN-451 · Plan units must be enabled and whole-number quantities whole

`validation` · trigger `validate` · applies to Production Plan · confidence high

During validation the units in `stock_uom` of all child rows are first checked: any disabled unit refuses the save. Then, for every child row whose `stock_uom` is a unit marked as whole-number, `planned_qty` must be a whole number after rounding to the field precision. Empty or zero values are not tested.

**Refused when**

- A unit used on a plan row is disabled: the user is told which units.
- A planned quantity has a fraction in a whole-number unit: the user is told the row, quantity and unit.

**Evidence** [production_plan.py L152–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L152-L152) `ProductionPlan.validate`; [transaction_base.py L781–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L781-L795) `validate_uom_is_integer`; [transaction_base.py L825–834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L834) `validate_qty_is_integer`; [uom.py L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L11-L17) `validate_uoms_are_enabled`; [transaction_base.py L770–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L770-L778) `get_whole_number_uoms`

---

<a id="e-mfg-bom-plan-453"></a>

### E-MFG-BOM-PLAN-453 · All plan warehouses must belong to the plan company

`validation` · trigger `validate` · applies to Production Plan · confidence high

The system collects `for_warehouse`, `sub_assembly_warehouse`, the `warehouse` of each `po_items` row, the `fg_warehouse` of each sub-assembly row, and the `warehouse` and `from_warehouse` of each `mr_items` row. Each filled warehouse that has a company must belong to the plan's `company`.

**Refused when**

- A warehouse belongs to another company: the user is told the warehouse and company.

**Edge cases**

- A warehouse with no company recorded passes.

**Evidence** [production_plan.py L161–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L161-L170) `ProductionPlan.validate_warehouse_belongs_to_company`; [utils.py L644–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L650) `validate_warehouse_company`

**Tests cited** `TestProductionPlan.test_for_warehouse_of_another_company_is_rejected`, `TestProductionPlan.test_row_warehouse_of_another_company_is_rejected`

---

<a id="e-mfg-bom-plan-454"></a>

### E-MFG-BOM-PLAN-454 · Raw Material Group Warehouse and For Warehouse hierarchy

`validation` · trigger `validate` · applies to Production Plan · confidence high

When `raw_material_group_warehouse` is set, it must be a group warehouse of the plan company. If `for_warehouse` is also set, it must be a non-group warehouse lying inside that group in the warehouse tree (its `lft` above the group's and its `rgt` below it).

**Refused when**

- The chosen group warehouse is not a group of this company: the user is told so.
- `for_warehouse` is not a non-group warehouse under that group: the user is told so.

**Evidence** [production_plan.py L172–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L172-L197) `ProductionPlan.validate_raw_material_group_warehouse`

**Tests cited** `TestProductionPlan.test_for_warehouse_must_be_child_of_group`, `TestProductionPlan.test_group_warehouse_itself_or_of_another_company_is_rejected`

---

<a id="e-mfg-bom-plan-456"></a>

### E-MFG-BOM-PLAN-456 · Source warehouse kept only on transfer rows

`defaulting` · trigger `validate` · applies to Production Plan · confidence high

In every `mr_items` row whose `material_request_type` is not `Material Transfer`, a filled `from_warehouse` is emptied.

**Evidence** [production_plan.py L203–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L203-L206) `ProductionPlan.validate_material_request_type`

---

<a id="e-mfg-bom-plan-457"></a>

### E-MFG-BOM-PLAN-457 · Listed Sales Orders must still have something to produce

`validation` · trigger `validate, api:run_doc_method Production Plan.validate_sales_orders` · applies to Production Plan, Sales Order · confidence high

The system checks either the one Sales Order passed in (used by the form when an order is picked in the table) or all orders in `sales_orders`. It asks `sales_order_query`, restricted to the plan company and those orders, which of them still have a producible line. If there is none at all, or any listed order is missing from the result, the operation is refused.

**Refused when**

- No listed order has items available: the user is told none are available in the order or orders.
- A particular listed order has no items available: the user is told which one.

**Edge cases**

- With no listed orders nothing is refused.

**Evidence** [production_plan.py L208–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L208-L235) `ProductionPlan.validate_sales_orders`

**Tests cited** `TestProductionPlan.test_donot_allow_to_make_multiple_pp_against_same_so`

---

<a id="e-mfg-bom-plan-458"></a>

### E-MFG-BOM-PLAN-458 · Which Sales Orders the plan picker and order check accept

`calculation` · trigger `api:erpnext.manufacturing.doctype.production_plan.production_plan.sales_order_query, client, called-by:ProductionPlan.validate_sales_orders` · applies to Sales Order, Production Plan · confidence high

The query returns the distinct names of Sales Orders that have a submitted line whose `stock_qty`, less its counted reserved quantity (reservations other than the line's own Work Order output), is greater than `production_plan_qty`, and whose `delivered_qty` is below `qty`. It can be limited by company, a list of orders, one item and a text contained in the order name, it applies the user's Sales Order record restrictions, and it can be paged. The form's picker passes the plan company and `item_code`. No order status is filtered and no BOM test is made, so closed or stopped orders and orders with nothing manufacturable can be offered.

**Refused when**

- The user lacks Production Plan permission: a permission error is raised.

**Evidence** [production_plan.py L3203–3247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3203-L3247) `sales_order_query`; [production_plan.py L1516–1518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1516-L1518) `_reserved_qty_from_stock`; [production_plan.js L31–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L31-L40) `<module>`

**Tests cited** `TestProductionPlan.test_sales_order_query_follows_company_user_permission`

---

<a id="e-mfg-bom-plan-459"></a>

### E-MFG-BOM-PLAN-459 · Pending quantity of draft assembly rows

`defaulting` · trigger `validate` · applies to Production Plan · confidence high

While the plan is a draft, every `po_items` row that lacks a `sales_order` or lacks a `material_request` gets `pending_qty` equal to `planned_qty`. Since a row normally carries at most one of the two, this applies to practically every row, fetched ones included. During submission and afterwards nothing is changed.

**Open questions**

- The function's description speaks of rows from neither source, but the condition as written is an or, not an and.

**Evidence** [production_plan.py L237–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L237-L244) `ProductionPlan.set_pending_qty_in_row_without_reference`

**Tests cited** `TestProductionPlan.test_production_plan_pending_qty_independent_items`

---

<a id="e-mfg-bom-plan-461"></a>

### E-MFG-BOM-PLAN-461 · Total planned quantity

`calculation` · trigger `validate, called-by:get_so_items, get_mr_items` · applies to Production Plan · confidence high

`total_planned_qty` is the sum of `planned_qty` over all `po_items` rows, missing values counting as zero, without rounding. Units of different items are added as they are.

**Evidence** [production_plan.py L250–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L250-L253) `ProductionPlan.calculate_total_planned_qty`

---

<a id="e-mfg-bom-plan-462"></a>

### E-MFG-BOM-PLAN-462 · Row checks on assembly items

`validation` · trigger `validate` · applies to Production Plan · confidence high

For every `po_items` row, in order: the item must not be a template (an Item with `has_variants`), a BOM must be given in `bom_no`, and `planned_qty` must not be zero or empty. After all rows pass, the BOM-to-item checks of `validate_boms` run.

**Refused when**

- A row plans a template item: the user is told templates cannot be planned.
- A row has no BOM: the user is told to select one for the row.
- A row has no planned quantity: the user is told it must be greater than 0.

**Edge cases**

- This check only rejects a zero or empty quantity; a negative quantity passes it, and is left to the non-negative setting of the field.

**Evidence** [production_plan.py L255–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L255-L279) `ProductionPlan.validate_data`; [production_plan_item.json L72–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_item/production_plan_item.json#L72-L76) `<module>`

**Tests cited** `TestProductionPlan.test_template_item_cannot_be_planned_but_variant_can_use_template_bom`

---

<a id="e-mfg-bom-plan-463"></a>

### E-MFG-BOM-PLAN-463 · BOMs must produce the item of their row

`validation` · trigger `validate` · applies to Production Plan, BOM · confidence high

Each distinct pair of item and BOM from the assembly rows, and from the sub-assembly rows (`production_item`) that have a `bom_no`, must pass the production BOM check: the BOM is active, submitted, and made for that item or its template (letter case ignored).

**Refused when**

- The BOM is not active: the user is told it must be active.
- The BOM is not submitted (not enforced under tests): the user is told it must be submitted.
- The BOM does not belong to the item: the user is told so.

**Evidence** [production_plan.py L281–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L281-L286) `ProductionPlan.validate_boms`; [bom.py L1971–1975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1971-L1975) `validate_production_bom`; [bom.py L1978–1985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1978-L1985) `get_usable_bom`; [bom.py L1988–1992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1988-L1992) `_bom_produces_item`

**Tests cited** `TestProductionPlan.test_sub_assembly_bom_must_produce_its_item`

---

<a id="e-mfg-bom-plan-464"></a>

### E-MFG-BOM-PLAN-464 · Relinking sub-assembly rows to saved assembly rows

`data-model` · trigger `validate` · applies to Production Plan · confidence high

Sub-assembly rows built in the browser point to assembly rows by temporary names. A copied assembly row that repeats an earlier row's `temporary_name` first gets a new random one. Then every sub-assembly row whose `production_plan_item` is not the name of a current assembly row is repointed to the row whose temporary name it holds; if none matches, the link becomes empty.

**Porting notes**

- Assumes assembly rows already have their final names when validation runs.

**Evidence** [production_plan.py L288–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L288-L299) `ProductionPlan._rename_temporary_references`; [production_plan.py L2161–2168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2161-L2168) `reset_shared_temporary_names`

**Tests cited** `TestProductionPlan.test_temporary_name_relinking`, `TestProductionPlan.test_sub_assemblies_stay_with_row_copied_before_save`

---

<a id="e-mfg-bom-plan-465"></a>

### E-MFG-BOM-PLAN-465 · Get Sales Orders button

`integration` · trigger `api:run_doc_method Production Plan.get_open_sales_orders` · applies to Production Plan, Sales Order · confidence high

The action finds open Sales Orders with `get_sales_orders` using the plan's filters and replaces the `sales_orders` table with them. A notice is shown when none qualifies; the table is then left empty. Rows the user entered by hand in `sales_orders` are discarded. Assembly rows, sub-assembly rows and raw material rows already on the plan are not changed or cleared, and the method does not save the plan.

**Evidence** [production_plan.py L301–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L301-L307) `ProductionPlan.get_open_sales_orders`; [production_plan.py L311–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L311-L322) `ProductionPlan.add_so_in_table`

**Tests cited** `TestProductionPlan.test_get_sales_orders_clears_table_when_no_order_matches`

---

<a id="e-mfg-bom-plan-467"></a>

### E-MFG-BOM-PLAN-467 · Filling the plan Sales Orders table

`defaulting` · trigger `called-by:get_open_sales_orders` · applies to Production Plan · confidence high

The `sales_orders` table is replaced with one row per order: name, order date, customer and `grand_total` taken from the order's `base_grand_total`, that is in company currency.

**Evidence** [production_plan.py L309–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L309-L322) `ProductionPlan.add_so_in_table`

---

<a id="e-mfg-bom-plan-468"></a>

### E-MFG-BOM-PLAN-468 · Get pending Material Requests of type Manufacture

`calculation` · trigger `api:run_doc_method Production Plan.get_pending_material_requests` · applies to Production Plan, Material Request · confidence high

The action lists the distinct Material Requests of type `Manufacture` that are submitted, not `Stopped`, of the plan company, and have a line whose `stock_qty` is above both its `ordered_qty` and the quantity already on submitted plans, for an item with an active BOM of its own. Optional filters are the request `transaction_date` range (`from_date`, `to_date`), the line warehouse and `item_code`. The result replaces the `material_requests` table.

**Edge cases**

- No ordering or limit is given. A template BOM does not make a variant line qualify.
- The BOM only has to be active; its submission state is not tested.
- The quantity already on submitted plans is compared with `stock_qty` alone; it is not added to `ordered_qty`.
- When nothing qualifies, the table is left empty and no message is shown.

**Evidence** [production_plan.py L324–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L324-L369) `ProductionPlan.get_pending_material_requests`; [production_plan.py L1563–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1563-L1569) `get_mr_item_planned_qty_query`

---

<a id="e-mfg-bom-plan-469"></a>

### E-MFG-BOM-PLAN-469 · Filling the plan Material Requests table

`defaulting` · trigger `called-by:get_pending_material_requests` · applies to Production Plan · confidence high

The `material_requests` table is emptied and given one row per found request with its name and transaction date.

**Evidence** [production_plan.py L371–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L371-L379) `ProductionPlan.add_mr_in_table`

---

<a id="e-mfg-bom-plan-470"></a>

### E-MFG-BOM-PLAN-470 · Re-consolidating the assembly rows already on the plan

`calculation` · trigger `api:run_doc_method Production Plan.combine_so_items` · applies to Production Plan, Sales Order · confidence high

When `combine_items` is on and assembly rows exist, the system rebuilds them from the rows themselves: each becomes a source line with its Sales Order, order line, bundle parent, item, warehouse, description, BOM and `pending_qty` as quantity; the table is emptied and `add_items` merges the lines. Otherwise the rows are fetched again from the source documents with `get_items`. When rows are merged back, a source line with no pending quantity, or with no BOM of its own and none as the item default, produces no row. The source quantity is `pending_qty`, not `planned_qty`, with a `conversion_factor` of 1, so a `planned_qty` edited on screen since `pending_qty` was last set is lost. Rebuilt rows get a new `planned_start_date` of now.

**Conditions**

- Triggered by the form when the consolidate checkbox changes.

**Edge cases**

- Other row fields are lost, including the packed-item link and any Material Request link; rows with no pending quantity disappear.
- This path does not recompute the total planned quantity.

**Evidence** [production_plan.py L381–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L381-L406) `ProductionPlan.combine_so_items`; [production_plan.py L603–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L603-L612) `ProductionPlan.add_items`; [production_plan.py L640–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L640-L642) `ProductionPlan.add_items`

**Tests cited** `TestProductionPlan.test_combining_fetched_items_keeps_sales_order_links`

---

<a id="e-mfg-bom-plan-471"></a>

### E-MFG-BOM-PLAN-471 · Get items into the plan

`automation` · trigger `api:run_doc_method Production Plan.get_items` · applies to Production Plan · confidence high

The `po_items` table is emptied and refilled from Sales Orders or Material Requests according to `get_items_from`. With any other value the table stays empty. Only `po_items` is emptied: sub-assembly rows and raw material rows fetched earlier stay on the document until they are fetched again, even though the rows they were derived from have been replaced.

**Conditions**

- Also used when a Sales Order creates a Production Plan.

**Open questions**

- The consolidation references table is not emptied by this method; the form clears it before calling, so direct callers may accumulate references.

**Evidence** [production_plan.py L408–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L408-L415) `ProductionPlan.get_items`; [sales_order.py L2244–2253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2244-L2253) `make_production_plan`

---

<a id="e-mfg-bom-plan-472"></a>

### E-MFG-BOM-PLAN-472 · Listing the source documents of the plan

`data-model` · trigger `called-by:get_so_items, get_mr_items` · applies to Production Plan · confidence high

The list of source documents is the non-empty values of the given field over the rows of the given table, in row order.

**Evidence** [production_plan.py L417–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L417-L420) `ProductionPlan.get_so_mr_list`

---

<a id="e-mfg-bom-plan-473"></a>

### E-MFG-BOM-PLAN-473 · BOM restriction for the item filter

`calculation` · trigger `called-by:get_so_items, get_sales_orders` · applies to Production Plan, BOM · confidence high

When the plan filters on one item and that item has no submitted BOM of its own, BOMs of its template (`variant_of`) are used; when it has one, no special condition is produced and callers require a BOM of the ordered item itself.

**Edge cases**

- For an item with neither a submitted BOM nor a template, the condition compares the BOM item with an empty value.

**Evidence** [production_plan.py L422–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L422-L432) `ProductionPlan.get_bom_item_condition`

---

<a id="e-mfg-bom-plan-474"></a>

### E-MFG-BOM-PLAN-474 · Sales Order item fetch needs listed orders; which lines are read

`validation` · trigger `called-by:get_items` · applies to Production Plan, Sales Order · confidence high

Fetching from Sales Orders requires at least one order in `sales_orders`. Order lines of those orders are read when submitted, having `stock_qty` minus reserved stock above both `work_order_qty` and `production_plan_qty`, and an active BOM of the item or its template. When `item_code` is set and exists, only that item is read and the BOM restriction for it applies. Reserved stock here excludes the output of the line's own Work Orders.

**Refused when**

- The Sales Orders table is empty or names no order: the user is told to fill it.

**Edge cases**

- The listed orders are not tested again for company or order status; only the lines' submitted state and quantities are.
- A `item_code` value that names no existing item is ignored for ordinary lines.

**Evidence** [production_plan.py L434–478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L434-L478) `ProductionPlan.get_so_items`; [production_plan.py L1516–1518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1516-L1518) `_reserved_qty_from_stock`

---

<a id="e-mfg-bom-plan-475"></a>

### E-MFG-BOM-PLAN-475 · Pending quantity to plan for a Sales Order line

`calculation` · trigger `called-by:get_so_items` · applies to Production Plan, Sales Order · confidence high

For each line, delivered-or-reserved is `delivered_qty` times `conversion_factor` plus the open reserved output of its own Work Orders. Pending is the quantity (stock quantity less other reserved stock) minus the larger of `work_order_qty` and delivered-or-reserved. It is then capped at that quantity minus `production_plan_qty`, floored at zero, and rounded to the precision of the plan row's `planned_qty`.

**Formula**

pending = round(max(min(qty - max(work_order_qty, delivered_qty*conversion_factor + own reserved output, 0), qty - production_plan_qty), 0))

**Evidence** [production_plan.py L480–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L480-L489) `ProductionPlan.get_so_items`

**Tests cited** `TestProductionPlan.test_sales_order_items_fetch_unplanned_qty`, `TestProductionPlan.test_reserved_work_order_output_is_not_counted_twice`, `TestProductionPlan.test_reserved_part_of_sales_order_is_not_planned_again`

---

<a id="e-mfg-bom-plan-476"></a>

### E-MFG-BOM-PLAN-476 · Product bundle components of Sales Order lines

`calculation` · trigger `called-by:get_so_items` · applies to Production Plan, Sales Order, Packed Item · confidence high

For packed (bundle component) rows of the listed orders, each order figure is scaled by components per bundle (packed `qty` over line `qty`). Pending is the packed quantity minus the larger of the scaled work order quantity and the scaled delivered quantity plus the component's open reservations. Rows count only if the line is submitted and either work orders exceed deliveries while the line quantity exceeds work orders, or otherwise the line is not fully delivered; the component itself needs an active BOM. An `item_code` filter matches the bundle line's item. These rows are added to the ordinary lines, the merged list goes to `add_items`, and the total planned quantity is recomputed.

**Edge cases**

- `production_plan_qty` of the bundle line is not tested for component rows; what submitted plans already hold is netted afterwards.
- The `item_code` filter for component rows does not test that the item exists.

**Formula**

pending = pi.qty - max(work_order_qty*per_bundle, delivered_qty*per_bundle + reserved)

**Evidence** [production_plan.py L491–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L491-L550) `ProductionPlan.get_so_items`; [production_plan.py L1548–1560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1548-L1560) `_reserved_packed_item_qty`; [production_plan.py L543–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L543-L546) `ProductionPlan.get_so_items`; [production_plan.py L451–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L451-L468) `ProductionPlan.get_so_items`

**Tests cited** `TestProductionPlan.test_get_sales_order_items_for_product_bundle`, `TestProductionPlan.test_reserved_bundle_component_is_not_planned_again`

---

<a id="e-mfg-bom-plan-477"></a>

### E-MFG-BOM-PLAN-477 · Sharing remaining bundle component quantity across packed rows

`calculation` · trigger `called-by:get_so_items` · applies to Production Plan, Packed Item · confidence high

When one component of a Sales Order line appears on one or more packed rows, what may still be planned is worked out per order line and component: the total packed quantity of the rows, minus the quantity on submitted plans, minus reserved stock that did not come from Work Order output, and no more than the summed pending quantity of the rows. That balance is handed to the rows in query order. Each row's pending quantity becomes the smaller of its own pending quantity and the balance, never below 0, rounded to the precision of the plan `planned_qty`, and the balance is reduced by it.

**Steps**

1. Read planned and reserved quantity per line and component.
2. Accumulate unplanned and pending totals over the rows.
3. Take the smaller total as the balance.
4. Allocate to rows in order, reducing the balance.

**Formula**

balance = min(sum(row qty) - planned - reserved, sum(row pending)); row pending = round(max(min(row pending, balance), 0))

**Evidence** [production_plan.py L1572–1588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1572-L1588) `_set_packed_item_pending_qty`; [production_plan.py L1591–1607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1591-L1607) `get_planned_bundle_component_qty`; [production_plan.py L1610–1634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1610-L1634) `get_reserved_bundle_component_qty`; [production_plan.py L546–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L546-L547) `ProductionPlan.get_so_items`

**Tests cited** `TestProductionPlan.test_planned_bundle_components_are_not_planned_again`, `TestProductionPlan.test_reserved_row_of_a_repeated_bundle_component_is_planned_on_its_own`, `TestProductionPlan.test_planned_and_reserved_bundle_components_are_not_planned_again`

---

<a id="e-mfg-bom-plan-478"></a>

### E-MFG-BOM-PLAN-478 · Fetching items from Material Requests

`calculation` · trigger `called-by:get_items` · applies to Production Plan, Material Request · confidence high

Fetching from Material Requests requires at least one request listed. Lines of those requests are read when submitted, with `stock_qty` above `ordered_qty`, for an item with an active BOM, optionally only the plan's `item_code`. Pending is the smaller of `stock_qty - ordered_qty` and `stock_qty` minus the quantity on submitted plans, never below zero. The lines go to `add_items` and the total planned quantity is recomputed.

**Refused when**

- The Material Requests table is empty or names no request: the user is told to fill it.

**Edge cases**

- The request type, status and company are not tested again here.
- An empty `ordered_qty` is not replaced by zero in this query.
- Only an active BOM of the line item itself qualifies; a variant whose only BOM belongs to its template is left out.
- No rounding is applied to the pending quantity.

**Formula**

pending = max(min(stock_qty - ordered_qty, stock_qty - quantity on submitted plans), 0)

**Evidence** [production_plan.py L552–601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L552-L601) `ProductionPlan.get_mr_items`; [production_plan.py L1563–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1563-L1569) `get_mr_item_planned_qty_query`

**Tests cited** `TestProductionPlan.test_production_plan_for_mr_items`, `TestProductionPlan.test_manufacture_request_in_another_uom_keeps_its_pending_qty`

---

<a id="e-mfg-bom-plan-479"></a>

### E-MFG-BOM-PLAN-479 · Creating assembly rows from source lines

`defaulting` · trigger `called-by:get_so_items, get_mr_items, combine_so_items` · applies to Production Plan, BOM · confidence high

Source lines with no pending quantity are skipped. The BOM is the line's `bom_no`, else the item's default BOM; lines with neither are skipped. A new row takes the line's warehouse and item, the item's stock unit, the BOM, `planned_qty` and `pending_qty` equal to the pending quantity, `planned_start_date` now, the bundle parent and the field defaults. For a Sales Order source it records order, order line and packed item; for a Material Request source the request and its line. In both of these cases the row description is finally set to the source line's description, even when that is empty, so the item description used as a first fallback does not survive.

**Conditions**

- The user needs read permission on the item.

**Edge cases**

- A disabled or end-of-life item returns no details, so a source line without its own `bom_no` is skipped. A line that names a BOM is still added: the stock unit is left empty, and if the source line also has an empty description the step then fails with a programming error.
- A missing default BOM only raises a notice.
- A BOM named on the source line is taken as it is, without testing that it is active; validation tests it on save.

**Evidence** [production_plan.py L603–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L603-L612) `ProductionPlan.add_items`; [production_plan.py L632–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L632-L657) `ProductionPlan.add_items`; [work_order.py L3525–3553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3525-L3553) `get_item_details`; [work_order.py L3555–3571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3555-L3571) `get_item_details`; [production_plan.py L648–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L648-L657) `ProductionPlan.add_items`; [work_order.py L3532–3542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3532-L3542) `get_item_details`

**Tests cited** `TestProductionPlan.test_so_based_bill_of_material`

---

<a id="e-mfg-bom-plan-480"></a>

### E-MFG-BOM-PLAN-480 · Consolidating source lines that share a BOM

`calculation` · trigger `called-by:add_items` · applies to Production Plan · confidence high

With `combine_items`, source lines are grouped by BOM: the first line creates the row and later lines of the same BOM only add their quantity to it. Afterwards every row gets its group total as `planned_qty` and `pending_qty`. A row built from several lines loses its packed-item link. If the lines belong to more than one distinct order line, the row also loses its `sales_order` (it keeps the `sales_order_item` of the first line), and one reference per source line is recorded.

**Edge cases**

- The kept row keeps the warehouse and description of its first line.
- The same rule runs for Material Request lines if the checkbox was left on, storing request names in the order fields.

**Evidence** [production_plan.py L614–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L614-L630) `ProductionPlan.add_items`; [production_plan.py L659–674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L659-L674) `ProductionPlan.add_items`

**Tests cited** `TestProductionPlan.test_production_plan_combine_items`, `TestProductionPlan.test_consolidated_orders_make_one_row_and_record_planned_qty`, `TestProductionPlan.test_consolidated_plan_keeps_sales_order_on_rows_it_does_not_combine`

---

<a id="e-mfg-bom-plan-481"></a>

### E-MFG-BOM-PLAN-481 · References from consolidated rows to order lines

`data-model` · trigger `called-by:add_items` · applies to Production Plan, Production Plan Item Reference · confidence high

For each consolidated BOM, one `prod_plan_references` row is added per source line, holding the group key `item_reference` (the first source line's id), the Sales Order, the order line and the line's quantity.

**Evidence** [production_plan.py L676–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L676-L687) `ProductionPlan.add_pp_ref`

**Tests cited** `TestProductionPlan.test_sales_order_references_for_sub_assembly_items`

---

<a id="e-mfg-bom-plan-482"></a>

### E-MFG-BOM-PLAN-482 · Total produced quantity

`calculation` · trigger `called-by:update_produced_pending_qty` · applies to Production Plan · confidence high

`total_produced_qty` is the sum of `produced_qty` of the assembly rows and is written straight to the database without changing the modification time.

**Evidence** [production_plan.py L689–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L689-L694) `ProductionPlan.calculate_total_produced_qty`

---

<a id="e-mfg-bom-plan-483"></a>

### E-MFG-BOM-PLAN-483 · Recording produced quantity from Work Orders

`state` · trigger `called-by:WorkOrder.update_production_plan_status` · applies to Production Plan, Work Order · confidence high

A Work Order passes the summed `produced_qty` of all submitted Work Orders of its assembly row. That row stores it, sets `pending_qty` to planned minus produced (which can be negative), and is saved directly. Then the plan total and status are refreshed.

**Edge cases**

- For a sub-assembly Work Order no assembly row matches; only total and status are refreshed.

**Open questions**

- The sum over no submitted Work Orders would be empty, for example after the only one is cancelled; how that empty value becomes a number before the subtraction was not established from the code.

**Evidence** [production_plan.py L696–704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L696-L704) `ProductionPlan.update_produced_pending_qty`; [work_order.py L1252–1271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1252-L1271) `WorkOrder.update_production_plan_status`; [work_order.py L1131–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1131-L1135) `WorkOrder.update_work_order_qty`

**Tests cited** `TestProductionPlan.test_produced_qty_for_multi_level_bom_item`

---

<a id="e-mfg-bom-plan-484"></a>

### E-MFG-BOM-PLAN-484 · Refreshing status after progress and releasing raw material reservation

`state` · trigger `called-by:update_produced_pending_qty, WorkOrder.update_ordered_qty` · applies to Production Plan · confidence high

The status is recomputed and saved. If it changed and either the old or new value is `Completed`, the reserved quantities of all the plan's stock bins are recalculated.

**Evidence** [production_plan.py L706–711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L706-L711) `ProductionPlan.update_status_and_bin_qty`; [work_order.py L1764–1767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1764-L1767) `WorkOrder.update_ordered_qty`

**Tests cited** `TestProductionPlan.test_plan_reservation_released_when_plan_completes`

---

<a id="e-mfg-bom-plan-485"></a>

### E-MFG-BOM-PLAN-485 · Checks before submitting a plan

`validation` · trigger `before_submit` · applies to Production Plan · confidence high

Before submission the planned quantity is checked against Sales Order limits, first for ordinary order lines and then for product bundle components.

**Evidence** [production_plan.py L713–715](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L713-L715) `ProductionPlan.before_submit`

---

<a id="e-mfg-bom-plan-486"></a>

### E-MFG-BOM-PLAN-486 · Planned quantity may not exceed the Sales Order line

`validation` · trigger `before_submit` · applies to Production Plan, Sales Order · confidence high

For each order line the plan's quantity is compared with what is left: `stock_qty` times (1 + `overproduction_percentage_for_sales_order` / 100), minus reserved stock other than own Work Order output, minus the quantity already planned on submitted plans, rounded to the `planned_qty` precision. Submission is refused when the plan quantity, rounded the same way, is greater.

**Settings**

- Manufacturing Settings `overproduction_percentage_for_sales_order` (empty counts as 0).

**Refused when**

- The plan exceeds what is left on a Sales Order line: the user is told quantity, unit, item, order and the remaining amount (shown as 0 when negative).

**Edge cases**

- Delivered quantity and the line's Work Order quantity are not deducted in this check.
- Rows without a Sales Order and line are not limited.
- The first line found over the limit stops submission.

**Formula**

left = round(stock_qty*(1 + allowance/100) - reserved_qty - already_planned); refuse if round(planned) &gt; left

**Evidence** [production_plan.py L717–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L717-L739) `ProductionPlan.validate_sales_order_planned_qty`; [production_plan.py L1678–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1678-L1684) `throw_sales_order_qty_exceeded`; [manufacturing_settings.json L90–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L90-L94) `<module>`

**Tests cited** `TestProductionPlan.test_production_plan_cannot_exceed_sales_order_qty`, `TestProductionPlan.test_consolidated_production_plan_cannot_exceed_sales_order_qty`

---

<a id="e-mfg-bom-plan-487"></a>

### E-MFG-BOM-PLAN-487 · Planned bundle components may not exceed the packed quantity

`validation` · trigger `before_submit` · applies to Production Plan, Sales Order, Packed Item · confidence high

Rows with order, order line and `product_bundle_item` are summed per order line and component. The limit is the packed quantity of that component on the line times (1 + `overproduction_percentage_for_sales_order` / 100), minus its reserved stock and minus what submitted plans already hold, rounded to the `planned_qty` precision; a larger rounded plan quantity is refused.

**Refused when**

- The plan exceeds what is left of a bundle component: the user is told quantity, unit, item, order and the remaining amount.

**Edge cases**

- A component with no packed row on the line has a limit of zero or less, so any quantity is refused.
- Packed rows are grouped by unit but looked up without it, so one component in two units keeps only one of the totals.
- Consolidated rows, whose `sales_order` was cleared, are not included in this check.

**Evidence** [production_plan.py L741–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L741-L776) `ProductionPlan.validate_bundle_component_planned_qty`; [production_plan.py L1678–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1678-L1684) `throw_sales_order_qty_exceeded`; [production_plan.py L1626–1631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1626-L1631) `get_reserved_bundle_component_qty`; [production_plan.py L1596–1606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1596-L1606) `get_planned_bundle_component_qty`

**Tests cited** `TestProductionPlan.test_planned_qty_of_bundle_component_on_two_rows`

---

<a id="e-mfg-bom-plan-488"></a>

### E-MFG-BOM-PLAN-488 · Order line figures read for the submission check

`data-model` · trigger `called-by:validate_sales_order_planned_qty` · applies to Sales Order · confidence high

For the order lines concerned the system reads item, `stock_qty`, stock unit and the reserved quantity that is not the line's own Work Order output, keyed by line name.

**Evidence** [production_plan.py L778–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L778-L794) `ProductionPlan.get_so_items_to_validate`; [production_plan.py L1524–1545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1524-L1545) `_reserved_work_order_output_qty`

---

<a id="e-mfg-bom-plan-489"></a>

### E-MFG-BOM-PLAN-489 · Plan quantity per Sales Order line

`calculation` · trigger `called-by:validate_sales_order_planned_qty` · applies to Production Plan · confidence high

The quantity this plan puts on each order line is the sum of `planned_qty` of rows carrying that order and line and no bundle parent, plus the shares that consolidated rows allot to their referenced lines.

**Evidence** [production_plan.py L796–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L796-L808) `ProductionPlan.get_so_item_planned_qty`

**Tests cited** `TestProductionPlan.test_consolidated_production_plan_qty_above_references_counts_against_sales_order`

---

<a id="e-mfg-bom-plan-490"></a>

### E-MFG-BOM-PLAN-490 · Consolidated shares that count against order lines

`calculation` · trigger `called-by:get_so_item_planned_qty` · applies to Production Plan, Packed Item · confidence high

Only allotted references with a quantity above zero are kept, and references whose order line has packed items (a product bundle line) are excluded.

**Evidence** [production_plan.py L810–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L810-L821) `ProductionPlan.get_consolidated_planned_qty`

**Tests cited** `TestProductionPlan.test_consolidated_production_plan_with_product_bundle_line_submits`

---

<a id="e-mfg-bom-plan-491"></a>

### E-MFG-BOM-PLAN-491 · Collecting consolidated row quantities for their references

`calculation` · trigger `called-by:get_consolidated_planned_qty` · applies to Production Plan, Production Plan Item Reference · confidence high

To find what each reference of a consolidated plan receives, the quantities of the assembly rows that have no `sales_order` are totalled under the key made of this plan's name and the row's `sales_order_item`. Those totals and the plan's `prod_plan_references` are passed to the split routine of [E-MFG-BOM-PLAN-551](/kb/rules/e-mfg-bom-plan-5/#e-mfg-bom-plan-551), which decides each reference's share.

**Evidence** [production_plan.py L823–831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L823-L831) `ProductionPlan.get_allocated_references`

**Tests cited** `TestProductionPlan.test_reduced_consolidated_row_records_only_its_planned_qty`

---

<a id="e-mfg-bom-plan-492"></a>

### E-MFG-BOM-PLAN-492 · Effects of submitting a Production Plan

`posting` · trigger `on_submit` · applies to Production Plan, Bin, Sales Order · confidence high

Submission recalculates the plan-reserved quantity of the affected stock bins, writes planned quantities to the Sales Order lines, links raw material rows to their sub-assembly rows and, when the plan reserves stock, creates the reservations.

**Evidence** [production_plan.py L833–837](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L833-L837) `ProductionPlan.on_submit`

---
