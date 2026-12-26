---
title: "Remaining manufacturing documents and reports"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 3
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (7,845 lines of logic in 97 files). **389 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Line-by-line re-read after those audits: **single pass**. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This chapter covers the manufacturing documents and reports that are not part of the BOM, production planning or work order execution packages: agreements (Blanket Order), machine records (Workstation and related masters, Downtime Entry), process masters (Operation, Routing), the Manufacturing Settings record, the child tables of the Production Plan, two browser pages (BOM comparison, visual plant floor), the BOM browser, the manufacturing dashboard data and the manufacturing reports, including Material Requirements Planning (MRP). Rule ids below are written without their prefix `E-MFG-REST-` where they appear in brackets.

## Entities

| Document type | What it represents | Key data | Relations | Lifecycle |
|---|---|---|---|---|
| Blanket Order | Price and quantity agreement with a customer or supplier over a period (001-006) | `blanket_order_type`, party, `from_date`, `to_date`, currency and price list | Sales Order, Quotation, Purchase Order rows | Submittable, amendable; only `to_date` editable after submit |
| Blanket Order Item | One agreed item (007, 008) | `item_code`, `qty`, `rate`, `ordered_qty` | Child of Blanket Order | Follows parent |
| Downtime Entry | Idle time of a workstation and its reason (009-011) | `workstation`, `from_time`, `to_time`, `downtime` | Workstation, Employee | Not submittable |
| Manufacturing Settings | Single record of manufacturing switches (012-017) | see Configuration switches | read across the module | Single |
| Material Request Plan Item | Material to be requested by a Production Plan (018-020) | item, warehouse, `quantity`, request type, origin | Child of Production Plan | Follows parent |
| Operation | A manufacturing step (021-023) | `workstation`, `sub_operations`, `batch_size` | BOM, Job Card, Routing | Master |
| Plant Floor | Named area holding workstations (024, 025) | `floor_name`, `company`, `warehouse` | Workstation | Master |
| Production Plan Item | Finished good planned (026-028) | item, `bom_no`, `planned_qty`, source links | Child of Production Plan | Follows parent |
| Production Plan Item Reference | Maps a combined planned row to its sources (029) | `item_reference`, sales order, `qty` | Child of Production Plan | Follows parent |
| Production Plan Material Request | Source material request of a plan (030) | `material_request` | Child of Production Plan | Follows parent |
| Production Plan Material Request Warehouse | A warehouse named by a plan (031) | `warehouse` | Child | Follows parent |
| Production Plan Sales Order | Source sales order of a plan (032) | `sales_order` and display copies | Child of Production Plan | Follows parent |
| Production Plan Sub Assembly Item | Sub assembly needed by a plan (033-036) | BOM, level, manufacturing type, quantities | Child of Production Plan | Follows parent |
| Routing | Ordered list of operations (037, 038) | `routing_name`, `operations`, `disabled` | BOM | Master |
| Sub Operation | Step inside an Operation (039) | `operation`, `time_in_mins` | Child of Operation | Follows parent |
| Workstation | Machine or work place (040-043) | `production_capacity`, `status`, costs, `working_hours`, `hour_rate` | Workstation Type, Plant Floor, Job Card | Master; `disabled` forces status Off (183) |
| Workstation Cost | One cost component with its amount (044) | `operating_component`, `operating_cost` | Child of Workstation and Workstation Type | Follows parent |
| Workstation Operating Component | Kind of operating cost (045, 046) | `component_name`, `accounts` | Workstation Cost | Master |
| Workstation Operating Component Account | Expense account per company (047) | `company`, `expense_account` | Child of the component | Follows parent |
| Workstation Type | Template of workstation costs (048, 049) | `workstation_costs`, `hour_rate` | Workstation | Master |
| Workstation Working Hour | One shift slot (050) | `start_time`, `end_time`, `hours`, `enabled` | Child of Workstation | Follows parent |

## Lifecycle and states

