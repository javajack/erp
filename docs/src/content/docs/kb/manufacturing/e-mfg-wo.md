---
title: "Work orders and job cards"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 1
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (8,315 lines of logic in 23 files). **470 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **23 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


Rule ids below are written in full as they appear in `research/kb/rules/E-MFG-WO.jsonl` (prefix `E-MFG-WO-`). Where a table lists many, the prefix is given once per cell and ranges mean every id in between.

## Purpose and scope

A Work Order is the instruction to manufacture a quantity of one item from a BOM. It holds the required materials, the operations, the warehouses and the progress figures. A Job Card is the shop floor record of one operation (or one batch of an operation) of a Work Order: who worked, when, where, how much was completed, lost or left pending, and which materials were moved to it.

The package covers creating and validating both documents, their status, material demand and transfer figures, stock reservation for production, operating cost, capacity scheduling, timers, and the stock entries, material requests, pick lists and purchase orders built from them. Stock ledger and accounting entries are made by the Stock Entry and belong to other packages; this package prepares those entries and reads them back.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags | Rules |
|---|---|---|---|---|---|
| Work Order | Order to manufacture one item | `production_item`, `bom_no`, `qty`, warehouses, progress quantities, costs, dates | BOM, Sales Order, Production Plan, Material Request, Subcontracting Inward Order, Project, Company | Submittable; `status`; amendable | [E-MFG-WO-001](/kb/rules/e-mfg-wo-1/#e-mfg-wo-001) to 010, 030, 032 |
| Work Order Item | Required material row | `item_code`, `required_qty`, transferred, consumed, returned, requested, picked and reserved quantities, `source_warehouse`, `rate` | Child of Work Order (`required_items`); Operation | None of its own | [E-MFG-WO-011](/kb/rules/e-mfg-wo-1/#e-mfg-wo-011) to 013, 040, 047 |
| Work Order Operation | One routing step of the order | operation, `sequence_id`, workstation, times, quantities, costs, `status` | Child of Work Order (`operations`); BOM, Job Card | Status Pending, Work in Progress, Completed | [E-MFG-WO-014](/kb/rules/e-mfg-wo-1/#e-mfg-wo-014) to 016, 041 |
| Work Order Additional Item | Virtual row for non stock cost items and secondary items | item, type, quantity, rate, amount | Child of Work Order (`non_stock_items`, `secondary_items`) | Never stored | [E-MFG-WO-017](/kb/rules/e-mfg-wo-1/#e-mfg-wo-017), 039, 045 |
| Job Card | Execution record of an operation | `work_order`, `operation`, `operation_id`, `for_quantity`, completed, loss and pending quantities, workstation, warehouses | Work Order, Operation, Workstation, BOM, Quality Inspection, corrective source card (`for_job_card`) | Submittable; `status`; `is_paused` | [E-MFG-WO-018](/kb/rules/e-mfg-wo-1/#e-mfg-wo-018) to 024, 031, 033 |
| Job Card Item | Component to move and consume on a card | `item_code`, `source_warehouse`, `required_qty`, `transferred_qty`, `consumed_qty` | Child of Job Card (`items`) | None | [E-MFG-WO-025](/kb/rules/e-mfg-wo-1/#e-mfg-wo-025), 034 |
| Job Card Operation | Sub-operation of a card | `sub_operation`, `status`, completed time and quantity | Child of Job Card (`sub_operations`) | Pending, Work In Progress, Pause, Complete | [E-MFG-WO-026](/kb/rules/e-mfg-wo-1/#e-mfg-wo-026), 035 |
| Job Card Scheduled Time | Planned slot from capacity planning | `from_time`, `to_time`, `time_in_mins` | Child of Job Card (`scheduled_time_logs`) | None | [E-MFG-WO-027](/kb/rules/e-mfg-wo-1/#e-mfg-wo-027), 036 |
| Job Card Secondary Item | Co-product, by-product, scrap or additional finished good | `item_code`, `stock_qty`, `secondary_item_type`, BOM row link | Child of Job Card (`secondary_items`) | None | [E-MFG-WO-028](/kb/rules/e-mfg-wo-1/#e-mfg-wo-028), 037 |
| Job Card Time Log | Actual work interval; also the assigned employee list | `from_time`, `to_time`, `employee`, `completed_qty`, `process_loss_qty`, sub-operation | Child of Job Card (`time_logs`, `employee`) | Open while `to_time` is empty | [E-MFG-WO-029](/kb/rules/e-mfg-wo-1/#e-mfg-wo-029), 038 |

Field sets and shared constants: [E-MFG-WO-042](/kb/rules/e-mfg-wo-1/#e-mfg-wo-042) to 044.

## Lifecycle and states

### Work Order

| Status | When | Rules |
|---|---|---|
| Draft, Cancelled | Document state; discarding a draft writes Cancelled | [E-MFG-WO-290](/kb/rules/e-mfg-wo-3/#e-mfg-wo-290), 318 |
| Not Started | Submitted, no activity | [E-MFG-WO-290](/kb/rules/e-mfg-wo-3/#e-mfg-wo-290) |
| In Process | Material transferred or consumed, any operation not Pending, or skip transfer with partial output | [E-MFG-WO-290](/kb/rules/e-mfg-wo-3/#e-mfg-wo-290), 291 |
| Stock Reserved, Stock Partially Reserved | Would be Not Started and has reservations | [E-MFG-WO-292](/kb/rules/e-mfg-wo-3/#e-mfg-wo-292) |
| Completed | Produced plus process loss reaches the target quantity | [E-MFG-WO-249](/kb/rules/e-mfg-wo-2/#e-mfg-wo-249), 290 |
| Stopped | Set by the user; reversible | [E-MFG-WO-436](/kb/rules/e-mfg-wo-4/#e-mfg-wo-436), 437 |
| Closed | Set by the user; cannot be resumed | [E-MFG-WO-074](/kb/rules/e-mfg-wo-1/#e-mfg-wo-074), 442 |

The stored status is recomputed for submitted orders and saved only when it changes, under a row lock so that a concurrent Stop or Close is not overwritten ([E-MFG-WO-288](/kb/rules/e-mfg-wo-3/#e-mfg-wo-288), 289, 293). The override for operations in progress can also turn a Stopped order into In Process ([E-MFG-WO-291](/kb/rules/e-mfg-wo-3/#e-mfg-wo-291), see open questions). Operation status follows completed plus loss quantity ([E-MFG-WO-344](/kb/rules/e-mfg-wo-3/#e-mfg-wo-344)).

### Job Card

Status starts from the document state (Open, Submitted, Cancelled) and is then refined: Work In Progress when a draft has time logs or a submitted finished good card has material moved or skips transfer; Partially Transferred and Material Transferred from component rows; Completed when the quantity is reached on a submitted card, or a submitted card outside semi-finished tracking has no component rows; On Hold while paused ([E-MFG-WO-171](/kb/rules/e-mfg-wo-2/#e-mfg-wo-171), 172). Discarding writes Cancelled ([E-MFG-WO-097](/kb/rules/e-mfg-wo-1/#e-mfg-wo-097)). The paused flag is released when no logs or no quantity remain ([E-MFG-WO-108](/kb/rules/e-mfg-wo-1/#e-mfg-wo-108)). The workstation's status is derived from its draft cards that are not Completed: Production, Idle or Off ([E-MFG-WO-190](/kb/rules/e-mfg-wo-2/#e-mfg-wo-190), 191).

Timer actions are allowed only on drafts ([E-MFG-WO-198](/kb/rules/e-mfg-wo-2/#e-mfg-wo-198)): start ([E-MFG-WO-195](/kb/rules/e-mfg-wo-2/#e-mfg-wo-195), 196), pause ([E-MFG-WO-177](/kb/rules/e-mfg-wo-2/#e-mfg-wo-177)), resume ([E-MFG-WO-482](/kb/rules/e-mfg-wo-4/#e-mfg-wo-482)), complete ([E-MFG-WO-197](/kb/rules/e-mfg-wo-2/#e-mfg-wo-197)). A submitted card is not editable by timer actions.

## Main flows

### Creating and submitting a Work Order

1. The user picks the item; the server returns item details and a default BOM ([E-MFG-WO-410](/kb/rules/e-mfg-wo-4/#e-mfg-wo-410), 411). An order can also be built from a BOM, including variant substitutions ([E-MFG-WO-412](/kb/rules/e-mfg-wo-4/#e-mfg-wo-412) to 414); a default BOM must still exist even when a BOM is passed ([E-MFG-WO-490](/kb/rules/e-mfg-wo-4/#e-mfg-wo-490)).
2. Required items and operations are loaded from the BOM ([E-MFG-WO-336](/kb/rules/e-mfg-wo-3/#e-mfg-wo-336) to 342, 355, 357 to 359).
3. Each save runs the fixed validation order ([E-MFG-WO-255](/kb/rules/e-mfg-wo-3/#e-mfg-wo-255)): item, sales order, warehouses, operation resync, cost, quantity, transfer basis, status, reservation, dates, required items. A header source warehouse fills empty rows on the server ([E-MFG-WO-266](/kb/rules/e-mfg-wo-3/#e-mfg-wo-266)), while choosing it on the form overwrites every row ([E-MFG-WO-476](/kb/rules/e-mfg-wo-4/#e-mfg-wo-476)).
4. Before submission the plan row limit is checked and serial numbers and batches may be created ([E-MFG-WO-307](/kb/rules/e-mfg-wo-3/#e-mfg-wo-307), 308, 316 to 323).
5. On submission linked quantities are updated, including the completed quantity of a named material request line ([E-MFG-WO-488](/kb/rules/e-mfg-wo-4/#e-mfg-wo-488)), job cards are created and stock is reserved ([E-MFG-WO-309](/kb/rules/e-mfg-wo-3/#e-mfg-wo-309)).

### Job cards

1. On submission one card per batch split of each operation is inserted, with capacity scheduling unless disabled ([E-MFG-WO-324](/kb/rules/e-mfg-wo-3/#e-mfg-wo-324) to 327, 443 to 450).
2. Further cards can be requested for the pending quantity ([E-MFG-WO-254](/kb/rules/e-mfg-wo-3/#e-mfg-wo-254), 439 to 441).
3. Components are loaded from the Work Order in proportion to the card quantity ([E-MFG-WO-135](/kb/rules/e-mfg-wo-2/#e-mfg-wo-135) to 140).
4. Materials are requested or transferred ([E-MFG-WO-220](/kb/rules/e-mfg-wo-2/#e-mfg-wo-220) to 226), checking shortages first ([E-MFG-WO-055](/kb/rules/e-mfg-wo-1/#e-mfg-wo-055), 106).
5. The operator starts, pauses, resumes and completes the card ([E-MFG-WO-192](/kb/rules/e-mfg-wo-2/#e-mfg-wo-192) to 201, 203 to 206, 482). A time log can also be added by hand, without the material transfer and pause checks ([E-MFG-WO-217](/kb/rules/e-mfg-wo-2/#e-mfg-wo-217), 480).
6. Submission runs inspection, material, time log, quantity and sequence checks, then updates the Work Order ([E-MFG-WO-142](/kb/rules/e-mfg-wo-2/#e-mfg-wo-142), 155, 159). A card of a Stopped order or a paused card cannot be submitted ([E-MFG-WO-147](/kb/rules/e-mfg-wo-2/#e-mfg-wo-147), 148).
7. For semi-finished goods a Manufacture entry is made per card ([E-MFG-WO-207](/kb/rules/e-mfg-wo-2/#e-mfg-wo-207) to 210).

### Material to production

1. Demand can be met by material request ([E-MFG-WO-464](/kb/rules/e-mfg-wo-4/#e-mfg-wo-464), 465), pick list ([E-MFG-WO-452](/kb/rules/e-mfg-wo-4/#e-mfg-wo-452), 459) or direct stock entry ([E-MFG-WO-418](/kb/rules/e-mfg-wo-4/#e-mfg-wo-418), 419), which may pre-fill finished good serial or batch numbers ([E-MFG-WO-489](/kb/rules/e-mfg-wo-4/#e-mfg-wo-489)). The form offers requests and pick lists up to the maximum requestable quantity ([E-MFG-WO-079](/kb/rules/e-mfg-wo-1/#e-mfg-wo-079), 478). Allocation logic is shared ([E-MFG-WO-453](/kb/rules/e-mfg-wo-4/#e-mfg-wo-453) to 458).
2. Submitted stock entries update transferred, consumed and returned quantities per row ([E-MFG-WO-353](/kb/rules/e-mfg-wo-3/#e-mfg-wo-353), 363 to 367, 375) and the order totals ([E-MFG-WO-295](/kb/rules/e-mfg-wo-3/#e-mfg-wo-295), 368, 369).
3. Reservations follow each movement ([E-MFG-WO-370](/kb/rules/e-mfg-wo-3/#e-mfg-wo-370), 371, 376 to 378, 386 to 390); an order that skips transfer and draws from work in progress reserves in its `wip_warehouse` ([E-MFG-WO-491](/kb/rules/e-mfg-wo-4/#e-mfg-wo-491)).
4. Unused material is returned ([E-MFG-WO-228](/kb/rules/e-mfg-wo-2/#e-mfg-wo-228), 229, 466).

### Stop, close, cancel

- Cancel is refused for a Stopped order or one with submitted stock entries ([E-MFG-WO-310](/kb/rules/e-mfg-wo-3/#e-mfg-wo-310), 328).
- Cancel and close share a clean up that updates linked quantities, releases reservations and discards draft job cards ([E-MFG-WO-311](/kb/rules/e-mfg-wo-3/#e-mfg-wo-311), 312).
- Close is refused when a visible submitted job card is Work In Progress ([E-MFG-WO-442](/kb/rules/e-mfg-wo-4/#e-mfg-wo-442)).
- Cancelling a job card is refused when later operations or booked production depend on it ([E-MFG-WO-143](/kb/rules/e-mfg-wo-2/#e-mfg-wo-143), 158, 184).
- On amendment the new order takes over batches and unused serial numbers ([E-MFG-WO-317](/kb/rules/e-mfg-wo-3/#e-mfg-wo-317), 319).

## Calculations

| Calculation | Summary | Rules |
|---|---|---|
| Target quantity | `qty`, plus process loss when completion is based on Manufactured Qty | [E-MFG-WO-078](/kb/rules/e-mfg-wo-1/#e-mfg-wo-078), 249 |
| Scaled material quantity | Row quantity raised in proportion to target over `qty`; rounded up for whole number units | [E-MFG-WO-250](/kb/rules/e-mfg-wo-3/#e-mfg-wo-250), 427, 462 |
| Operation time and output quantity | Scaled across BOM levels and batch sizes, then by order quantity | [E-MFG-WO-337](/kb/rules/e-mfg-wo-3/#e-mfg-wo-337), 339, 340, 342, 433 |
| Rescaling on quantity change | Unedited operation times and outputs rescaled | [E-MFG-WO-267](/kb/rules/e-mfg-wo-3/#e-mfg-wo-267) to 270 |
| Operating cost | Hour rate times minutes over 60; actual from job cards; total adds additional and corrective cost | [E-MFG-WO-072](/kb/rules/e-mfg-wo-1/#e-mfg-wo-072), 281 to 284, 157 |
| Process loss | Operation loss converted to finished units, or summed from Manufacture entries; upstream loss reduces later targets | [E-MFG-WO-154](/kb/rules/e-mfg-wo-2/#e-mfg-wo-154), 303, 304, 444, 445 |
| Transferred quantity of the order | From entry finished quantities, else from the least supplied material; from job cards when transferring per card | [E-MFG-WO-169](/kb/rules/e-mfg-wo-2/#e-mfg-wo-169), 294, 368, 369 |
| Distribution over rows | Proportional to required quantity, last row takes the remainder, preferring matching operation and warehouse | [E-MFG-WO-364](/kb/rules/e-mfg-wo-3/#e-mfg-wo-364), 423 to 425 |
| Quantity against a sales order | Larger of produced and quantity less loss; produced only when Closed | [E-MFG-WO-285](/kb/rules/e-mfg-wo-3/#e-mfg-wo-285), 287, 434, 435 |
| Reserved for production (Bin) | Unmet demand of open orders, net of subcontracted quantity | [E-MFG-WO-354](/kb/rules/e-mfg-wo-3/#e-mfg-wo-354), 460 to 463 |
| Planned quantity (Bin) | Unproduced quantity of open orders | [E-MFG-WO-329](/kb/rules/e-mfg-wo-3/#e-mfg-wo-329) |
| Card quantity and component share | Running total rounding so differences fall on later cards | [E-MFG-WO-137](/kb/rules/e-mfg-wo-2/#e-mfg-wo-137) to 139, 173, 446 |
| Time on a card | Union of intervals, so parallel operators count once | [E-MFG-WO-117](/kb/rules/e-mfg-wo-1/#e-mfg-wo-117), 214, 215 |
| Quantities at completion | Completed, pending and loss must equal the cycle quantity, apart from allowed overproduction | [E-MFG-WO-199](/kb/rules/e-mfg-wo-2/#e-mfg-wo-199) to 201, 203, 204, 111 |
| Sequence limits | A card may not process more than earlier operations completed | [E-MFG-WO-180](/kb/rules/e-mfg-wo-2/#e-mfg-wo-180) to 187 |
| Lead time | Hours between actual start and end times 60 | [E-MFG-WO-345](/kb/rules/e-mfg-wo-3/#e-mfg-wo-345) to 347 |
| Requested quantity of a card | Smallest requested to required ratio of the rows, times the card quantity | [E-MFG-WO-167](/kb/rules/e-mfg-wo-2/#e-mfg-wo-167) |
| Maximum requestable quantity | Largest uncovered share of any item, rounded up, in order units | [E-MFG-WO-079](/kb/rules/e-mfg-wo-1/#e-mfg-wo-079) |
| Non stock cost | Shown list is scaled by the ordered quantity; the charged cost by the finished quantity of the entry | [E-MFG-WO-253](/kb/rules/e-mfg-wo-3/#e-mfg-wo-253), 487 |
| Disassembly available | Finished quantity less loss less already disassembled | [E-MFG-WO-300](/kb/rules/e-mfg-wo-3/#e-mfg-wo-300), 420 |

## Ledger postings

This package writes no general ledger or stock ledger entries itself. It builds Stock Entry documents whose posting is defined elsewhere, and it maintains quantity balances.

| Effect | Where | Rules |
|---|---|---|
| Stock Entry drafts for transfer, manufacture, consumption, disassembly and return | Work Order and Job Card actions | [E-MFG-WO-418](/kb/rules/e-mfg-wo-4/#e-mfg-wo-418), 419, 224 to 226, 207 to 209, 228, 466 |
| Planned and reserved for production quantities on Bin | Work Order submit, cancel, close, stop | [E-MFG-WO-329](/kb/rules/e-mfg-wo-3/#e-mfg-wo-329), 354 |
| Stock Reservation Entry creation, transfer, consumption and release | Reservation logic | [E-MFG-WO-313](/kb/rules/e-mfg-wo-3/#e-mfg-wo-313), 314, 370, 371, 376, 377, 398, 399, 468 to 472 |
| Operating cost carried into the Manufacture entry | Job card Manufacture entry | [E-MFG-WO-209](/kb/rules/e-mfg-wo-2/#e-mfg-wo-209) |

## Validations by document

### Work Order

| Check | Rules |
|---|---|
| Item usable (not a template, not disabled, not past end of life) | [E-MFG-WO-348](/kb/rules/e-mfg-wo-3/#e-mfg-wo-348) |
| Quantity, batch size, whole numbers, operation times | [E-MFG-WO-349](/kb/rules/e-mfg-wo-3/#e-mfg-wo-349), 351 |
| Transfer basis chosen at submission | [E-MFG-WO-350](/kb/rules/e-mfg-wo-3/#e-mfg-wo-350) |
| Sales order valid and quantity within limit | [E-MFG-WO-272](/kb/rules/e-mfg-wo-3/#e-mfg-wo-272), 273, 285 |
| Production plan row limit | [E-MFG-WO-308](/kb/rules/e-mfg-wo-3/#e-mfg-wo-308) |
| Warehouses belong to company, are present at submission, match sales order when reserving | [E-MFG-WO-259](/kb/rules/e-mfg-wo-3/#e-mfg-wo-259), 280, 306 |
| Operation sequence numbering; workstation or type at submission | [E-MFG-WO-263](/kb/rules/e-mfg-wo-3/#e-mfg-wo-263), 271 |
| Planned and actual end not before start | [E-MFG-WO-258](/kb/rules/e-mfg-wo-3/#e-mfg-wo-258) |
| Subcontracting inward order warehouses and customer material limits | [E-MFG-WO-264](/kb/rules/e-mfg-wo-3/#e-mfg-wo-264), 265 |
| Serial and batch creation settings on the Item | [E-MFG-WO-323](/kb/rules/e-mfg-wo-3/#e-mfg-wo-323) |
| Overproduction, additional transfer, disassembly limits | [E-MFG-WO-296](/kb/rules/e-mfg-wo-3/#e-mfg-wo-296), 298, 299, 300 |
| Operation completion above allowance | [E-MFG-WO-344](/kb/rules/e-mfg-wo-3/#e-mfg-wo-344) |
| Incoming material requests and pick lists within pending requirement | [E-MFG-WO-372](/kb/rules/e-mfg-wo-4/#e-mfg-wo-372), 457, 458 |
| Consumption within reservation | [E-MFG-WO-378](/kb/rules/e-mfg-wo-4/#e-mfg-wo-378) |
| Status change guard, stop, close, cancel | [E-MFG-WO-310](/kb/rules/e-mfg-wo-3/#e-mfg-wo-310), 328, 436, 437, 442 |
| Job card request quantity | [E-MFG-WO-441](/kb/rules/e-mfg-wo-4/#e-mfg-wo-441) |
| Default BOM required when creating from a BOM | [E-MFG-WO-490](/kb/rules/e-mfg-wo-4/#e-mfg-wo-490) |
| Browser filters and required fields | [E-MFG-WO-067](/kb/rules/e-mfg-wo-1/#e-mfg-wo-067), 070, 080, 083 |

### Job Card

| Check | Rules |
|---|---|
| Validation order | [E-MFG-WO-100](/kb/rules/e-mfg-wo-1/#e-mfg-wo-100) |
| Work order closed or stopped | [E-MFG-WO-147](/kb/rules/e-mfg-wo-2/#e-mfg-wo-147), 188 |
| Operation row resolution | [E-MFG-WO-175](/kb/rules/e-mfg-wo-2/#e-mfg-wo-175) |
| Time logs: order, workstation capacity, employee double booking | [E-MFG-WO-118](/kb/rules/e-mfg-wo-1/#e-mfg-wo-118) to 120 |
| Pending quantity; total card quantity of an operation | [E-MFG-WO-101](/kb/rules/e-mfg-wo-1/#e-mfg-wo-101), 107 |
| Sequence: earlier and later operations, input limit | [E-MFG-WO-180](/kb/rules/e-mfg-wo-2/#e-mfg-wo-180), 181, 184, 187 |
| At submit: hold, time logs, quantity reconciliation, material transferred, inspection | [E-MFG-WO-104](/kb/rules/e-mfg-wo-1/#e-mfg-wo-104), 105, 144 to 150 |
| Over-completion tolerance and hints | [E-MFG-WO-110](/kb/rules/e-mfg-wo-1/#e-mfg-wo-110), 111, 151 |
| Completion: negative or inconsistent quantities, running sub-operation log | [E-MFG-WO-200](/kb/rules/e-mfg-wo-2/#e-mfg-wo-200), 201, 206 |
| Start twice, pause or resume in the wrong state | [E-MFG-WO-177](/kb/rules/e-mfg-wo-2/#e-mfg-wo-177), 482, 195, 196 |
| Manufacture entry only for a submitted card; negative consumption | [E-MFG-WO-208](/kb/rules/e-mfg-wo-2/#e-mfg-wo-208), 210 |
| Excess transfer, returns above transfers, excess material request | [E-MFG-WO-161](/kb/rules/e-mfg-wo-2/#e-mfg-wo-161), 162, 168 |
| Cancel blocked by booked production | [E-MFG-WO-158](/kb/rules/e-mfg-wo-2/#e-mfg-wo-158) |
| Manual time log: write permission, draft, sequence; no material or pause check | [E-MFG-WO-217](/kb/rules/e-mfg-wo-2/#e-mfg-wo-217), 480 |
| Browser checks | [E-MFG-WO-049](/kb/rules/e-mfg-wo-1/#e-mfg-wo-049), 061 |

## Configuration switches

Settings are in Manufacturing Settings unless stated.

| Setting | Effect | Rules |
|---|---|---|
| `allow_editing_of_items_and_quantities_in_work_order` | Keeps hand edited required items instead of regenerating them | [E-MFG-WO-073](/kb/rules/e-mfg-wo-1/#e-mfg-wo-073), 256, 360 |
| `material_consumption` | Offers a separate consumption entry | [E-MFG-WO-076](/kb/rules/e-mfg-wo-1/#e-mfg-wo-076), 248 |
| `backflush_raw_materials_based_on` (BOM `backflush_based_on` overrides) | Basis of consumption quantities | [E-MFG-WO-208](/kb/rules/e-mfg-wo-2/#e-mfg-wo-208), 248 |
| `overproduction_percentage_for_work_order` | Tolerance for output and card quantities | [E-MFG-WO-107](/kb/rules/e-mfg-wo-1/#e-mfg-wo-107), 110, 111, 296, 308, 344 |
| `overproduction_percentage_for_sales_order` | Tolerance over the sales order quantity | [E-MFG-WO-285](/kb/rules/e-mfg-wo-3/#e-mfg-wo-285) |
| `transfer_extra_materials_percentage` | Tolerance for extra material transfer and demand | [E-MFG-WO-075](/kb/rules/e-mfg-wo-1/#e-mfg-wo-075), 296, 298, 372, 427 |
| `complete_work_order_based_on` | Whether process loss must be made again | [E-MFG-WO-352](/kb/rules/e-mfg-wo-3/#e-mfg-wo-352) |
| `disable_capacity_planning` | No scheduling on workstation capacity | [E-MFG-WO-324](/kb/rules/e-mfg-wo-3/#e-mfg-wo-324) |
| `capacity_planning_for_days` | Scheduling horizon, default when zero | [E-MFG-WO-326](/kb/rules/e-mfg-wo-3/#e-mfg-wo-326) |
| `mins_between_operations` | Gap between operations | [E-MFG-WO-131](/kb/rules/e-mfg-wo-2/#e-mfg-wo-131), 327 |
| `allow_overtime`, `allow_production_on_holidays` | Ignore working hour slots or holidays | [E-MFG-WO-129](/kb/rules/e-mfg-wo-2/#e-mfg-wo-129), 130 |
| `make_serial_no_batch_from_work_order` | Create serial numbers and batches at submission | [E-MFG-WO-316](/kb/rules/e-mfg-wo-3/#e-mfg-wo-316), 323, 489 |
| `validate_components_quantities_per_bom` | Extra transferred items are not added to the order | [E-MFG-WO-402](/kb/rules/e-mfg-wo-4/#e-mfg-wo-402) |
| `add_corrective_operation_cost_in_finished_good_valuation` | Corrective cards feed the order cost | [E-MFG-WO-155](/kb/rules/e-mfg-wo-2/#e-mfg-wo-155) |
| `job_card_excess_transfer` | Allows transfer beyond card requirement | [E-MFG-WO-162](/kb/rules/e-mfg-wo-2/#e-mfg-wo-162), 168, 220, 225 |
| `enforce_time_logs` | Every log needs From and To Time at submit | [E-MFG-WO-095](/kb/rules/e-mfg-wo-1/#e-mfg-wo-095), 149 |
| Stock Settings: stock reservation enablement and automatic reservation | Reserve Stock flag | [E-MFG-WO-257](/kb/rules/e-mfg-wo-3/#e-mfg-wo-257), 260, 261 |
| Stock Settings: `action_if_quality_inspection_is_not_submitted`, `action_if_quality_inspection_is_rejected` | Stop or warn | [E-MFG-WO-145](/kb/rules/e-mfg-wo-2/#e-mfg-wo-145) |
| Buying Settings: `allow_multiple_items` | Whether request lines of one item are merged | [E-MFG-WO-456](/kb/rules/e-mfg-wo-4/#e-mfg-wo-456) |

## Scheduled and background work

No rule records a scheduled job or queued background job in this package, and the event wiring file only lists Work Order as a calendar and in a document ordering list. All effects run in the request that triggers them, mostly on document events of the Work Order, Job Card, Stock Entry, Material Request, Pick List and Subcontracting Receipt.

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `make_work_order` | Draft order from a BOM | [E-MFG-WO-412](/kb/rules/e-mfg-wo-4/#e-mfg-wo-412) |
| `get_item_details` | Item and BOM defaults | [E-MFG-WO-410](/kb/rules/e-mfg-wo-4/#e-mfg-wo-410), 411 |
| `JobCard.get_material_shortages` | Read-only shortage preview | [E-MFG-WO-106](/kb/rules/e-mfg-wo-1/#e-mfg-wo-106) |
| `WorkOrder.get_items_and_operations_from_bom` | Load items and operations | [E-MFG-WO-336](/kb/rules/e-mfg-wo-3/#e-mfg-wo-336), 355 |
| `set_work_order_ops` | Reload operations of a saved order | [E-MFG-WO-417](/kb/rules/e-mfg-wo-4/#e-mfg-wo-417) |
| `check_if_scrap_warehouse_mandatory`, `get_default_warehouse` | Warehouse requirements and defaults | [E-MFG-WO-416](/kb/rules/e-mfg-wo-4/#e-mfg-wo-416), 421 |
| `get_bom_operations`, `query_sales_order` | Searches | [E-MFG-WO-409](/kb/rules/e-mfg-wo-4/#e-mfg-wo-409), 493, 438 |
| `make_stock_entry` (work order), `get_disassembly_available_qty` | Stock entries and disassembly | [E-MFG-WO-418](/kb/rules/e-mfg-wo-4/#e-mfg-wo-418) to 420 |
| `make_stock_return_entry` (work order) | Return unconsumed material | [E-MFG-WO-466](/kb/rules/e-mfg-wo-4/#e-mfg-wo-466) |
| `make_material_request` (work order), `create_pick_list` | Demand documents | [E-MFG-WO-452](/kb/rules/e-mfg-wo-4/#e-mfg-wo-452), 464, 457 |
| `make_job_card` | Cards on request | [E-MFG-WO-439](/kb/rules/e-mfg-wo-4/#e-mfg-wo-439) |
| `stop_unstop`, `close_work_order` | Status actions | [E-MFG-WO-437](/kb/rules/e-mfg-wo-4/#e-mfg-wo-437), 442 |
| `make_stock_reservation_entries`, `cancel_stock_reservation_entries` | Reserve and unreserve | [E-MFG-WO-403](/kb/rules/e-mfg-wo-4/#e-mfg-wo-403), 492, 405 |
| `WorkOrder.make_bom` | BOM from actual consumption and operations | [E-MFG-WO-380](/kb/rules/e-mfg-wo-4/#e-mfg-wo-380) |
| `work_order_dashboard.get_data` | Dashboard links | [E-MFG-WO-046](/kb/rules/e-mfg-wo-1/#e-mfg-wo-046) |
| `start_timer`, `pause_job`, `resume_job`, `complete_job_card` (Job Card) | Timer and completion | [E-MFG-WO-177](/kb/rules/e-mfg-wo-2/#e-mfg-wo-177), 482, 195, 197 |
| `update_job_card` (workstation) | Runs only the four job card actions above | [E-MFG-WO-091](/kb/rules/e-mfg-wo-1/#e-mfg-wo-091), 177 |
| `JobCard.make_stock_entry_for_semi_fg_item` | Semi-finished Manufacture entry | [E-MFG-WO-207](/kb/rules/e-mfg-wo-2/#e-mfg-wo-207) |
| `make_stock_entry`, `make_stock_return_entry`, `make_material_request` (job card) | Material movement | [E-MFG-WO-220](/kb/rules/e-mfg-wo-2/#e-mfg-wo-220), 224, 228 |
| `make_subcontracting_po` | Subcontracting purchase order | [E-MFG-WO-212](/kb/rules/e-mfg-wo-2/#e-mfg-wo-212), 213 |
| `make_corrective_job_card` | Corrective card | [E-MFG-WO-230](/kb/rules/e-mfg-wo-2/#e-mfg-wo-230) |
| `make_time_log`, `get_operation_details`, `get_operations`, `get_job_details` | Time log, operation lookup, calendar | [E-MFG-WO-217](/kb/rules/e-mfg-wo-2/#e-mfg-wo-217) to 219, 227, 480 |
| `get_work_order_job_cards`, `get_job_card_timer` | Timer list and row | [E-MFG-WO-231](/kb/rules/e-mfg-wo-2/#e-mfg-wo-231), 232, 486 |

## India-specific behaviour

None. No rule in this package is marked India-specific.

## Reports

The package defines no standalone report. It provides these views.

| View | Answers | Filters | Content and computation | Rules |
|---|---|---|---|---|
| Job card timer list on the Work Order | State of each card and next action | Work order; text over name, operation, workstation, status; paged, at most 100 | Ordered by sequence, unsequenced last; elapsed seconds, running flag, employees, action | [E-MFG-WO-093](/kb/rules/e-mfg-wo-1/#e-mfg-wo-093), 231 to 237, 239 to 247, 486 |
| Job card calendar, list, Gantt | When work ran or is expected | Caller filters, employee; the requested date range is ignored by the calendar query | Earliest start to latest end of time logs; colour by status; cancelled cards included | [E-MFG-WO-066](/kb/rules/e-mfg-wo-1/#e-mfg-wo-066), 227 |
| Work order list, calendar, Gantt | Order status and progress | Stopped hidden by default | Progress is produced over `qty` | [E-MFG-WO-094](/kb/rules/e-mfg-wo-1/#e-mfg-wo-094) |
| Progress bars and linked tabs on Work Order | Material, output and operation progress | Order | Shares of `qty` and of operation targets | [E-MFG-WO-088](/kb/rules/e-mfg-wo-1/#e-mfg-wo-088), 090 |
| Secondary items and cost items | What by-products and non stock costs arose or are expected | Order | Actual from stock entries, else estimated from the BOM; the label says which | [E-MFG-WO-251](/kb/rules/e-mfg-wo-3/#e-mfg-wo-251) to 253, 477, 487 |
| Available stock on required items | Stock at source and WIP warehouse | Row | Actual quantity including child warehouses | [E-MFG-WO-356](/kb/rules/e-mfg-wo-3/#e-mfg-wo-356) |
| Material shortage preview | Which card components are short | Card | Stock consumed row by row in order | [E-MFG-WO-106](/kb/rules/e-mfg-wo-1/#e-mfg-wo-106) |
| Dashboards | Linked documents | Order or card | Links by reference field | [E-MFG-WO-046](/kb/rules/e-mfg-wo-1/#e-mfg-wo-046) |

Client behaviour of the two forms (buttons, dialogs, defaults and browser calculations) is in [E-MFG-WO-048](/kb/rules/e-mfg-wo-1/#e-mfg-wo-048) to 094 and 476 to 478; form load data in [E-MFG-WO-095](/kb/rules/e-mfg-wo-1/#e-mfg-wo-095), 096, 186 and 248. Master data helpers used by the calculations are [E-MFG-WO-098](/kb/rules/e-mfg-wo-1/#e-mfg-wo-098), 099, 102, 103, 109, 112 to 116, 121 to 132, 134, 141, 152, 156, 160, 164 to 167, 174, 176, 182, 183, 185, 189, 194, 216, 262, 266, 274 to 279, 297, 301, 302, 305, 315, 330 to 335, 338, 341, 343, 361, 362, 373, 374, 378, 381 to 385, 391 to 395, 397, 400, 401, 404, 406 to 408, 426, 429 to 432, 448, 451 and 467.

## Porting notes

- Both documents rely on the framework's draft, submitted, cancelled lifecycle, event order and one transaction per request. Submitting a card with automatic submission also creates and submits a stock entry, so the two must succeed or fail together ([E-MFG-WO-205](/kb/rules/e-mfg-wo-2/#e-mfg-wo-205)).
- Many updates write directly to stored fields, or save an already submitted Work Order, bypassing validations and events ([E-MFG-WO-159](/kb/rules/e-mfg-wo-2/#e-mfg-wo-159), 315, 322, 402).
- Concurrency: status refresh uses a locked read ([E-MFG-WO-293](/kb/rules/e-mfg-wo-3/#e-mfg-wo-293)); the production plan row must be locked before the order row to avoid deadlocks ([E-MFG-WO-302](/kb/rules/e-mfg-wo-3/#e-mfg-wo-302), 308); excess material requests lock the card row ([E-MFG-WO-168](/kb/rules/e-mfg-wo-2/#e-mfg-wo-168)).
- Capacity scheduling loops over time logs and working days and is a likely hot spot ([E-MFG-WO-122](/kb/rules/e-mfg-wo-2/#e-mfg-wo-122) to 132). Timer list lookups are batched and the client depends on their ordering ([E-MFG-WO-233](/kb/rules/e-mfg-wo-2/#e-mfg-wo-233), 234).
- Decide the precision of the shortage comparison; the code does not round ([E-MFG-WO-106](/kb/rules/e-mfg-wo-1/#e-mfg-wo-106)).
- Non stock costs shown on the order and costs charged on manufacture are computed differently ([E-MFG-WO-487](/kb/rules/e-mfg-wo-4/#e-mfg-wo-487)).
- Timer search text is not escaped ([E-MFG-WO-231](/kb/rules/e-mfg-wo-2/#e-mfg-wo-231)).
- Remote methods receive untyped values that must be converted ([E-MFG-WO-197](/kb/rules/e-mfg-wo-2/#e-mfg-wo-197)).
- Work order operating cost is recalculated in memory, without saving, when a card Manufacture entry is built ([E-MFG-WO-209](/kb/rules/e-mfg-wo-2/#e-mfg-wo-209)).
- Several checks trust the client or omit an explicit check: the pending quantity of requested job cards ([E-MFG-WO-441](/kb/rules/e-mfg-wo-4/#e-mfg-wo-441)), and permission is left to the save when reloading operations ([E-MFG-WO-417](/kb/rules/e-mfg-wo-4/#e-mfg-wo-417)).
- Fragile text values: operation status is written as "Work in Progress" while the card uses "Work In Progress" ([E-MFG-WO-014](/kb/rules/e-mfg-wo-1/#e-mfg-wo-014), 018, 344).
- Apparently unused functions: [E-MFG-WO-190](/kb/rules/e-mfg-wo-2/#e-mfg-wo-190), 307, 343, 397, 407, 451.

## Open questions

- The tree parent field declared by Work Order is not in its field list ([E-MFG-WO-030](/kb/rules/e-mfg-wo-1/#e-mfg-wo-030)).
- Whether deriving the order's transferred quantity from card completion instead of stock quantities is intended ([E-MFG-WO-169](/kb/rules/e-mfg-wo-2/#e-mfg-wo-169)).
- Completion with neither a quantity nor an End Time was not traced ([E-MFG-WO-204](/kb/rules/e-mfg-wo-2/#e-mfg-wo-204)).
- Behaviour without an active Subcontracting BOM when ordering from a job card ([E-MFG-WO-212](/kb/rules/e-mfg-wo-2/#e-mfg-wo-212)).
- The timer's remaining quantity test differs from the form's ([E-MFG-WO-243](/kb/rules/e-mfg-wo-2/#e-mfg-wo-243)).
- Whether rows rebuilt after the reservation flag is copied carry the flag on first save ([E-MFG-WO-261](/kb/rules/e-mfg-wo-3/#e-mfg-wo-261)).
- Whether any path other than the operations override can replace a Stopped status ([E-MFG-WO-291](/kb/rules/e-mfg-wo-3/#e-mfg-wo-291)).
- Consumption totals exclude returns only through the purpose list ([E-MFG-WO-426](/kb/rules/e-mfg-wo-4/#e-mfg-wo-426)).
- The server does not recompute the pending quantity sent for requested job cards ([E-MFG-WO-441](/kb/rules/e-mfg-wo-4/#e-mfg-wo-441)).
- Cancelling a job card computes Cancelled without clearly writing it ([E-MFG-WO-171](/kb/rules/e-mfg-wo-2/#e-mfg-wo-171)).
- Whether a card with neither workstation nor workstation type can reach capacity planning ([E-MFG-WO-131](/kb/rules/e-mfg-wo-2/#e-mfg-wo-131)).
- The product bundle divisor is escaped twice by reading the code, so it normally stays 1; not confirmed by running ([E-MFG-WO-333](/kb/rules/e-mfg-wo-3/#e-mfg-wo-333), 334).
- Remarks appear never to reach the calendar title; not confirmed by running ([E-MFG-WO-227](/kb/rules/e-mfg-wo-2/#e-mfg-wo-227)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-mfg-wo-1/) | E-MFG-WO-001 to E-MFG-WO-120 |
| [Part 2](/kb/rules/e-mfg-wo-2/) | E-MFG-WO-121 to E-MFG-WO-249 |
| [Part 3](/kb/rules/e-mfg-wo-3/) | E-MFG-WO-250 to E-MFG-WO-370 |
| [Part 4](/kb/rules/e-mfg-wo-4/) | E-MFG-WO-371 to E-MFG-WO-493 |