- **Blanket Order** is prepared before validation (118, 119, 130-136), validated (120-129), submitted, and may then only have its dates re-checked (123). Its `ordered_qty` is maintained by other documents (154-156). Selling orders can make a Sales Order or Quotation, buying orders a Purchase Order (106, 143-145).
- **Workstation** status is one of Production, Off, Idle, Problem, Maintenance and Setup (041, 081, 205); disabling sets Off (183).
- **Job Card** actions from the dashboard (not owned here) are limited to start, pause, resume and complete (075-078, 109, 206). Dashboard labels and colours are in 113, 196, 197.
- **Downtime Entry** has no status; it is either saved or refused (158, 159).

## Main flows

### Using a Blanket Order

1. Enter type and party. The form makes the party mandatory and filters terms templates (056); the server also requires the party and empties the other one (125).
2. Currency, conversion rate, price list and missing rates are defaulted before validation (118, 119, 130-136). Browser edits re-run pricing through `apply_price_list` (057-062, 140).
3. Validation checks terms, dates, duplicate items and negative quantities, copies party item codes and computes base rates (120-129).
4. After submit, make the order or quotation; the remaining quantity is carried over and the result is unsaved (053, 054, 143-145).
5. On later orders, unticked rows lose their link (146); ticked rows are checked for type, party, currency and item (147-149), quantity allowance (150) and rate, which only warns (151). Reopening a closed order and editing items of a submitted one re-check the allowance (152, 153).
6. `ordered_qty` is refreshed on submit, status changes and deliveries or receipts (154-156). Pricing of an order row uses the blanket rate (141).

### Maintaining workstation costs

1. Components are defined with one expense account per company (209, 210).
2. A Workstation Type lists unique components; its hour rate is their sum (211, 212). A change of its costs is pushed only to workstations whose costs still equal the old ones (213, 214).
3. On a Workstation, a changed type reloads the costs, then the hour rate and working hours are computed (182-187).
4. After saving, slot overlaps are checked and the rate is written into Routing operation rows (188-190).

### Running a job from the workstation dashboard

1. Job cards are listed (195, 196, 200) and materials shown with availability (079, 198, 199).
2. Scanning a Job Card validates its status (074, 207).
3. Start, pause, resume and complete call the server (076-078, 192-194, 206). Completing closes open time logs, gives the whole quantity to the first and submits (193).

### Plant floor

Create workstations from the floor (065), view live status (067, 085, 204, 205), view stock (068, 171-173) and add or move stock through an unsaved Stock Entry (069, 169, 170).

### Material Requirements Planning

1. The dates are checked, then schedule demand and sales forecast demand are read (268-270, 276, 310).
2. Forecast is first consumed by scheduled demand, split into days and merged with schedule rows (277-280, 309, 311-313).
3. Item data and BOM trees are loaded (302-304, 314). Stock balances are read and reservations adjusted (273-275, 318, 319).
4. Unplanned sales orders are added only beyond the schedule (271, 272). Supply from work orders, purchase orders and subcontracting orders, and sales demand for components, are read (296-300).
5. Each row is netted in delivery date order and its materials are exploded with the parent release date and required quantity (288, 289, 291-295, 301, 320, 321).
6. Results are filtered, charted and optionally pivoted into buckets (281-287, 305-308).
7. Selected rows can be turned into draft Purchase Orders and Work Orders (096, 322-331).

## Calculations

| Calculation | Summary | Rules |
|---|---|---|
| Blanket Order base rates | rounded rate times `conversion_rate`; browser and server round separately | 058, 060, 129, 131, 134, 137 |
| Price selection | party price first, then latest `valid_from`; packing unit must divide quantity | 138, 139 |
| Blanket allowance | `qty` plus allowance percentage minus `ordered_qty`; zero `qty` means no limit | 150 |
| Downtime | hours between the two times times 60 | 158 |
| Operation time | sum of sub operation minutes | 165 |
| Hour rate | sum of component costs | 186, 212 |
| Routing operating cost | `hour_rate` times minutes divided by 60; rounded on the Routing, not rounded when pushed from a Workstation | 072, 175, 190 |
| Working hours | end minus start per slot; only enabled slots are totalled | 184, 185 |
| Schedule date | moved day by day past holidays unless production on holidays is allowed | 191 |
| BOM stock analysis | required, difference and producible units (floored after rounding to 9 decimals) | 230, 231, 233, 235, 237-240 |
| BOM variance | required scaled to actual output after process loss; consumption shared in proportion | 244, 246 |
| Exponential smoothing | previous forecast plus constant times previous error | 257, 259, 261 |
| MRP lead time | manufacture: minutes times quantity over 1440 plus buffer; purchase: purchase time plus buffer | 290, 316 |
| MRP capacity | per day capacity times 7, 1 or 30 by bucket size | 317 |
| Purchase line quantity | larger of requirement and minimum order, converted to the unit, whole-unit rounding | 327, 328 |
| Process loss value | loss quantity times finished goods value over output plus loss | 334, 335 |
| Plan summary pending | unreplaced process loss only | 342-344, 346 |
| Planning report allotment | stock allotted to orders in the chosen order | 351-353, 357-360 |
| Work order stock | WIP stock set aside, then shared out by start date | 374-378 |
| Consumed materials | net is consumed minus returned; extra is above required | 367 |
| Work order age and pending | see report | 382, 388 |

## Ledger postings

| Ledger | Effect |
|---|---|
| General, stock, payment, tax | None of the code in this package posts ledger entries. The Plant Floor builds an unsaved Stock Entry (169, 170); MRP inserts draft Purchase Orders and Work Orders (326, 329). Postings belong to those documents' own packages. |

The one direct data write with financial weight is the hour rate and operating cost pushed into Routing operation rows (190).

## Validations by document

| Document | Refusals and warnings | Rules |
|---|---|---|
| Blanket Order | dates reversed; missing party; repeated item; negative quantity; disabled or wrong-side terms; unsafe template; invalid price list; missing exchange rate; wrong target type when making an order | 121-127, 131-134, 143 |
| Sales Order, Quotation, Purchase Order against a blanket order | type, party or currency mismatch; item not listed; allowance exceeded; differing rate warns only | 147-153 |
| Downtime Entry | end not after start; overlap on the workstation | 158, 159 |
| Manufacturing Settings | operations cannot be switched off while BOMs use them | 160 |
| Operation | repeated or self sub operation | 064, 166 |
| Plant Floor | group warehouse or other company's warehouse; missing quantity in browser | 066, 069, 168 |
| Routing | sequence number lower than the previous one | 177 |
| Workstation | repeated component; start not before end; overlapping slots | 182, 185, 189 |
| Workstation scheduling | operation longer than every slot; holidays inside the period | 201-203 |
| Job Card from dashboard | not a draft of this workstation; no raw materials; wrong scanned status; quantity of zero or less in browser | 078, 194, 198, 206, 207 |
| Operating component | repeated company; account that is a group, not Expense or of another company | 082, 209, 210 |
| Workstation Type | repeated component | 211 |
| Reports | from date after to date | 248, 253, 256, 265, 268, 332, 336, 363, 366, 380 |
| MRP order making | missing BOM or supplier refuses the whole request | 322-324 |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| `material_consumption`, `get_rm_cost_from_consumption_entry` | consumption without manufacturing; cost source | 013, 164 |
| `backflush_raw_materials_based_on`, `validate_components_quantities_per_bom` | backflush basis; the second is cleared unless the basis is BOM | 013, 162 |
| `overproduction_percentage_for_sales_order`, `overproduction_percentage_for_work_order`, `complete_work_order_based_on`, `transfer_extra_materials_percentage` | over production and completion (enforced elsewhere) | 014 |
| `enable_operations_and_job_cards` | job cards; reload and cache reset; cannot be disabled while in use | 015, 063, 160, 161 |
| `add_corrective_operation_cost_in_finished_good_valuation`, `enforce_time_logs`, `job_card_excess_transfer` | job card behaviour | 015, 196 |
| `disable_capacity_planning`, `allow_overtime`, `allow_production_on_holidays`, `capacity_planning_for_days`, `mins_between_operations` | scheduling; horizon defaults to 30 | 016, 108, 162, 163, 191, 201 |
| `update_bom_costs_automatically`, `allow_editing_of_items_and_quantities_in_work_order`, `set_op_cost_and_secondary_items_from_sub_assemblies`, `make_serial_no_batch_from_work_order` | cost refresh, editing, costing, serial creation | 017 |
| Selling / Buying Settings `blanket_order_allowance` | extra quantity allowed over a blanket order | 150 |
| Selling / Buying Settings price list; Accounts Settings `allow_stale`, `stale_days`; Currency Exchange Settings | price list and rate defaults | 132, 136 |
| Company `default_holiday_list`, `default_wip_warehouse` | defaults | 181, 331 |
| System `float_precision` | planning report rounding, 3 when unset | 347 |

## Scheduled and background work

No rule in this package is run by a scheduler. The setting `update_bom_costs_automatically` enables a scheduled BOM cost refresh owned by another package (017). The Material Request receipt notification adds no data of its own (216).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `apply_price_list` | recompute Blanket Order pricing without saving | 140 |
| `make_order` (Blanket Order) | build an order or quotation | 143-145 |
| `is_material_consumption_enabled` | read the switch | 164 |
| `get_operations` | operation search for Routing and BOM | 178 |
| `get_default_holiday_list` | default holiday list | 181 |
| `set_data_based_on_workstation_type` | copy type costs | 187 |
| `start_job`, `complete_job` | act on a Job Card from a workstation | 192-194 |
| `get_job_cards`, `get_raw_materials`, `update_job_card`, `validate_job_card` | workstation dashboard | 195-200, 206, 207 |
| `get_workstations` | plant floor visualisation | 204, 205 |
| `make_stock_entry` (Plant Floor), `get_stock_summary` | floor stock | 169-173 |
| `get_bom_tree` | BOM browser | 110, 217-221 |
| `get_mps_details` | schedule dates for MRP filters | 094, 325 |
| `make_order` (MRP report) | create orders from rows | 322-331 |
| `get_bom_diff` (called by the comparison page) | compare two BOMs; server logic is outside this package | 083, 084 |

## India-specific behaviour

No rule in this package is India-specific.

## Reports

The dashboard groups several of these reports into charts and cards (114-117).

| Report | Question it answers | Filters | Columns | How figures are computed |
|---|---|---|---|---|
| BOM Explorer | what is inside a BOM at every level | `bom` (086) | item, name, BOM, phantom, quantity, unit, level, description (222) | factor multiplied down levels; no cycle guard (223) |
| BOM Operations Time | which operations and minutes BOMs need | item, BOMs, workstation (087, 224) | BOM, item, name, unit, operation, workstation, minutes, parent BOM count (227) | 225, 226 |
| BOM Stock Analysis | enough stock, or how many can be made | `bom`, `warehouse`, `qty_to_make`, `show_exploded_view` (088) | two layouts (232, 234) | 228-231, 233, 235-241 |
| BOM Variance Report | required against consumed per work order | `bom_no`, `work_order` (089, 243, 247) | 242 | 244-246 |
| Cost of Poor Quality Report | time and cost of corrective job cards | dates, company, job card, work order, operation, workstation, item, serial, batch (090, 250, 251) | 248 | 249, 252 |
| Downtime Analysis | hours lost per machine | dates, workstation (091) | 255 | hours inside window (253); bar chart (254) |
| Exponential Smoothing Forecasting | demand forecast from history | company, dates, source document, field, years, periodicity, constant, item, warehouse (092, 258) | item, warehouse, periods (262) | 256, 257, 259-261, 263, 264 |
| Job Card Summary | progress of job cards | company, dates, status, work order, item, workstation, operation (093, 265) | 267 | monthly Open and Completed counts (266) |
| Material Requirements Planning Report | what to buy or make and when to release | 094, 325 | detailed (306) or bucketed (305) | see Main flows (268-321) |
| Process Loss Report | quantity and value lost | company, item, work order, dates (097, 332) | 332 | 333-335 |
| Production Analytics | work order status over time | company, dates, `range` (098, 336) | status and periods | 111, 337-340 |
| Production Plan Summary | progress of one plan | `production_plan` (099, 341) | 341 | 342-346 |
| Production Planning Report | material availability for open orders | company, `based_on`, documents, warehouse, sub assemblies, order (100, 101, 348-350) | 362 | 347, 351-361 |
| Quality Inspection Summary | inspection results | dates, status, item, inspector (102) | 365 | 363, 364 |
| Work Order Consumed Materials | consumption and excess | company, dates, work order, item, status, excess only (103, 366, 369) | 368 | 367 |
| Work Order Stock Report | which orders can be built from stock | warehouse (104) | 379 | 112, 370-378 |
| Work Order Summary | status, age and quantities of orders | company, dates, `based_on`, status, sales order, item, `age`, chart basis (105, 380, 381) | 389 | 382-388 |

The BOM Comparison Tool (083, 084) and the BOM browser (217-221) are pages rather than reports. The BOM browser loads sub BOMs level by level, guards against cycles and does not multiply quantities down the tree.

## Porting notes

- **Framework assumptions.** Documents have draft, submitted and cancelled states (`docstatus`); several derivations run in before-validate, validate, before-save and on-update events, whose order matters (118, 120, 162, 174, 183, 188). Mandatory rules for the Blanket Order party exist both in the browser (056) and server (125); some filters exist only in the browser (064, 070, 082).
- **Locks and concurrency.** Blanket orders are locked and processed in name order (147, 154, 155); the Workstation row is locked before the Downtime overlap test (159).
- **Permissions are uneven.** Several reports read without record-permission filtering (333, 341, 370). MRP order making checks only Purchase Order creation permission and trusts rows sent by the caller (322).
- **Possible defects to decide on, not to copy blindly.** Workstation save overwrites user-entered Routing rates, unrounded (176 against 190). The slot length check ignores enabled state and time of day (202). Renaming Open to Not Started makes the colour blue (196, 197). BOM Stock Analysis without a positive per unit quantity is fragile: the chunk notes record a failure when all components have zero quantity (231). Cost of Poor Quality without an operation filter does not restrict job cards by operation (250). A zero forecast is not carried in smoothing (259). The plan summary keeps only the first purchase order line per order and item (346). Subcontracting supply in MRP is not converted by a unit factor (298 against 297). Only holidays move a schedule date, one day at a time (191).
- **Performance.** MRP and BOM explosion recurse over BOM trees (223, 239, 301, 304); Downtime Analysis reads without a row limit (253).
- **Rounding.** Precision differs between places: MRP uses schedule quantity precision (268, 311), the planning report the system float precision (347), consumed materials and process loss none (335, 367).

## Open questions

- Whether the finished goods value in the Process Loss Report includes incoming lines other than the finished item (333).
- Whether the form enforces the `mandatory` property on the Process Loss Report filters (097).
- The exact effect of the "select" permission is decided by the framework (006, 025).
- Ordering of stored exchange rates and batch handling in the item price lookup rest on helpers that were not fully traced (132, 139).
- Default row limit of the list call in Job Card Summary (265).
- Order of MRP component lines, which are read without a sort, and warehouse of top-level MRP rows when none is overridden (304, 329).
- Report behaviour when dashboard charts run without dates (116), and whether framework date helpers treat empty start dates as assumed (382, 386).
- The status chart of Work Order Summary counts by stored value and looks up by translated label (384).
- The Production Planning Report shares one stock balance between finished goods and material allotment (357, 359).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-mfg-rest-1/) | E-MFG-REST-001 to E-MFG-REST-120 |
| [Part 2](/kb/rules/e-mfg-rest-2/) | E-MFG-REST-121 to E-MFG-REST-240 |
| [Part 3](/kb/rules/e-mfg-rest-3/) | E-MFG-REST-241 to E-MFG-REST-360 |
| [Part 4](/kb/rules/e-mfg-rest-4/) | E-MFG-REST-361 to E-MFG-REST-389 |
