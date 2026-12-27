---
title: "Manufacturing"
description: "Bills of material, production planning, work orders, job cards, consumption, costing and subcontracted manufacture."
sidebar:
  order: 50
---

## 1. Scope

This page specifies manufacturing: bills of material (BOMs), demand forecasting and planning, production plans, work orders, job cards, material consumption and output, production costing, and subcontracted manufacture in both directions (we send material to a job worker; a customer sends material to us).

It leaves to other pages:

- Stock movements, the stock ledger, valuation methods, serial and batch records and the reservation engine (inventory pages). This page says only what manufacturing asks of them.
- Purchase and sales orders, invoices and tax (selling, purchasing, tax engine).
- Journal mechanics ([posting engine](/core/posting-engine/), [ledger kernel](/core/ledger-kernel/)) and the document lifecycle ([documents](/core/documents/)).

All four source rule packages (BOMs and planning, work orders, the remaining manufacturing rules, subcontracting) have been read twice, the second time line by line against the code, and each requirement that cites a revised rule was re-checked against it. None of the rules is specific to India.

Terms: **posted** is what the source calls submitted (the Posted state of the platform lifecycle). A **work order** is the instruction to make a quantity; a **job card** records one operation or batch of it. **WIP** is work in progress. A **phantom** BOM is a grouping that is expanded into its parts and never stocked. **Secondary items** are co-products, by-products, scrap and extra finished goods. **Process loss** is quantity lost in making. Where a status below is literally named Submitted (production plan, design, job card), it means posted, not the platform's awaiting-approval state. Design decision: show such statuses as Posted, because the platform already uses Submitted for awaiting approval.

A **check** has a level: off, inform, warn, ask for a reason, ask for approval, stop. An entity may raise or lower it. Going on despite a check is an override. An override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision MFG-7]

## 2. Concepts and records

| Record | What it represents | Key data | ERPNext name |
|---|---|---|---|
| Bill of materials | Recipe for a quantity of one item | item, quantity, costing basis, totals, default and active flags | BOM |
| Component line | One input | item, quantity, unit, rate, sub BOM, flags | BOM Item (table items) |
| Operation line | One production step on a BOM | operation, workstation, time, batch size, sequence, output item | BOM Operation |
| Secondary line | Further output | type, quantity, valuation type, allocation percentage | BOM Secondary Item |
| Flattened material | Leaf material of a BOM | quantity per unit, rate | BOM Explosion Item |
| Product design | Workspace that generates multi-level BOMs | part tree, operations, materials, revision | BOM Creator (and Item, Operation, Material tables) |
| BOM update run | One replace or recost job | type, status, level, batches | BOM Update Log, BOM Update Batch, BOM Update Tool |
| Sales forecast | Demand estimate by item and period | frequency, periods, rows | Sales Forecast |
| Master schedule | Dated demand with release dates | demand sources, rows with lead time | Master Production Schedule |
| Lead time record | Capacity and days per item | capacity per day, minutes, purchase and buffer days | Item Lead Time |
| Production plan | Turns demand into documents | assembly, sub-assembly and material rows | Production Plan (po_items, sub_assembly_items, mr_items) |
| Work order | Order to make one item | quantity, BOM, warehouses, progress, costs | Work Order (required_items, operations) |
| Job card | Execution of one operation or batch | quantity, time logs, materials, completion | Job Card |
| Operation | A kind of step | default workstation, sub-operations | Operation |
| Routing | Ordered operations | sequence | Routing |
| Workstation, type | Machine or place; its cost template | capacity, hours, cost rows | Workstation, Workstation Type |
| Cost component | Kind of operating cost with account per company | accounts | Workstation Operating Component |
| Plant floor | Named area of workstations | company, warehouse | Plant Floor |
| Downtime | Idle time and reason | times, reason | Downtime Entry |
| Settings | Manufacturing switches | see Settings | Manufacturing Settings |
| Blanket order | Price and quantity agreement | party, period, items | Blanket Order |
| Subcontracting BOM | Finished good to service item | ratio | Subcontracting BOM |
| Subcontracting order | Order on a job worker | lines, service lines, supplied materials | Subcontracting Order |
| Subcontracting receipt | Processed goods received or returned | accepted, rejected, loss, consumption, costs | Subcontracting Receipt |
| Inward order | A customer's job-work order | finished goods, customer materials, percentages | Subcontracting Inward Order |
| Stock movement | Transfer, manufacture, consumption, disassembly, delivery | owned by inventory | Stock Entry |

Main relations:

~~~mermaid
flowchart LR
  D[Design] --> B[BOM]
  F[Forecast] --> M[Master schedule]
  SO[Sales order] --> M
  SO --> P[Production plan]
  B --> P
  P --> W[Work order]
  P --> MR[Material request]
  P --> PO[Subcontract purchase order]
  B --> W
  W --> J[Job card]
  W --> SE[Stock movement]
  J --> SE
  PO --> SC[Subcontracting order]
  J --> PO
  SC --> SR[Subcontracting receipt]
  SR --> PR[Service purchase receipt]
  CSO[Subcontracted sales order] --> IO[Inward order]
  IO --> W
  IO --> SE
~~~

## 3. Lifecycles

Every postable record follows Draft, Posted, Cancelled. Discarding a draft marks it Cancelled. The tables below give the derived statuses.

### BOM

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Posted
  Draft --> Cancelled: discard
  Posted --> Posted: active and default flags, cost refresh
  Posted --> Cancelled: not used elsewhere
~~~

| Transition | Trigger | Checks | Effects |
|---|---|---|---|
| Save | user | validation order, recursion | flattened list and costs rebuilt (E-MFG-BOM-PLAN-153, E-MFG-BOM-PLAN-163) |
| Post | user | operations complete, step outputs | default BOM updated; design node marked (E-MFG-BOM-PLAN-164, E-MFG-BOM-PLAN-167, E-MFG-BOM-PLAN-232) |
| Cancel | user | not used by an active BOM or subcontracting BOM | inactive, not default, default reassigned (E-MFG-BOM-PLAN-166, E-MFG-BOM-PLAN-188, E-MFG-BOM-PLAN-227) |

### Product design

~~~mermaid
stateDiagram-v2
  Draft --> Submitted: post
  Submitted --> InProgress: create BOMs
  InProgress --> Completed
  InProgress --> Failed: all rolled back
  Failed --> InProgress: retry
  Submitted --> Superseded: newer revision posted
  Completed --> Superseded
~~~

Triggers, checks and effects are in MFG-R-022 to MFG-R-026. (E-MFG-BOM-PLAN-291, E-MFG-BOM-PLAN-293, E-MFG-BOM-PLAN-319, E-MFG-BOM-PLAN-323)

### BOM update run

| Transition | Trigger | Checks and effects |
|---|---|---|
| Queued | request or daily job | replacement checks, or, for a cost update, the newest unfinished cost run was not modified today (E-MFG-BOM-PLAN-382, E-MFG-BOM-PLAN-388) |
| In Progress | background job | batches per level (E-MFG-BOM-PLAN-390, E-MFG-BOM-PLAN-391) |
| Completed or Failed | job end or error | error record; no retry (E-MFG-BOM-PLAN-394, E-MFG-BOM-PLAN-407) |

### Sales forecast and master schedule

A forecast starts Planned, becomes MPS Generated while a schedule refers to it, returns to Planned when none does, and is Cancelled on discard or cancel. The schedule itself is not posted. (E-MFG-BOM-PLAN-051, E-MFG-BOM-PLAN-646, E-MFG-BOM-PLAN-653)

### Production plan

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Submitted: post
  Submitted --> MaterialRequested: all material requested
  Submitted --> InProcess: ordered or produced
  MaterialRequested --> InProcess
  InProcess --> Completed
  Submitted --> Closed: by hand
  InProcess --> Closed
  Closed --> Submitted: reopen, status recomputed
  Submitted --> Cancelled
~~~

| Transition | Trigger | Checks | Effects |
|---|---|---|---|
| Post | user | sales order ceiling (a warning by default) [decision SWEEP-R2-2] | reserved quantities, order line planned quantity, links, reservations (E-MFG-BOM-PLAN-485, E-MFG-BOM-PLAN-492) |
| Progress | work orders | none | produced and pending, status (E-MFG-BOM-PLAN-483, E-MFG-BOM-PLAN-484) |
| Close or reopen | user with write permission | posted | reservations released (not restored on reopen) (E-MFG-BOM-PLAN-502) |
| Cancel | user | framework link checks | draft work orders deleted (E-MFG-BOM-PLAN-493) |

### Work order

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> NotStarted: post
  NotStarted --> StockReserved: reservation exists
  NotStarted --> InProcess: material or operation activity
  StockReserved --> InProcess
  InProcess --> Completed: produced plus loss reaches target
  NotStarted --> Stopped
  InProcess --> Stopped
  Stopped --> InProcess: reopen
  Closed --> InProcess: reopen with a reason [decision MFG-R-056]
  InProcess --> Closed
  Stopped --> Closed
  NotStarted --> Cancelled: no posted stock entry
~~~

| Transition | Trigger | Checks | Effects |
|---|---|---|---|
| Post | user | MFG-R-053; plan limit (a warning by default) [decision SWEEP-R2-2] | job cards, quantities, reservations (E-MFG-WO-308, E-MFG-WO-309) |
| Progress | stock movements, job cards | allowances (a warning by default) [decision SWEEP-R2-2] | status and quantities (E-MFG-WO-290, E-MFG-WO-295) |
| Stop | user | write permission, not Closed | planned quantity recomputed; stays Stopped until re-opened (E-MFG-WO-437) [decision MFG-R-056] |
| Reopen | user | write permission; a reason for a Closed order | status derived again, planned quantity recomputed (E-MFG-WO-437); for a Closed order, released reservations and discarded draft cards are not restored, and a plan row taken over its limit is a warning [decision MFG-R-056] |
| Close | user | no in-progress job card | release, discard draft cards (E-MFG-WO-311, E-MFG-WO-442) |
| Cancel | user | not Stopped, no posted stock entry | release, discard draft cards (E-MFG-WO-310) |

### Job card

| Status | When |
|---|---|
| Open | draft, nothing done |
| Partially Transferred, Material Transferred | components moved in part or full |
| Work In Progress | time logged, draft or posted and not yet complete (a posted step-output card also when material moved or transfer is skipped) |
| On Hold | paused |
| Submitted | posted, not yet complete, and none of the states above applies |
| Completed | posted and completed plus loss reaches the quantity to produce; also a posted card without component rows that does not track semi-finished goods |
| Cancelled | cancelled or discarded |

(E-MFG-WO-097, E-MFG-WO-171, E-MFG-WO-172, E-MFG-WO-177, E-MFG-WO-482)

### Subcontracting documents

| Record | States | Derivation |
|---|---|---|
| Subcontracting order | Draft, Open, Partial Material Transferred, Material Transferred, Partially Received, Completed, Closed, Cancelled | received percentage, then material sent (E-SUBCON-172, E-SUBCON-173, E-SUBCON-174) |
| Subcontracting receipt | Draft, Completed, Return, Return Issued, Cancelled | return flag and returned percentage (E-SUBCON-273) |
| Inward order | Draft, Open, Ongoing, Produced, Delivered, Returned, Closed, Cancelled | see MFG-R-113 (E-SUBCON-132) |

A recalculation without an explicit status can move a subcontracting order out of Closed; see the decisions list. (E-SUBCON-132, E-SUBCON-172)

## 4. Requirements


### Bills of material

#### MFG-R-001 BOM header
The system must keep a bill of materials (BOM) as a postable record that names one finished item and the quantity it makes (default 1). Design decision: a zero quantity is a check at level warn by default, not a refusal (MFG-R-006). [decision SWEEP-R2-1] Design decision: a BOM saved with zero quantity has no per-unit cost. Wherever a per-unit figure would use it, the cost shows as not available, and an exception (an item on a list that someone must look at and clear) asks for the quantity. [decision SWEEP-R2-1] The record also names a company, a currency and a conversion rate (default 1, 9 decimals), and at least one component. The item's name and stock unit are copied from the item and are not editable. (E-MFG-BOM-PLAN-003, E-MFG-BOM-PLAN-006, E-MFG-BOM-PLAN-008, E-MFG-BOM-PLAN-191, E-MFG-BOM-PLAN-198)

- A normal BOM is expected to be for a stock item; a phantom BOM (a grouping that is never stocked and is expanded into its parts) for a non-stock item that is not a fixed asset. These two filters exist only in the client in the source. Design decision: the server checks both, at level warn by default, so a BOM that does not match is warned about and can still be saved. An entity may raise the level. [decision MFG-7] (E-MFG-BOM-PLAN-279, E-MFG-BOM-PLAN-072)
- Lifecycle flags `active` and `default` start on, may be changed after posting and are not carried to a copy. (E-MFG-BOM-PLAN-004)

#### MFG-R-002 Component line
Each component line must hold item, quantity, unit, conversion factor (9 decimals), stock quantity, rate in BOM currency, and may hold an operation, a source warehouse, a sub BOM, and the flags: do not explode, supplier sourced, alternative allowed, include in manufacturing. A phantom line must have a sub BOM and is always exploded. (E-MFG-BOM-PLAN-016, E-MFG-BOM-PLAN-017, E-MFG-BOM-PLAN-018, E-MFG-BOM-PLAN-019, E-MFG-BOM-PLAN-178)

- Stock quantity = quantity x conversion factor. (E-MFG-BOM-PLAN-091, E-MFG-BOM-PLAN-193)
- A missing or stale conversion factor is taken from the item. A factor is stale when item or unit changed on a saved line and the factor did not. (E-MFG-BOM-PLAN-152, E-MFG-BOM-PLAN-193, E-MFG-BOM-PLAN-194)
- Quantities in a whole-number unit, both in line unit and stock unit, must be whole. (E-MFG-BOM-PLAN-195)
- Line values that are empty or zero (description, unit, sub BOM, rate, flags, source warehouse defaulting to the BOM's) are filled on save; other values already entered are kept, but the rate of a stock or phantom line is then recosted. A line with no sub BOM that may be exploded takes the item's default BOM. A line not to be exploded has no sub BOM. (E-MFG-BOM-PLAN-175, E-MFG-BOM-PLAN-177, E-MFG-BOM-PLAN-178, E-MFG-BOM-PLAN-216)
- The user must be able to add several component items in one step, each with its quantity. (E-MFG-BOM-PLAN-656)

#### MFG-R-003 Secondary items
A BOM must be able to record further outputs, each typed Co-Product, By-Product, Scrap or Additional Finished Good, with item, unit, conversion factor, quantity, process loss percentage and a valuation type: Valuation Rate (default), % of Component Cost, or Manual. (E-MFG-BOM-PLAN-024, E-MFG-BOM-PLAN-025)

Refusals: the same item twice under one type; the BOM's own finished item under any valuation type other than Valuation Rate; line process loss of 100 percent or more. (E-MFG-BOM-PLAN-160)

#### MFG-R-004 Operations on a BOM
When operations are enabled, each operation line must hold the operation, a workstation or workstation type, a time in minutes above zero, a batch size (at least 1), a sequence number (equal numbers run in parallel), an hour rate and a fixed-time flag (time does not scale with quantity). (E-MFG-BOM-PLAN-020, E-MFG-BOM-PLAN-021, E-MFG-BOM-PLAN-232)

- A posted BOM with operations needs at least one line. (E-MFG-BOM-PLAN-232)
- Choosing a routing replaces the operations with the routing's, ordered by sequence and position; each hour rate is divided by the BOM conversion rate. Routing operations are copied again when there are none, or when the routing changed and the lines were not edited. A disabled routing is refused when it is newly set or changed, and an unchanged one is not rechecked. (E-MFG-BOM-PLAN-174, E-MFG-BOM-PLAN-229, E-MFG-BOM-PLAN-230, E-MFG-BOM-PLAN-231)
- Turning operations on is refused when the manufacturing setting that enables operations and job cards is off, unless the saved record already used them. Without operations the operation lines are emptied and step tracking is turned off. (E-MFG-BOM-PLAN-077, E-MFG-BOM-PLAN-189, E-MFG-BOM-PLAN-190)
- Operations and a finished-goods based operating cost (a fixed cost per BOM quantity) cannot both be chosen. (E-MFG-BOM-PLAN-073)

#### MFG-R-005 Step outputs (semi-finished goods)
A BOM may track semi-finished goods: then every operation must name the item it produces, exactly one operation must be marked final and it must produce the BOM item, and a step without its own BOM must have at least one component linked to it. All problems must be reported together. (E-MFG-BOM-PLAN-156, E-MFG-BOM-PLAN-157, E-MFG-BOM-PLAN-158, E-MFG-BOM-PLAN-159)

- On save, a step with a sub BOM and no output takes that BOM's item. If no step is marked final, the only step producing the BOM item is marked; if none produces it and the last has no output, the last is marked; with several producers none is marked. A final step without an output takes the BOM item. (E-MFG-BOM-PLAN-154, E-MFG-BOM-PLAN-155)
- A step with a sub BOM loads that BOM's materials for the step's output quantity, replacing hand-entered step materials only when the sub BOM of a saved step was changed and its material rows are still the same rows as last saved. (E-MFG-BOM-PLAN-202, E-MFG-BOM-PLAN-203)
- The missing-material check applies to posted BOMs. (E-MFG-BOM-PLAN-156)
- The save is refused when a step sub BOM whose materials are to be loaded is not a posted BOM of the step's output item. (E-MFG-BOM-PLAN-202, E-MFG-BOM-PLAN-206)

#### MFG-R-006 BOM validation
Saving must refuse: no company; missing item; no components; a component quantity below zero; a sub BOM in another currency; a sub BOM that is not posted; a sub BOM that does not make the line item or its template; a component that is a fixed asset; fractional quantities in whole-number units. Referenced sub BOMs must be posted when the BOM is turned active. Design decision: a zero BOM or component quantity, an inactive sub BOM (also when the BOM is turned active) and a disabled finished, component, secondary or step output item are each a check at level warn by default, not a refusal. An entity may raise or lower the level. Going on is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision SWEEP-R2-1] (E-MFG-BOM-PLAN-153, E-MFG-BOM-PLAN-179, E-MFG-BOM-PLAN-191, E-MFG-BOM-PLAN-195, E-MFG-BOM-PLAN-198, E-MFG-BOM-PLAN-199, E-MFG-BOM-PLAN-226, E-MFG-BOM-PLAN-249)

- Saving also refuses a disabled unit used on any child line, as line unit or stock unit. (E-MFG-BOM-PLAN-657)

#### MFG-R-007 No recursion
Across a BOM and every sub BOM reachable from it, no line may use this BOM as a sub BOM, or use this BOM's item with a sub BOM. The finished item may appear as a plain raw material. The refusal is a distinct error and, when the conflict is another BOM of the same item, suggests not exploding that line. (E-MFG-BOM-PLAN-200, E-MFG-BOM-PLAN-201)

- The check runs when the BOM is saved, not on changes made after posting. (E-MFG-BOM-PLAN-200)

#### MFG-R-008 Default BOM and deactivation
An item must have at most one default BOM. A default active BOM clears the other defaults and is recorded on the item. An active posted BOM of an item that has no default becomes the default. When the item's default BOM loses the flag, the newest other active posted BOM is promoted, or the item has none. Clearing the flag alone on an active posted BOM of an item that has no other posted default BOM (active or not) sets it again. (E-MFG-BOM-PLAN-092, E-MFG-BOM-PLAN-187, E-MFG-BOM-PLAN-188)

Refusals: deactivating or cancelling a BOM that is a sub BOM (on a component or operation) of an active posted BOM, or the finished-good BOM of an active subcontracting BOM. (E-MFG-BOM-PLAN-166, E-MFG-BOM-PLAN-227)

#### MFG-R-009 BOM naming, copying, amendment and access
The BOM number must be derived from document type, item and a three-digit index (001 when that name is free, otherwise one above the highest existing), limited to 140 characters (the item code is cut to fit), and unique; a cut name that collides is rebuilt without the cut. A new version is a copy. Manufacturing manager and user may create, change and post BOMs; purchase and stock roles may read; sales and maintenance roles may only select. (E-MFG-BOM-PLAN-002, E-MFG-BOM-PLAN-080, E-MFG-BOM-PLAN-148, E-MFG-BOM-PLAN-149, E-MFG-BOM-PLAN-150)

#### MFG-R-010 Variant BOMs
From a posted template BOM the user must be able to derive an unsaved BOM for a variant: template component lines are omitted and each is replaced by a chosen variant whose quantity is the per-unit quantity entered times the source BOM quantity. Every template line needs a variant chosen. (E-MFG-BOM-PLAN-280, E-MFG-BOM-PLAN-281, E-MFG-BOM-PLAN-083)

- Component lines copied from the template BOM do not keep their sub BOM. (E-MFG-BOM-PLAN-280)

### Explosion and tree

#### MFG-R-011 Flattened material list
For every BOM the system must maintain a flattened list of leaf materials, rebuilt on save: a line with a sub BOM contributes that sub BOM's flattened materials scaled per good unit, otherwise the line itself at its rate per stock unit. Lines are merged by item (and operation where present), quantities added and rates weighted by quantity. (E-MFG-BOM-PLAN-221, E-MFG-BOM-PLAN-222, E-MFG-BOM-PLAN-223, E-MFG-BOM-PLAN-224, E-MFG-BOM-PLAN-225)

Calculation:
- Good quantity of a BOM = quantity - process loss quantity; if that is not positive, the quantity, or 1. Design decision: for a BOM saved with zero quantity this fallback does not produce a per-unit cost (MFG-R-001). [decision SWEEP-R2-1] A phantom sub BOM ignores its process loss when spread. (E-MFG-BOM-PLAN-286)
- Child quantity = child stock quantity / child good quantity x quantity required. (E-MFG-BOM-PLAN-223)
- Merged rate = (q1 x r1 + q2 x r2) / (q1 + q2). (E-MFG-BOM-PLAN-224)
- A sub BOM that is not posted contributes no materials. Each flattened line stores amount = quantity x rate and quantity consumed per unit = quantity / BOM quantity (not the good quantity). (E-MFG-BOM-PLAN-223, E-MFG-BOM-PLAN-225)

#### MFG-R-012 Tree and comparison
The system must show a BOM as a tree (per-unit quantity = stock quantity / parent good quantity, the top BOM dividing by its own quantity, multiplied down the levels) and compare two different BOMs the user may read, listing changed header values and added, removed and changed lines of the operation, component, secondary and flattened tables. Rows are matched by item (operations by operation); identical rows are paired first. (E-MFG-BOM-PLAN-145, E-MFG-BOM-PLAN-146, E-MFG-BOM-PLAN-276, E-MFG-BOM-PLAN-277)

### BOM costing

#### MFG-R-013 Component rate
The rate of a component must be chosen in this order, then divided by the BOM conversion rate: (E-MFG-BOM-PLAN-180, E-MFG-BOM-PLAN-219, E-MFG-BOM-PLAN-236, E-MFG-BOM-PLAN-237, E-MFG-BOM-PLAN-239, E-MFG-BOM-PLAN-240)

1. Zero for a customer-provided or supplier-sourced item.
2. The sub BOM's unit cost x conversion factor, when the BOM takes sub-assembly cost as rate (default on, E-MFG-BOM-PLAN-005) or the line is phantom.
3. By the BOM's costing basis: Valuation Rate (default), Last Purchase Rate, or Price List (times the price list exchange rate; a price list is then mandatory). A valuation or last purchase rate is per stock unit and is multiplied by the line's conversion factor.

Valuation Rate = total stock value / total actual quantity over the company's warehouses (restricted to the source warehouse, or to the given warehouse when warehouse-based rating is asked for); if that is zero or less, the latest positive stock ledger valuation of the company; if still zero, the item's valuation rate. A price-list rate that is zero raises a not-found notice (the other bases only when the caller asks for notices) and does not block the save. (E-MFG-BOM-PLAN-181, E-MFG-BOM-PLAN-239, E-MFG-BOM-PLAN-240)

Price List: the buying price valid today for the line quantity and unit, the item's own else its template's. With no price for that unit, the stock-unit price x conversion factor (not multiplied when the list is not unit-dependent). A price found as zero is replaced by the last purchase price unless the buying setting turns that off. (E-MFG-BOM-PLAN-237)

When the BOM is costed on save only stock and phantom lines get a fresh rate; other lines keep the entered rate, even when supplier sourced. (E-MFG-BOM-PLAN-216)

#### MFG-R-014 Exchange rates
In company currency the conversion rate is 1. Otherwise a rate of 1, of zero or less, or left stale by a currency change is replaced by the buying exchange rate. With the Price List basis the price list currency must be the BOM currency or the company currency. (E-MFG-BOM-PLAN-192, E-MFG-BOM-PLAN-196, E-MFG-BOM-PLAN-197)

- Conversion rate of the price list: 1 with the Valuation Rate or Last Purchase Rate basis, and for a price list in company currency; the BOM rate for a price list in BOM currency; otherwise the buying exchange rate, keeping the old value if there is none. (E-MFG-BOM-PLAN-197)

#### MFG-R-015 Operating cost of a BOM
Operation cost = hour rate x minutes / 60. The unit cost is that divided by batch size (1 if none). A line that is not fixed-time and that either is costed by BOM quantity or has an operation that creates job cards by batch size contributes unit cost x BOM quantity; others contribute their own cost. The company-currency value is rounded. (E-MFG-BOM-PLAN-210, E-MFG-BOM-PLAN-212, E-MFG-BOM-PLAN-214)

- Hour rate = workstation hour rate (the workstation type's only when the line names no workstation) / conversion rate. A rate already stored is rescaled so the company value is unchanged when only the conversion rate changes. (E-MFG-BOM-PLAN-213, E-MFG-BOM-PLAN-215)
- With finished-goods based costing and no operations: operating cost = BOM quantity x cost per BOM quantity. (E-MFG-BOM-PLAN-211)

#### MFG-R-016 Secondary item cost and allocation
Valuation Rate and Manual lines must keep their own cost; percentage lines share what is left of raw material cost after those own costs; the finished good keeps the rest. (E-MFG-BOM-PLAN-096, E-MFG-BOM-PLAN-168, E-MFG-BOM-PLAN-217, E-MFG-BOM-PLAN-218)

- Valuation Rate line: cost = round(valuation rate x (stock quantity - loss)), loss = min(round(stock quantity x percentage / 100), stock quantity), with the valuation rate read at the BOM's default target warehouse when set. (E-MFG-BOM-PLAN-218, E-MFG-BOM-PLAN-219, E-MFG-BOM-PLAN-285)
- Percentage line: cost = round((raw material cost - own costs) x allocation percentage / 100). (E-MFG-BOM-PLAN-096, E-MFG-BOM-PLAN-217)
- Finished good percentage = round(100 - sum of line percentages). (E-MFG-BOM-PLAN-168)

Refusals: total secondary cost above raw material cost; finished good percentage plus line percentages not equal to 100 after rounding. (E-MFG-BOM-PLAN-169, E-MFG-BOM-PLAN-170)

- Line percentages that together exceed 100 are not caught by this check: the finished good percentage goes negative. (E-MFG-BOM-PLAN-170)
- A warehouse given for this valuation limits only the stock balance step; the fallback rates are never limited to it, and with no warehouse all company warehouses count. (E-MFG-BOM-PLAN-661)

#### MFG-R-017 Totals
BOM total cost = operating cost + raw material cost - secondary item cost, held in BOM and company currency and recomputed on save and when operation or component lines are removed. Component amount = rounded rate x rounded quantity; consumed per unit = stock quantity / BOM quantity. (E-MFG-BOM-PLAN-095, E-MFG-BOM-PLAN-097, E-MFG-BOM-PLAN-209, E-MFG-BOM-PLAN-216)

#### MFG-R-018 Process loss on a BOM
Loss quantity = round(BOM quantity x loss percentage / 100). The percentage may not exceed 100, and a whole-number stock unit may not have a fractional loss. (E-MFG-BOM-PLAN-233, E-MFG-BOM-PLAN-234)

#### MFG-R-019 Cost refresh
A user with write permission must be able to recost a BOM; cancelled BOMs are skipped, posted ones may change, and when a total changes every posted BOM using it as a sub BOM is recosted in turn. (E-MFG-BOM-PLAN-182, E-MFG-BOM-PLAN-183, E-MFG-BOM-PLAN-184)

- A cost refresh does not rerun the secondary cost and allocation checks of saving. (E-MFG-BOM-PLAN-183)

#### MFG-R-020 Replace a BOM everywhere
An authorised user must be able to replace one BOM by another in all non-cancelled component and operation references, then rebuild and recost every ancestor, children before parents. (E-MFG-BOM-PLAN-396, E-MFG-BOM-PLAN-398, E-MFG-BOM-PLAN-399, E-MFG-BOM-PLAN-400, E-MFG-BOM-PLAN-401, E-MFG-BOM-PLAN-408)

Refusals: either name missing; same BOM; different item; new BOM not posted and active; company or currency differ; current BOM used on an operation of a non-cancelled BOM that tracks semi-finished goods; no write permission on the current BOM or on any ancestor of either BOM; no read permission on the new BOM; a recursion among ancestors. (E-MFG-BOM-PLAN-384, E-MFG-BOM-PLAN-385, E-MFG-BOM-PLAN-386, E-MFG-BOM-PLAN-387, E-MFG-BOM-PLAN-398, E-MFG-BOM-PLAN-408)

- Posted ancestors are updated too; workstation hour rates are not refreshed in this recost, and each ancestor gets a version record naming the update run. (E-MFG-BOM-PLAN-396)
- A new BOM that already contains a parent of the current BOM is not detected when the replacement is requested; the run finds the recursion after repointing and fails. (E-MFG-BOM-PLAN-396)

#### MFG-R-021 Bulk cost update
The system must recost all BOMs on request, and daily when the setting is on. It must work level by level from leaf BOMs (posted, active, no active posted child), starting a parent only when all its children are done. Each run is a logged job with status Queued, In Progress, Completed, Failed or Cancelled; a failure marks it Failed with an error record. (E-MFG-BOM-PLAN-391, E-MFG-BOM-PLAN-403, E-MFG-BOM-PLAN-404, E-MFG-BOM-PLAN-407, E-MFG-BOM-PLAN-410, E-MFG-BOM-PLAN-042)

- A new run is refused while the most recently created queued or running run (a saved, unposted run counts as queued) was modified today (one last modified earlier does not block); the daily run starts a new one when there is no open run or the newest open run was created more than 10 days ago. (E-MFG-BOM-PLAN-388, E-MFG-BOM-PLAN-410, E-MFG-BOM-PLAN-411)
- Batches hold at most 7000 BOMs and may run in parallel within a level. (E-MFG-BOM-PLAN-392)
- A run requested by hand goes through the same in-progress test, covers all BOMs and does not depend on the daily-update setting. (E-MFG-BOM-PLAN-667)

### Design workspace (BOM Creator)

#### MFG-R-022 Design record
The system must let a user build a multi-level product as one design: finished item, finished quantity, company, currency, costing basis, optional routing, a tree of part rows (part number, name, item, quantity, unit, phantom, exclude, do not explode, supplier sourced, source CAD File or Manual), and optionally operation and material tables. Status is Draft, Submitted, In Progress, Completed, Failed, Superseded or Cancelled. (E-MFG-BOM-PLAN-029, E-MFG-BOM-PLAN-031, E-MFG-BOM-PLAN-032, E-MFG-BOM-PLAN-034, E-MFG-BOM-PLAN-036, E-MFG-BOM-PLAN-037, E-MFG-BOM-PLAN-038, E-MFG-BOM-PLAN-039, E-MFG-BOM-PLAN-040, E-MFG-BOM-PLAN-293)

Status is derived in this order: draft; cancelled; Superseded if a posted revision exists; Completed if every needed BOM exists; otherwise a stored In Progress or Failed; otherwise Submitted. (E-MFG-BOM-PLAN-293, E-MFG-BOM-PLAN-337)

- The finished quantity is what the finished BOM makes, while part quantities are per one finished good. (E-MFG-BOM-PLAN-032)

#### MFG-R-023 Import from CAD or CSV
The system must import a STEP or CSV file into the part tree, keeping hand-added rows and the user's item mappings across re-import by matching parts on their path (the chain of part numbers from the top, with an occurrence number for repeated siblings). A quantity the user changed is kept. A hand-added row whose parent is gone is dropped with a warning, together with its descendants. (E-MFG-BOM-PLAN-300, E-MFG-BOM-PLAN-301, E-MFG-BOM-PLAN-302, E-MFG-BOM-PLAN-303, E-MFG-BOM-PLAN-304, E-MFG-BOM-PLAN-305, E-MFG-BOM-PLAN-325, E-MFG-BOM-PLAN-326, E-MFG-BOM-PLAN-327, E-MFG-BOM-PLAN-353)

Refusals: unreadable or unsupported file; a CSV file with fewer than two rows or without the required columns; a level that is below 1 or skips a level; a damaged STEP file; no product structure; a self-containing assembly; more than 5,000 expanded parts; a row with neither part number nor item, or pointing to a parent that does not exist. (E-MFG-BOM-PLAN-300, E-MFG-BOM-PLAN-325, E-MFG-BOM-PLAN-327, E-MFG-BOM-PLAN-328, E-MFG-BOM-PLAN-332)

- In a CSV file an empty, zero or unreadable quantity becomes 1. (E-MFG-BOM-PLAN-326)
- On re-import, operation and material rows follow their parts; rows that refer to a part no longer present are deleted with a warning. (E-MFG-BOM-PLAN-353)

#### MFG-R-024 Matching parts to items
For unmapped parts the system must suggest items: a certain match (score 100) from an earlier design or an item code equal to the part number (or the only item code matching it when case and punctuation are ignored); otherwise a similarity score on code, name or description. Nothing is suggested when the best score is below 70; one is preselected only when it scores at least 90 and no other ties it. Differing numbers in the two strings, and description-only matches, cap the score below 90. The user confirms before an item is assigned, and missing items can be created in bulk with the needed permissions. (E-MFG-BOM-PLAN-140, E-MFG-BOM-PLAN-362, E-MFG-BOM-PLAN-363, E-MFG-BOM-PLAN-364, E-MFG-BOM-PLAN-365, E-MFG-BOM-PLAN-366, E-MFG-BOM-PLAN-367, E-MFG-BOM-PLAN-368, E-MFG-BOM-PLAN-317, E-MFG-BOM-PLAN-318, E-MFG-BOM-PLAN-123)

- Bulk creation reuses an existing item whose code equals the part number instead of creating one; the source does not exclude a disabled item here. (E-MFG-BOM-PLAN-317)

#### MFG-R-025 Generating BOMs from a design
The system must check the whole design first and report all problems together, then create and post BOMs bottom-up, reusing a BOM already generated from this design for the same item. Creation must be all or nothing: on any error nothing is kept and the design is marked Failed with the error. It runs as a background job, only for a posted design that is not Superseded or Completed and has no job queued or running, and only for a user who may post both designs and BOMs. (E-MFG-BOM-PLAN-319, E-MFG-BOM-PLAN-322, E-MFG-BOM-PLAN-323, E-MFG-BOM-PLAN-335, E-MFG-BOM-PLAN-336, E-MFG-BOM-PLAN-340)

Problems that stop creation include: unmapped finished good or used part; no materials (in the operation plan: neither materials nor operations); two assemblies mapped to one item (in the part tree only when their materials differ; in the operation plan in any case); a part mapped to the item of one of its ancestors; sibling rows sharing an item when either has children; an operation without workstation type, positive time or (when producing an item at each operation, and not last) output item; a dependency loop. (E-MFG-BOM-PLAN-346, E-MFG-BOM-PLAN-347, E-MFG-BOM-PLAN-348, E-MFG-BOM-PLAN-355, E-MFG-BOM-PLAN-356, E-MFG-BOM-PLAN-357, E-MFG-BOM-PLAN-358)

- A Completed design (every needed BOM already exists) is refused until those BOMs are cancelled; when only some exist, they are reused. (E-MFG-BOM-PLAN-322, E-MFG-BOM-PLAN-336, E-MFG-BOM-PLAN-337)

#### MFG-R-026 Design revisions
A posted design may be changed only while its status is Submitted or Failed, and imported CAD parts may never be removed. Later changes need a new revision (only from a submitted design, and at most one draft or submitted revision of it), which marks parts Added or Quantity Changed against the previous one. (E-MFG-BOM-PLAN-309, E-MFG-BOM-PLAN-310, E-MFG-BOM-PLAN-311, E-MFG-BOM-PLAN-312, E-MFG-BOM-PLAN-313)

- A new revision that has a design file imports that file again when it is created, so file parts removed before posting come back. (E-MFG-BOM-PLAN-663)

#### MFG-R-027 Design costing
Saving a design must recompute exchange rates, unit factors and an estimated raw material cost rolled up the part tree (the sum of the child costs x the row's unit factor, else the sub BOM cost per good unit x unit factor / design conversion rate when the part is to be exploded and is not supplier sourced, else a looked-up rate), times the design quantity (1 if empty). For a design that produces an item at each operation, this cost is then replaced by the cost of the operation plan materials. Operation costs are not included. (E-MFG-BOM-PLAN-369, E-MFG-BOM-PLAN-370, E-MFG-BOM-PLAN-371, E-MFG-BOM-PLAN-372, E-MFG-BOM-PLAN-373, E-MFG-BOM-PLAN-374, E-MFG-BOM-PLAN-375, E-MFG-BOM-PLAN-376, E-MFG-BOM-PLAN-378, E-MFG-BOM-PLAN-379)

- Rows under an unmapped or excluded assembly add nothing. (E-MFG-BOM-PLAN-373)
- Costing by price list without a buying price list is refused. (E-MFG-BOM-PLAN-376, E-MFG-BOM-PLAN-237)

### Demand forecast and master schedule

#### MFG-R-028 Sales forecast
A sales forecast must hold company, a group warehouse of that company, selected stock items, a from date (default today), a number of periods above zero (default 6), a frequency (Weekly or Monthly, default Monthly) and demand rows, each of which needs a quantity (a forecast with no demand rows is accepted). It is Planned, MPS Generated or Cancelled. Generating demand replaces all rows with one per item and period, delivery date = from date + i months or weeks, quantity 1 as a placeholder. No delivery date may precede the from date. (E-MFG-BOM-PLAN-066, E-MFG-BOM-PLAN-067, E-MFG-BOM-PLAN-641, E-MFG-BOM-PLAN-642, E-MFG-BOM-PLAN-643, E-MFG-BOM-PLAN-644, E-MFG-BOM-PLAN-645, E-MFG-BOM-PLAN-646, E-MFG-BOM-PLAN-647, E-MFG-BOM-PLAN-648, E-MFG-BOM-PLAN-649)

- Demand is expected to be generated on a draft forecast. In the source only the button enforces this. Design decision: the server checks it, at level warn by default, and an entity may raise it. A user who goes on for a posted forecast gets the new rows in a new version of the forecast (an amendment); the posted version is not edited. [decision MFG-R-028] [decision MFG-7] (E-MFG-BOM-PLAN-649)

#### MFG-R-029 Master production schedule
A schedule must collect dated demand from sales order lines, listed material requests and optionally one sales forecast (each forecast used by at most one schedule, same company). (E-MFG-BOM-PLAN-414, E-MFG-BOM-PLAN-415, E-MFG-BOM-PLAN-416, E-MFG-BOM-PLAN-417, E-MFG-BOM-PLAN-425, E-MFG-BOM-PLAN-651, E-MFG-BOM-PLAN-652)

- Sales order demand = (ordered - delivered) x conversion factor on open orders of the company; a line with delivery schedule entries is represented only by those entries, with delivered quantity consumed earliest first. An empty order list means all open orders. (E-MFG-BOM-PLAN-428, E-MFG-BOM-PLAN-429, E-MFG-BOM-PLAN-430, E-MFG-BOM-PLAN-447)
- Material request demand = stock quantity - ordered quantity, only for the requests listed on the schedule. (E-MFG-BOM-PLAN-426)
- Both date bounds are inclusive. Lines are summed by item, delivery date and warehouse. (E-MFG-BOM-PLAN-431, E-MFG-BOM-PLAN-432)
- The items of a schedule hold actual demand only; the forecast is applied by the requirements planning calculation. (E-MFG-BOM-PLAN-652)
- Refused on save: a stock item row whose unit has no conversion factor; a row BOM that is not active, not posted, or not for the item or its template. (E-MFG-BOM-PLAN-415)
- A schedule is made from a sales forecast only when the forecast is posted and its status is Planned. (E-MFG-BOM-PLAN-651)
- When the schedule lists selected items, only order and request lines for those items are taken. (E-MFG-BOM-PLAN-426, E-MFG-BOM-PLAN-429)
- Order demand and request demand are added without netting one against the other, and neither is limited to the schedule's warehouse. (E-MFG-BOM-PLAN-425)
- A schedule made from a forecast selects the items of the forecast's demand rows, ends at the latest end of their forecast periods and is filled with actual demand. (E-MFG-BOM-PLAN-652)

#### MFG-R-030 Lead time and release date
Release date = delivery date - cumulative lead time rounded up to whole days (calendar days; it may fall in the past). Cumulative lead time = the item's own lead time + the largest cumulative lead time among its BOM components, each timed for the parent quantity x its quantity per unit. (E-MFG-BOM-PLAN-424, E-MFG-BOM-PLAN-433, E-MFG-BOM-PLAN-442, E-MFG-BOM-PLAN-443, E-MFG-BOM-PLAN-444, E-MFG-BOM-PLAN-445)

- Own lead time = (days to make, or purchase time) + buffer time; zero when the item has no lead-time record.
- Days to make = quantity / daily capacity; else time per unit x quantity / (working minutes per day x workstations); zero when neither a capacity nor a time is recorded.
- Working minutes per day = shifts (1) x hours per shift (8) x 60.

Architecture-neutral requirement: the lead-time walk must guard against cycles; the source walk has no guard of its own. (E-MFG-BOM-PLAN-424)

- Saving a schedule does not recompute a row's release date after its delivery date is changed by hand. (E-MFG-BOM-PLAN-433)

### Production plan

#### MFG-R-031 Plan record and demand
A production plan must hold company, posting date, a demand source (sales orders or material requests), assembly rows, sub-assembly rows, raw material rows, warehouses and the options in the settings table. (E-MFG-BOM-PLAN-058, E-MFG-BOM-PLAN-059, E-MFG-BOM-PLAN-060, E-MFG-BOM-PLAN-061, E-MFG-BOM-PLAN-062, E-MFG-BOM-PLAN-063, E-MFG-BOM-PLAN-064)

- Sales order demand per line: pending = max(min(Q - max(work ordered, delivered x factor + own reserved output), Q - already planned), 0), where Q = stock quantity less reservations not from this line's own production. (E-MFG-BOM-PLAN-474, E-MFG-BOM-PLAN-475, E-MFG-BOM-PLAN-539)
- Product bundle lines are planned by component, scaled by components per bundle: pending = packed quantity - max(work ordered x per bundle, delivered x per bundle + reserved), and the rows of one component on a line together get no more than packed total - on posted plans - reservations not from work order output. (E-MFG-BOM-PLAN-476, E-MFG-BOM-PLAN-477)
- Material request demand: pending = max(min(stock quantity - ordered, stock quantity - already on posted plans), 0). (E-MFG-BOM-PLAN-478)
- The BOM is the line's BOM, else the item default; lines with neither are skipped. With consolidation on, lines sharing a BOM become one row with reference rows back to the order lines. (E-MFG-BOM-PLAN-479, E-MFG-BOM-PLAN-480, E-MFG-BOM-PLAN-481)
- Fetching demand with no sales order (or material request) listed is refused. Order and request lines are fetched only for items with an active BOM (for an order line the template's BOM also qualifies, for a request line only the item's own). (E-MFG-BOM-PLAN-474, E-MFG-BOM-PLAN-478)

#### MFG-R-032 Plan validation
Saving a plan must refuse: a disabled unit; a fractional planned quantity in a whole-number unit; a template item; a row without BOM or planned quantity; a BOM that is not active, posted and for the item or its template; a warehouse of another company; a group warehouse for materials that is not a group of the company, or a receiving warehouse not a leaf inside it. (E-MFG-BOM-PLAN-451, E-MFG-BOM-PLAN-453, E-MFG-BOM-PLAN-454, E-MFG-BOM-PLAN-462, E-MFG-BOM-PLAN-463)

#### MFG-R-033 Sales order ceiling
Design decision: posting a plan with a planned quantity above what is left on the order line is a check at level warn by default, not a refusal; an entity may raise or lower it, and going on is recorded and shown on the exception list. What is left is round(stock quantity x (1 + over-production percentage / 100) - counted reservations - quantity on other posted plans). Bundle components are checked the same way. [decision SWEEP-R2-2] (E-MFG-BOM-PLAN-485, E-MFG-BOM-PLAN-486, E-MFG-BOM-PLAN-487, E-MFG-BOM-PLAN-547)

Consolidated rows are split over their order lines in order, each up to its own quantity, any excess to the first. (E-MFG-BOM-PLAN-491, E-MFG-BOM-PLAN-551)

- The check does not deduct delivered or work-ordered quantity. A consolidated row built from several order lines carries no sales order and is not limited by it. (E-MFG-BOM-PLAN-486, E-MFG-BOM-PLAN-480)

#### MFG-R-034 Sub-assembly explosion
The system must explode each assembly row level by level, only following lines that have a sub BOM, starting from the planned quantity (grossed up for BOM loss when loss is considered, and then rounded up for a whole-number stock unit). (E-MFG-BOM-PLAN-529, E-MFG-BOM-PLAN-530, E-MFG-BOM-PLAN-531, E-MFG-BOM-PLAN-532, E-MFG-BOM-PLAN-533, E-MFG-BOM-PLAN-534, E-MFG-BOM-PLAN-535)

- Required = line stock quantity / parent BOM quantity x quantity to produce.
- When stock netting is on (default, E-MFG-BOM-PLAN-061), projected stock of the sub-assembly warehouse and below is consumed once across all rows; a negative figure does not raise the need. The netted need of a row is rounded up to a whole number for whole-number stock units, and its children are expanded from that figure (grossed up again for the row's BOM loss when loss is considered). (E-MFG-BOM-PLAN-534)
- A phantom line yields no row but its children are expanded.
- Each row gets a manufacturing type: In House, Subcontract (default for a subcontracted item) or Material Request, and a default supplier for subcontract rows. (E-MFG-BOM-PLAN-536, E-MFG-BOM-PLAN-535, E-MFG-REST-034)
- Optional consolidation merges rows of the same item, warehouse, BOM and type. (E-MFG-BOM-PLAN-537)
- A BOM that tracks semi-finished goods is skipped with a notice, and netting needs a sub-assembly warehouse. (E-MFG-BOM-PLAN-529)

#### MFG-R-035 Raw material requirement
The system must compute raw material rows from the assembly and planned sub-assembly rows, either from the flattened list or level by level, respecting the include options and grossing up for sub BOM loss where the plan considers loss. Phantom items never appear. (E-MFG-BOM-PLAN-591, E-MFG-BOM-PLAN-598, E-MFG-BOM-PLAN-562, E-MFG-BOM-PLAN-563, E-MFG-BOM-PLAN-565)

- Sub-assembly rows of type Material Request are added as further demand lines. Refused: a raw material group warehouse without a receiving warehouse; no demand line that names an item. (E-MFG-BOM-PLAN-591)
- One demand line naming an item is enough to pass that test; a line with neither a BOM nor an item then adds nothing and raises no message. (E-MFG-BOM-PLAN-677)

#### MFG-R-036 Shortage, unit and minimum order quantity
Per material, in order: (E-MFG-BOM-PLAN-569, E-MFG-BOM-PLAN-567, E-MFG-BOM-PLAN-570, E-MFG-BOM-PLAN-571, E-MFG-BOM-PLAN-572, E-MFG-BOM-PLAN-579, E-MFG-BOM-PLAN-580)

1. available = projected stock (only when the plan considers it; not below 0) - already used by earlier rows.
2. shortage = max(0, required - (available - safety stock)); safety stock only when included; used += required - shortage.
3. Convert to the purchase unit only for Purchase type items with a purchase unit that differs from the stock unit (E-MFG-BOM-PLAN-566). Apply the minimum order quantity (when enabled) as a floor of min(minimum, required) against unit rounding; it is not applied here when transfers from other warehouses will follow.
4. Round up in whole-number units; if that would give a fractional quantity in a whole-number stock unit, express the row in stock units, rounded up.

A missing conversion factor between stock and purchase unit is refused, except when quantities are shown in stock units for the download. (E-MFG-BOM-PLAN-570)

#### MFG-R-037 Minimum order across sales orders
When minimum order quantity is considered, it must also be applied per item, warehouse, request type and supplier across sales orders processed in name order, carrying the surplus bought for one order to the next. Only Purchase and Subcontracting rows with a positive quantity take part. (E-MFG-BOM-PLAN-573, E-MFG-BOM-PLAN-574, E-MFG-BOM-PLAN-575, E-MFG-BOM-PLAN-576, E-MFG-BOM-PLAN-577)

- Per order, earlier surplus reduces its rows first; if the need left is above zero but below the highest minimum of those rows, the first row with a positive quantity is raised by the difference. (E-MFG-BOM-PLAN-576, E-MFG-BOM-PLAN-577)

#### MFG-R-038 Transfers before buying
The planner may name source warehouses. Stock is taken from them and their child warehouses, one location after another (the order in which they were named is not kept), never from the receiving warehouse, producing Material Transfer rows; the remainder stays a request of the original type. The gross BOM quantity is shared over the split rows so reservation counts the need once. (E-MFG-BOM-PLAN-593, E-MFG-BOM-PLAN-602, E-MFG-BOM-PLAN-603, E-MFG-BOM-PLAN-605, E-MFG-BOM-PLAN-606, E-MFG-BOM-PLAN-607, E-MFG-BOM-PLAN-608)

- Transfers are planned only when the plan considers projected stock, or for the download. (E-MFG-BOM-PLAN-602)

#### MFG-R-039 Plan status
The status must be: Draft, Submitted or Cancelled from the document; In Process or Completed once something is produced; Material Requested when every material row with a quantity is fully requested; In Process when any assembly or sub-assembly row has an ordered quantity (this overrides Material Requested). Completed means every assembly row has planned - produced below 0.000001 and every posted Work Order not Closed or Stopped is Completed. Closed is set by hand on a posted plan with write permission, releases untouched reservations, and can be reopened (which does not recreate them). Closed or completed plans create no new documents. (E-MFG-BOM-PLAN-502, E-MFG-BOM-PLAN-503, E-MFG-BOM-PLAN-538, E-MFG-BOM-PLAN-505, E-MFG-BOM-PLAN-506, E-MFG-BOM-PLAN-511, E-MFG-BOM-PLAN-538)

#### MFG-R-040 Work orders from a plan
From a posted plan the system must create draft work orders for assembly and in-house sub-assembly rows for the pending quantity only, with company default warehouses where the row has none, with multi-level explosion off on every assembly-row order when the plan has any sub-assembly rows, and always off on sub-assembly orders. (E-MFG-BOM-PLAN-520, E-MFG-BOM-PLAN-513, E-MFG-BOM-PLAN-514, E-MFG-BOM-PLAN-520, E-MFG-BOM-PLAN-610)

Design decision: the server checks for an unposted plan, at level warn by default, so creation from such a plan is warned about and can go on; an entity may raise the level. [decision MFG-7] A work order that cannot be created must be reported. The source relies on the screen for the plan state and silently drops over-production errors. (E-MFG-BOM-PLAN-510, E-MFG-BOM-PLAN-520)

- Creation is refused for a closed or completed plan. Rows with no quantity to make are skipped, and each order takes the plan's reserve-stock option. (E-MFG-BOM-PLAN-510, E-MFG-BOM-PLAN-520)

#### MFG-R-041 Subcontract orders from a plan
Subcontract rows must be grouped by supplier into draft subcontracted purchase orders, each line carrying finished good, quantity (grossed up for loss, rounded up for whole-number units), warehouse and plan links, with the service item and quantity (= finished quantity x factor) from the active subcontracting BOM. Quantities already on draft or posted purchase orders are netted off. (E-MFG-BOM-PLAN-515, E-MFG-BOM-PLAN-516, E-MFG-BOM-PLAN-517, E-MFG-BOM-PLAN-518, E-MFG-BOM-PLAN-623)

- A finished good with no active subcontracting BOM still gets an order line, without a service item and with the quantity copied from the plan row. (E-MFG-BOM-PLAN-518)

#### MFG-R-042 Material requests from a plan
The system must create one material request per sales order and request type from the stored plan. Open quantity = required - requested - draft request quantity in row units, rounded up for whole-number units. Refuse: an unsaved, closed or completed plan; a group warehouse; a Subcontracting row for an item not marked subcontracted. Design decision: raising requests from a plan that is not posted, which in the source only the screen prevents, is a check on the server at level warn by default. [decision MFG-7] (E-MFG-BOM-PLAN-522, E-MFG-BOM-PLAN-523, E-MFG-BOM-PLAN-524, E-MFG-BOM-PLAN-525, E-MFG-BOM-PLAN-526, E-MFG-BOM-PLAN-527, E-MFG-BOM-PLAN-528)

#### MFG-R-043 Limit of work orders against a plan row
The system must serialise all changes to the work orders of one plan row and check each work order against the row's limit. Design decision: a work order that would take the row over its limit gets a check at level warn by default, not a refusal. An entity may raise or lower it, and going on is recorded and shown on the exception list. [decision SWEEP-R2-2] The same applies when re-opening a Closed order takes the row over its limit. [decision MFG-R-056] (E-MFG-BOM-PLAN-622, E-MFG-BOM-PLAN-623, E-MFG-BOM-PLAN-624, E-MFG-BOM-PLAN-625, E-MFG-BOM-PLAN-626, E-MFG-BOM-PLAN-627, E-MFG-BOM-PLAN-628, E-MFG-BOM-PLAN-629)

- order quantity = row quantity / (1 - L/100), L the planned loss percentage (100 or more counts as 0), rounded up for whole units when L is above 0.
- a work order's committed quantity = max(0, produced, (quantity - max(recorded loss, quantity x L/100)) / (1 - L/100)); recorded loss is ignored when completion is by manufactured quantity; a Closed order counts at most produced / (1 - L/100).
- limit = order quantity x (1 + work order over-production percentage / 100) - committed of other posted work orders, rounded up for whole units. Equality is allowed.
- A work order names exactly one plan row, assembly or sub-assembly.
- Checked at posting, after production is recorded, when recorded loss falls, and when a job card changes output.

Architecture-neutral requirement: lock the plan row before the work order in every flow. (E-MFG-BOM-PLAN-626, E-MFG-BOM-PLAN-628, E-MFG-BOM-PLAN-629)

#### MFG-R-044 Pending work order quantity
Pending = unrounded order quantity - committed of draft and posted work orders (crediting output), then rounded up for whole units, rounded and floored at 0. No over-production allowance is added. (E-MFG-BOM-PLAN-630)

#### MFG-R-045 Plan progress
Each assembly row's produced quantity must equal the sum over posted work orders, pending = planned - produced, and the plan totals and status follow. Subcontract sub-assembly rows record the accepted quantity received, recomputed from posted subcontracting receipts net of returns. (E-MFG-BOM-PLAN-482, E-MFG-BOM-PLAN-483, E-MFG-BOM-PLAN-484, E-MFG-BOM-PLAN-639, E-MFG-BOM-PLAN-640)

#### MFG-R-046 Plan reserved quantity in stock
Each item and warehouse must carry a quantity reserved for open plans, which lowers projected quantity: the plan's gross need less what its posted work orders already require, unmatched work order need being deducted proportionally from other warehouses. It is recomputed on posting, cancelling, closing and completion. (E-MFG-BOM-PLAN-492, E-MFG-BOM-PLAN-493, E-MFG-BOM-PLAN-499, E-MFG-BOM-PLAN-502, E-MFG-BOM-PLAN-611, E-MFG-BOM-PLAN-612, E-MFG-BOM-PLAN-613, E-MFG-BOM-PLAN-614, E-MFG-BOM-PLAN-615, E-MFG-BOM-PLAN-484)

#### MFG-R-047 Stock reservation for a plan
A posted plan with reservation on must reserve, per sub-assembly and material row, min(required, available), available being the stock balance less other reservations. Partial reservation happens only if allowed; a shortfall is a warning, not a refusal. Cancelling releases the plan's reservations; closing releases only those still in status Reserved or Partially Reserved. Manual reserve and unreserve need write permission. (E-MFG-BOM-PLAN-494, E-MFG-BOM-PLAN-501, E-MFG-BOM-PLAN-631, E-MFG-BOM-PLAN-632, E-MFG-BOM-PLAN-633, E-MFG-BOM-PLAN-634, E-MFG-BOM-PLAN-636)

- For a material row a filled transfer source warehouse replaces the row warehouse. (E-MFG-BOM-PLAN-634)
- Refused: a reservation on an unposted plan, or above the smaller of the available quantity and the row quantity less what is already reserved; unreserving an entry that is Closed because a work order uses it. (E-MFG-BOM-PLAN-636, E-MFG-BOM-PLAN-633)
- A material row reserves against its BOM requirement, not the shortage quantity. Sub-assembly rows are reserved before material rows. (E-MFG-BOM-PLAN-631, E-MFG-BOM-PLAN-634)

#### MFG-R-048 Cancelling a plan
Cancelling must delete the plan's draft work orders, recompute reserved and order-line planned quantities and release reservations. (E-MFG-BOM-PLAN-493, E-MFG-BOM-PLAN-496, E-MFG-BOM-PLAN-497, E-MFG-BOM-PLAN-500)

- The order-line planned quantity is recounted over the remaining posted plans, closed and completed ones included. Cancelling fails when a reservation cannot be released or the user may not delete a draft work order. (E-MFG-BOM-PLAN-497, E-MFG-BOM-PLAN-500, E-MFG-BOM-PLAN-631)

### Work orders

#### MFG-R-049 Work order record
A work order must name the item, its BOM, the quantity (above zero; default 1), company and planned start (default now), may name warehouses for work in progress (WIP; required when material transfer is not skipped or consumption is from WIP), finished goods, scrap and raw material source. It holds required material rows and operation rows. It may link to one sales order line, one production plan row, a material request or an inward subcontracting order line. (E-MFG-WO-001, E-MFG-WO-002, E-MFG-WO-003, E-MFG-WO-004, E-MFG-WO-005, E-MFG-WO-006, E-MFG-WO-007, E-MFG-WO-008, E-MFG-WO-009, E-MFG-WO-010, E-MFG-WO-011, E-MFG-WO-012, E-MFG-WO-013, E-MFG-WO-349)

- Refused: a negative batch size; a fractional quantity for a whole-number stock unit. (E-MFG-WO-349)

#### MFG-R-050 Item and BOM defaults
Choosing the item must load name, unit and BOM. Without a project the item's default posted BOM is used; a variant with none falls back to its template's. A missing BOM is refused or warned as the caller requires. A variant ordered on its template's BOM switches to its own default BOM when one exists. (E-MFG-WO-410, E-MFG-WO-411, E-MFG-WO-412)

Design decision: only an active, posted BOM may be chosen, with or without a project; the source's project lookup can return a draft or cancelled one. (E-MFG-WO-411)

- A disabled item, or one whose end of life is today or earlier, loads nothing. (E-MFG-WO-410)
- With a project, the BOM is looked up by item and project first; when none is found the lookup is repeated without the project and the user is told. (E-MFG-WO-411)
- Creating a draft from a chosen BOM without a project is still refused when neither the item nor its template has a default posted BOM. (E-MFG-WO-490)

#### MFG-R-051 Required materials
The system must build required rows from the BOM for the order quantity (flattened when multi-level is on, default on), with source warehouse taken from the BOM line, else the order, else the item default, else the item group default. An order-level source warehouse overrides the lines when the caller resets them, or when it is set and either the order is subcontracting inward or it differs from the BOM's default; in an inward order, items not customer provided use the item default warehouse. (E-MFG-WO-002, E-MFG-WO-357, E-MFG-WO-358, E-MFG-WO-266)

A setting decides whether users may edit required rows; if so, edited rows are kept on save, otherwise rows are built from the BOM when the order has none, and existing rows only have their quantities reset. (E-MFG-WO-256, E-MFG-WO-359, E-MFG-WO-360)

Variant substitutions on single-level orders replace or append material rows for the chosen variants. (E-MFG-WO-413, E-MFG-WO-414, E-MFG-WO-361)

- An edited or substituted material row is rated by the BOM's costing basis in company currency; a customer-provided item is rated zero. (E-MFG-WO-361)

#### MFG-R-052 Operations and their time
Operations must be loaded from the BOM, deepest sub-assemblies first for multi-level orders, numbered from 1 and set Pending. (E-MFG-WO-336, E-MFG-WO-337, E-MFG-WO-338, E-MFG-WO-339, E-MFG-WO-340, E-MFG-WO-341)

- Runs of a sub BOM per finished good = its exploded quantity / its good quantity; units per finished good = runs x its BOM quantity. (E-MFG-WO-337)
- Non-fixed time per unit: batch-costed operations take time x units / batch size; others time x runs (sub-assembly) or time / BOM quantity (top). Then x order quantity. (E-MFG-WO-337, E-MFG-WO-342, E-MFG-WO-433)
- A change of order quantity rescales unedited, non-fixed times and output quantities proportionally. (E-MFG-WO-267, E-MFG-WO-268, E-MFG-WO-269, E-MFG-WO-270)
- A semi-finished goods operation with an output quantity keeps the BOM batch size; any other operation has it divided by the units needed per finished good when that gives a whole number, otherwise it is kept. (E-MFG-WO-339)
- Changing the BOM or the multi-level option on a saved draft reloads materials and operations, dropping hand edits. (E-MFG-WO-267)
- With semi-finished goods tracking, an operation without a source or work-in-progress warehouse takes the order's; a missing output warehouse is the order's target warehouse on the last operation and its source warehouse on earlier ones. (E-MFG-WO-341)

#### MFG-R-053 Save and posting checks
On save the system must run, in this order: item and BOM, sales order, warehouses, operations and cost, quantity and transfer basis, status, reservation and dates, required rows, sequence and inward checks. (E-MFG-WO-255)

| Refused | When | Rules |
|---|---|---|
| Template, disabled or end-of-life item (end of life today or earlier) | save | (E-MFG-WO-348) |
| Quantity zero or less, fraction in whole unit, negative batch size, operation time zero or less | save | (E-MFG-WO-349, E-MFG-WO-351) |
| Planned or actual end before start | save | (E-MFG-WO-258) |
| Warehouse of another company | save | (E-MFG-WO-280) |
| Operation sequence not starting at 1 or not rising by 0 or 1 | save | (E-MFG-WO-263) |
| Missing WIP (unless transfer skipped), finished goods (unless step tracking) or a source warehouse on any required row | posting | (E-MFG-WO-306) |
| Operation without workstation or type | posting | (E-MFG-WO-271) |
| Operations present and no transfer basis chosen | posting | (E-MFG-WO-350) |
| Missing serial series or batch flag when auto creation is on | posting | (E-MFG-WO-323) |

#### MFG-R-054 Sales order link
A linked sales order must be posted, not on hold or closed, not skip delivery notes and contain the item directly or as a bundle component; its delivery date fills an empty expected delivery date and its project replaces the order's. Orders for plan sub-assemblies and inward subcontracting orders are not checked, and the quantity limit is not applied to an order from a material request. Design decision: an order quantity above round((sales quantity x (1 + sales over-production percentage / 100) - counted by other work orders), grossed up for planned loss) is a check at level warn by default, not a refusal. An entity may raise or lower the level, and going on is recorded and shown on the exception list. [decision SWEEP-R2-2] (E-MFG-WO-272, E-MFG-WO-273, E-MFG-WO-285, E-MFG-WO-287)

Counted per work order: Closed = produced; otherwise max(produced, quantity - max(planned loss, recorded loss)). Recorded loss is ignored when completion is by manufactured quantity. (E-MFG-WO-434, E-MFG-WO-435)

A reserving order linked to a sales order must use a finished goods warehouse named on the sales lines, when they name one. (E-MFG-WO-259)

The sales quantity is that of the item on the whole sales order (bundle components included), not of the linked line, and other work orders for plan sub-assemblies are not counted. (E-MFG-WO-285)

#### MFG-R-055 Completion basis and target
The completion basis is fixed on the order: Manufactured Qty + Process Loss Qty, or Manufactured Qty. It is forced to the first when the order has operations. Target quantity = quantity, plus recorded process loss when completion is by manufactured quantity (lost units are made again). Material quantities scale as row + row x (target - quantity) / quantity, rounded up for whole units when there is extra. (E-MFG-WO-249, E-MFG-WO-250, E-MFG-WO-352)

#### MFG-R-056 Work order status
Statuses: Draft, Not Started, In Process, Stock Reserved, Stock Partially Reserved, Completed, Stopped, Closed, Cancelled. The system must derive the status of a posted order and store it only when changed, without overwriting a concurrent Stop or Close. (E-MFG-WO-288, E-MFG-WO-290, E-MFG-WO-291, E-MFG-WO-292, E-MFG-WO-293)

- Completed when round(produced) + round(process loss) >= target.
- In Process when material is transferred or consumed, when transfer is skipped and something is produced, or when any operation is not Pending.
- A reserving order that would be Not Started shows Stock Reserved or Stock Partially Reserved.
- Stop and Re-open are reversible. Design decision: a Closed order may be re-opened by a permitted user with a reason. This is a check at level ask for a reason by default; an entity may raise or lower it. The re-opening is recorded (who, when, what the check said, the reason) and shown on the exception list. In the source Closed is final. [decision MFG-R-056]
- Design decision: re-opening a Closed order does not by itself restore the released reservations or the discarded draft job cards; the user creates them again. If re-opening takes a production plan row over its limit (MFG-R-043), that is a warning. [decision MFG-R-056]
- Stop, close and re-open need write permission on a posted order. [decision MFG-R-056] (E-MFG-WO-436, E-MFG-WO-437, E-MFG-WO-442)
Design decision: a Stopped order stays Stopped until re-opened; in the source a later reservation or job card update can show it as In Process. [decision MFG-R-056] (E-MFG-WO-291)

#### MFG-R-057 Effects of posting a work order
Posting must, in one transaction: update the sales order, plan, requested, planned and reserved-for-production quantities; create job cards; update an inward order's allocation; and reserve stock if chosen. (E-MFG-WO-307, E-MFG-WO-309)

- Planned quantity of the finished item in the target warehouse = sum of positive (quantity - produced - counted loss) over posted orders not Stopped, Completed or Closed; orders tracking semi-finished goods are skipped. (E-MFG-WO-329)
- Reserved for production of a material = sum over open posted orders of max(target required - transferred (or consumed if transfer is skipped), 0), capped at target required less the quantity taken over by subcontracting; a component made by an earlier operation of the same order is excluded. (E-MFG-WO-460, E-MFG-WO-461, E-MFG-WO-463)

#### MFG-R-058 Stop, close and cancel
Cancel must be refused for a Stopped order or one with any posted stock entry. Cancel and close must update linked quantities, release reservations and discard draft job cards. Close must be refused while a posted job card is Work In Progress. (E-MFG-WO-310, E-MFG-WO-311, E-MFG-WO-312, E-MFG-WO-328, E-MFG-WO-442)

Design decision: the in-progress job card test on close must not depend on which records the acting user can see; the source tests only visible ones. (E-MFG-WO-442)

#### MFG-R-059 Serial and batch creation
When enabled, posting must create batches (of the order's batch size, or the whole order quantity when it has none, last one the remainder) and serial numbers (inactive until produced) for a serial or batch item, except on orders that track semi-finished goods. An amended order takes over the earlier order's batches and unused serial numbers. (E-MFG-WO-316, E-MFG-WO-317, E-MFG-WO-318, E-MFG-WO-319, E-MFG-WO-320, E-MFG-WO-321, E-MFG-WO-322)

A generated stock entry other than a disassembly pre-fills the finished good's serial numbers, taking the first available ones up to the whole part of the row quantity, when the item is serialised or batched, the setting that creates serial and batch numbers from work orders is on and the row has none yet. (E-MFG-WO-489)

### Material to production

#### MFG-R-060 Material demand documents
For a posted order the system must be able to raise a material request (transfer to the WIP warehouse), a pick list, only for what is uncovered, or a stock transfer entry (E-MFG-WO-418). (E-MFG-WO-452, E-MFG-WO-453, E-MFG-WO-454, E-MFG-WO-455, E-MFG-WO-458, E-MFG-WO-464, E-MFG-WO-465)

Per item: pool = target required - requested - picked - transferred; demand = min(required x fraction of order, pool), split over (item, source warehouse, operation) groups, each getting the smaller of its own required x fraction and its pool share by required quantity, and never more than what is left of the item's demand; whole units round up. Creation is refused when nothing is left uncovered. (E-MFG-WO-453, E-MFG-WO-454, E-MFG-WO-458)

- The fraction of the order is the requested quantity / order quantity, with no upper cap; a quantity that is not positive is refused, and a material request without a quantity asks for everything still uncovered. A stock transfer entry defaults to order quantity - produced. (E-MFG-WO-452, E-MFG-WO-464, E-MFG-WO-418)

#### MFG-R-061 Demand limits
Design decision: posting a transfer-type material request (Material Transfer without a job card) or pick list in which an item's quantity exceeds allowed - transferred - requested - picked is a check at level warn by default, not a refusal; allowed = target required + required x extra transfer percentage / 100. An entity may raise or lower the level, and going on is recorded and shown on the exception list. [decision SWEEP-R2-2] The order is locked during the check. (E-MFG-WO-372, E-MFG-WO-427)

#### MFG-R-062 Transfer roll-ups
Posted stock movements must update per-row transferred, consumed, returned, requested and picked quantities and the order totals. (E-MFG-WO-353, E-MFG-WO-363, E-MFG-WO-364, E-MFG-WO-365, E-MFG-WO-366, E-MFG-WO-367, E-MFG-WO-373, E-MFG-WO-374, E-MFG-WO-375)

- Requested on a material row = sum of (requested - ordered), where positive, over posted, not stopped transfer requests of the order without a job card; rows of one item each show the item total. (E-MFG-WO-373)
- Proportional split over rows of one item: each row gets total x row required / total required, the last takes the remainder; rows of the matching operation and source warehouse are preferred. (E-MFG-WO-364, E-MFG-WO-424)
- Order transferred quantity = sum of the finished quantities of transfer entries when each plain entry has one; otherwise the smallest transferred fraction over included items x order quantity, capped at target and never below that finished sum; orders that skip transfer or transfer against job cards are left unchanged. (E-MFG-WO-368, E-MFG-WO-369)
- Design decision: a produced, transferred or additional transferred quantity above target + allowance x order quantity is a check at level warn by default, not a refusal (over-production percentage for manufacture; extra transfer percentage, else over-production, for transfers; for manufacture the process loss is added to the produced figure before comparing). Transferred plus additional above the extra transfer percentage is the same check. An entity may raise or lower the level, and going on is recorded and shown on the exception list. [decision SWEEP-R2-2] (E-MFG-WO-295, E-MFG-WO-296, E-MFG-WO-298)
- A transferred item that is not required is added as an additional required row, unless components are validated against the BOM or the entry is for a corrective job card; cancelling the entry removes it. (E-MFG-WO-401, E-MFG-WO-402)
- Picked on a material row = sum of (picked - transferred), where positive, over posted pick list lines not already covered by a live material request. Consumption is counted against the original item when an alternative was used and split over its rows like transfers. (E-MFG-WO-374, E-MFG-WO-375)

#### MFG-R-063 Returns
Unconsumed transferred material must be returnable to its source through a return transfer, for the order or for one job card. (E-MFG-WO-228, E-MFG-WO-229, E-MFG-WO-466)

- The quantity returned is what is still in place from the transfers (transfers less consumption and earlier returns), per item and warehouse, rounded up for a whole-number stock unit. The source does not drop a negative remainder. (E-MFG-WO-229, E-MFG-WO-466)

#### MFG-R-064 Reservation for production
A reserving order must hold stock per required row and move the reservation with the material: taken over from the production plan or inward order, or newly created at posting; updated on transfer (into WIP), consumption and subcontractor issue; finished goods are reserved on manufacture for the sales order, parent sub-assembly orders, inward line or job card; released on cancel or close (for an order that skips transfer and consumes from WIP, only the reservations in the WIP warehouse). Design decision: consumption above the reserved quantity, on rows that have reservations, is a check at level warn by default, not a refusal; an entity may raise or lower it, and going on is recorded and shown on the exception list. [decision SWEEP-R2-2] (E-MFG-WO-313, E-MFG-WO-370, E-MFG-WO-371, E-MFG-WO-375, E-MFG-WO-376, E-MFG-WO-377, E-MFG-WO-378, E-MFG-WO-386, E-MFG-WO-387, E-MFG-WO-388, E-MFG-WO-389, E-MFG-WO-390, E-MFG-WO-399, E-MFG-WO-404)

Reservation itself belongs to the inventory pages.

A manufactured finished good is reserved for one demand, chosen in this order: other orders of the plan (plan sub-assembly order); the inward order line; for an entry with a job card, the order's own required material (nothing when the card makes the production item); otherwise the sales order lines. (E-MFG-WO-388)

#### MFG-R-065 What a manufacture entry must receive
To record production or consumption, manufacturing must supply the inventory engine with: the order, BOM, finished quantity, process loss, raw materials and their warehouses, secondary items, and additional cost rows. Default quantity = order quantity - produced. Consumption basis = the BOM's value, else the setting (BOM, or material transferred). A group WIP warehouse is not used. (E-MFG-WO-208, E-MFG-WO-418, E-MFG-WO-419, E-MFG-WO-209, E-MFG-WO-304) (E-MFG-BOM-PLAN-289)

- For a job card's entry each material is: on the BOM basis, or whenever transfer is skipped, required x (entry quantity / card quantity, at most 1), capped at required - consumed; otherwise transferred - consumed, refused when negative. (E-MFG-WO-208)
- A material consumption entry is expected only when the consumption setting is on. The source enforces this in the form, which falls back to a manufacture entry. Design decision: the server checks it, at level warn by default, so with the setting off a consumption entry is warned about and can still be made. An entity may raise the level. [decision MFG-R-065] [decision MFG-7] (E-MFG-REST-392)

#### MFG-R-066 Disassembly
Disassembly must not exceed produced quantity, in total and per source manufacture entry (available = finished - loss - already disassembled), and a manufacture entry cannot be cancelled below the disassembled quantity. (E-MFG-WO-299, E-MFG-WO-300, E-MFG-WO-420)

#### MFG-R-067 BOM from actual production
The system must be able to draft a BOM from an order's actual consumption and operation times, for the produced quantity (else order quantity). Fixed-time operations, and operations that create job cards by batch size and have a batch size, keep the source BOM's time (only operations of the order's own BOM; sub-assembly BOM operations are always recalculated). (E-MFG-WO-380, E-MFG-WO-382, E-MFG-WO-383, E-MFG-WO-384, E-MFG-WO-385)

- Other operations take the actual time / completed quantity x new BOM quantity; without actuals, planned time / order quantity x new BOM quantity. (E-MFG-WO-385)

### Job cards and shop floor

#### MFG-R-068 Card creation
Posting a work order must create one job card per operation and batch split. Further cards may be requested for an operation's pending quantity (above zero). Design decision: a quantity above pending is a check at level warn by default, not a refusal. [decision SWEEP-R2-2] (E-MFG-WO-324, E-MFG-WO-439, E-MFG-WO-440, E-MFG-WO-441, E-MFG-WO-446, E-MFG-WO-449, E-MFG-WO-450)

- Time required = operation minutes / operation quantity x card quantity.
- Design decision: for the non-cancelled, non-corrective cards of one operation row, sum(card quantity - pending) above operation quantity x (1 + over-production percentage / 100) is a check at level warn by default, not a refusal. An entity may raise or lower the level, and going on is recorded and shown on the exception list. [decision SWEEP-R2-2] (E-MFG-WO-107)
- Design decision: the requested quantity is checked against the pending quantity that the server works out from its own records. The source checks it against the pending quantity sent with the request. [decision MFG-R-068] (E-MFG-WO-441)

#### MFG-R-069 Card materials
A card's component rows are the order's materials for its operation, scaled to the running total of card quantities: share = round(required x (other cards' quantity + this) / operation quantity) - already on other cards. A row never falls below what was transferred. Rows with transfers or consumption are never removed. (E-MFG-WO-135, E-MFG-WO-136, E-MFG-WO-137, E-MFG-WO-138, E-MFG-WO-139, E-MFG-WO-140)

- No components are built when step tracking is off and the order transfers against the work order or skips transfer. (E-MFG-WO-136)
- Without step tracking, a required material with neither operation nor operation row is refused. (E-MFG-WO-138)
- A material belongs to a card when both carry an operation row number and they are equal, otherwise when the operation names are equal; a corrective card takes all materials. (E-MFG-WO-140, E-MFG-WO-138)

#### MFG-R-070 Capacity scheduling
Unless disabled, the system must place each card on a workstation inside working hours: operations with the same sequence number start together, later ones after the previous group plus a configured gap; a workstation runs as many overlapping jobs as its capacity (default 1). (E-MFG-WO-122, E-MFG-WO-123, E-MFG-WO-124, E-MFG-WO-125, E-MFG-WO-126, E-MFG-WO-127, E-MFG-WO-128, E-MFG-WO-129, E-MFG-WO-130, E-MFG-WO-131, E-MFG-WO-132, E-MFG-WO-326, E-MFG-WO-327)

- Holidays are skipped unless production on holidays is allowed; overtime removes slot limits. (E-MFG-WO-129, E-MFG-WO-130)
- A card with only a workstation type takes the first enabled workstation of that type by creation, or another free one when that is full; a type with no enabled workstation is refused. (E-MFG-WO-122, E-MFG-WO-131)
- A schedule ending beyond the planning horizon (days after planned start) is refused. (E-MFG-WO-326)

#### MFG-R-071 Time logging
Start, pause, resume and complete must work only on draft cards, by users with write permission. (E-MFG-WO-177, E-MFG-WO-482, E-MFG-WO-195, E-MFG-WO-197, E-MFG-WO-198)

Design decision: each of these timer checks is at level warn by default, not a refusal: start or completion without the needed material transferred; start while paused; a second open log for a named employee (or any open log when none is named); pause when already paused; resume when not paused or with a log open; workstation capacity exceeded. An entity may raise or lower the level. Going on is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision SWEEP-R2-3]

Refusals: From after To; an employee on two overlapping logs (touching ends allowed). (E-MFG-WO-177, E-MFG-WO-118, E-MFG-WO-119, E-MFG-WO-120, E-MFG-WO-482, E-MFG-WO-195, E-MFG-WO-196)

Card time is the union of the log intervals, so parallel operators count once. (E-MFG-WO-117, E-MFG-WO-215)

- A pause does not hold on a card with no time logs or nothing left to make. (E-MFG-WO-177)
- Design decision: a manually added time log that fails the timer's checks (material not transferred, card paused) is allowed with a warning and a reason. This is a check at level ask for a reason by default; an entity may raise or lower it. The override is recorded and shown on the exception list. Permission, draft state and the save checks apply as in the source, which does not check material transfer or pause on a manual log. [decision MFG-R-071] The operation sequence check (MFG-R-073) applies too, as a warning. [decision SWEEP-R2-2] (E-MFG-WO-480)

#### MFG-R-072 Completion quantities
For each cycle: completed + pending + process loss must equal the cycle quantity, none negative, pending not above the card quantity. Completed may exceed it within the over-production percentage only if there is no pending or loss and no step tracking. The card quantity becomes processed quantity plus cycle quantity. (E-MFG-WO-199, E-MFG-WO-200, E-MFG-WO-201, E-MFG-WO-111, E-MFG-WO-203, E-MFG-WO-110, E-MFG-WO-111)

With sub-operations, completion with an End Time needs a running log, card completion is the smallest sub-operation completion, and the card loss waits until all are done. (E-MFG-WO-121, E-MFG-WO-154, E-MFG-WO-206)

- The sum check is skipped when no cycle quantity is supplied (workstation dashboard). (E-MFG-WO-201)
- A zero cycle quantity, or a chosen sub-operation that lags the furthest one, leaves the card quantity unchanged. (E-MFG-WO-199)
- With sub-operations the entered pending quantity is ignored: pending = card quantity - smallest sub-operation completion - process loss, never below zero. (E-MFG-WO-203)

#### MFG-R-073 Operation sequence
Design decision: a card that processes more than earlier operations (smaller sequence) allow gets a check at level warn by default, not a refusal; an entity may raise or lower it, and going on is recorded and shown on the exception list. [decision SWEEP-R2-2] The allowance is: completed plus loss (completed only, when steps are tracked) <= lowest completed quantity of previous operations (manufactured quantity when steps are tracked, converted to the same units). An excess covered by this card's loss is taken off the loss when the previous operation is Completed. A card cannot be cancelled if later operations or booked production depend on it. (E-MFG-WO-114, E-MFG-WO-158, E-MFG-WO-180, E-MFG-WO-181, E-MFG-WO-182, E-MFG-WO-183, E-MFG-WO-184, E-MFG-WO-185, E-MFG-WO-186, E-MFG-WO-187)

- Design decision: without step tracking, a draft card with time logs or loss already gets the same warning when an earlier operation has nothing completed or less than this operation's completed quantity (loss not counted). [decision SWEEP-R2-2] The later-operations test runs on posting as well as on cancel. (E-MFG-WO-180, E-MFG-WO-184)

#### MFG-R-074 Posting a job card
Posting must refuse: a Stopped order (and saving at all under a Closed or Stopped one); no time logs (not needed on a semi-finished subcontracted card), or incomplete logs when time logs are enforced; quantities that do not reconcile; on a tracked, not subcontracted card, completed, loss and pending all zero. (E-MFG-WO-104, E-MFG-WO-144, E-MFG-WO-145, E-MFG-WO-146, E-MFG-WO-147, E-MFG-WO-148, E-MFG-WO-149, E-MFG-WO-150, E-MFG-WO-188)

- Design decision: a quality inspection is required when both the BOM and the work order operation ask for one. Posting a card whose required inspection is missing, or not accepted, is a check at level warn by default, not a refusal. An entity may raise or lower the level, and stop is a level it may choose. Going on is recorded (who, when, what the check said, the reason) and shown on the exception list. The source refuses when its setting says Stop. [decision F2]
- Design decision: posting a paused card, and posting with components not transferred, are each a check at level warn by default, not a refusal. An entity may raise or lower the level. Going on is recorded (who, when, what the check said, the reason) and shown on the exception list. This covers two cases: components not transferred on a card with no step item that is not corrective (unless step tracking skips transfer), and nothing transferred on a tracked, not subcontracted card that needs transfer. In the source posting is refused in both cases. [decision MFG-R-071]

#### MFG-R-075 Card roll-up to the work order
Posting and cancelling must update the operation row (completed, loss, pending, minutes, actual start and end, cost, status) and order dates. Operation status: Pending at zero, Work in Progress below target, Completed at target or within over-production. Design decision: above that is a check at level warn by default, not a refusal; an entity may raise or lower it, a user who goes on leaves the operation Completed, and the override is recorded and shown on the exception list. [decision SWEEP-R2-2] (E-MFG-WO-155, E-MFG-WO-156, E-MFG-WO-159, E-MFG-WO-344, E-MFG-WO-345)

Target = operation quantity - upstream process loss. Upstream loss adds the largest loss of each earlier sequence group (after the first group each row's loss is first capped at the previous group's smallest completed quantity less the row's own completed quantity, not below zero); it is zero when steps are tracked. (E-MFG-WO-444, E-MFG-WO-445)

- With semi-finished goods tracked, a card counts as completed the larger of its manufactured and completed quantity, and the manufactured total of the cards making the order's own item becomes the order's produced quantity. Corrective cards update cost only, and only when the corrective cost setting is on. (E-MFG-WO-155, E-MFG-WO-156)

#### MFG-R-076 Process loss
An operation's loss is converted to finished units (loss x order quantity / operation quantity). The order's loss is the sum over operations when steps are tracked, else the sum over posted manufacture entries. For an order from a production plan, a lower recalculated loss must re-run the plan limit. (E-MFG-WO-302, E-MFG-WO-303, E-MFG-WO-304)

#### MFG-R-077 Material on a job card
A card must support material request and transfer to WIP for its open rows, a shortage preview that consumes stock row by row, and a limit: net transfer not below zero. (E-MFG-WO-106, E-MFG-WO-160, E-MFG-WO-161, E-MFG-WO-162, E-MFG-WO-161, E-MFG-WO-164, E-MFG-WO-165, E-MFG-WO-166, E-MFG-WO-167, E-MFG-WO-168, E-MFG-WO-220, E-MFG-WO-221, E-MFG-WO-222, E-MFG-WO-223, E-MFG-WO-224, E-MFG-WO-225, E-MFG-WO-226)

- Design decision: a net transfer above the required quantity, or a request above required - already requested, is a check at level warn by default, not a refusal, unless the excess job card transfer setting is on, which skips the check. An entity may raise the level, up to stop. Going on is recorded and shown on the exception list. The source refuses both while the setting is off. [decision F2]
- The transfer draft is refused when the card has no raw material rows, a card with a step item has no target warehouse, or the WIP warehouse is missing although transfer or WIP backflush needs it. (E-MFG-WO-224)
- Card transferred quantity = finished quantity of posted transfer entries less return entries, never below zero. Card requested quantity = smallest requested / required ratio over its material rows x card quantity, from posted requests that are not stopped. (E-MFG-WO-164, E-MFG-WO-167)
- A card counts as having no raw material rows when none is returned or the first has no item. (E-MFG-REST-396)

#### MFG-R-078 Semi-finished goods
When steps are tracked, each posted card with a step item must produce it through its own manufacture entry: quantity = card quantity - pending - already manufactured - recorded loss; consumption is transferred - consumed when the basis is not BOM and material transfer is not skipped (Design decision: consumption above transferred is a check at level warn by default, not a refusal; going on is recorded and shown on the exception list [decision SWEEP-R2-2]), otherwise the required quantity x the entry's share of the card quantity (at most 1), capped at required - consumed. Card submission and automatic entry must succeed or fail together. (E-MFG-WO-205, E-MFG-WO-207, E-MFG-WO-208, E-MFG-WO-209, E-MFG-WO-210)

- A Manufacture entry for a job card is refused unless the card is submitted (corrective and subcontracted cards are exempt on the stock entry side). (E-MFG-WO-210)
- The entry's process loss is the card's loss less the loss already recorded by its posted manufacture entries, never below zero. Before a work order that tracks semi-finished goods is saved, its operations take the order's skip-transfer flag. (E-MFG-WO-207, E-MFG-WO-262)

#### MFG-R-079 Corrective cards
From a posted card (not corrective, no step output) the user must be able to raise a corrective card for a chosen corrective operation. Raising one from a card that does not meet these three conditions is a check at level warn by default, not a refusal. [decision MFG-7] Its cost (minutes / 60 x hour rate, summed) accrues to the work order. (E-MFG-WO-157, E-MFG-WO-230)

Design decision: the server checks the source card's conditions (posted, not corrective, no step output) at level warn by default, and an entity may raise it. Permission is enforced as before. The source applies the conditions only on screen. [decision MFG-7] (E-MFG-WO-230)

- The new card copies the source card's quantities (including quantity to manufacture and transferred); completed, loss and pending start at zero, with no time logs or employees. (E-MFG-WO-230)

#### MFG-R-080 Subcontracted operation
For a subcontracted card the system must raise a draft subcontracted purchase order for quantity = card quantity - manufactured - still to receive on open orders; it refuses when nothing is left. (E-MFG-WO-212, E-MFG-WO-213)

- The order line is for the service item of the finished good's active subcontracting BOM, in proportion to the finished quantity; quantities on draft orders count as still to receive. (E-MFG-WO-212, E-MFG-WO-213)
- Still to receive is summed per purchase order line, never below zero, over draft and posted orders that are not Closed; a closed subcontracting order counts its whole quantity as settled, so its shortfall can be ordered again. (E-MFG-WO-213)

#### MFG-R-081 Shop floor views
The system must offer per-order job card lists with timer actions (action shown only to users who may write the card), calendar views, and a workstation screen allowing only start, pause, resume and complete. Workstation status shows Production, Idle or Off from its open cards. (E-MFG-WO-191, E-MFG-WO-231, E-MFG-WO-232, E-MFG-WO-233, E-MFG-WO-234, E-MFG-WO-235, E-MFG-WO-236, E-MFG-WO-237, E-MFG-WO-236, E-MFG-WO-239, E-MFG-WO-240, E-MFG-WO-241, E-MFG-WO-242, E-MFG-WO-243, E-MFG-WO-244, E-MFG-WO-245, E-MFG-WO-246, E-MFG-WO-247) (E-MFG-REST-192, E-MFG-REST-193, E-MFG-REST-194, E-MFG-REST-206, E-MFG-WO-227)

- Workstation actions are refused unless the card is a draft of that workstation. Completing there closes the open time logs, gives the whole quantity to the first of them and posts the card; with no open log the quantity is not recorded. (E-MFG-REST-192, E-MFG-REST-193, E-MFG-REST-194)
- The computed workstation status replaces one set by hand (Problem, Maintenance, Setup). (E-MFG-WO-191)
- Scanning a job card is refused when its status is not exactly the expected one, with the message for starting again (Open expected) or for completing (any other), naming the card and its status. (E-MFG-REST-207, E-MFG-REST-398)

### Production costing

#### MFG-R-082 Work order operating cost
Per operation: planned = hour rate x planned minutes / 60; actual = sum over posted non-corrective cards of minutes x rate / 60, or, where there are no job-card costs, hour rate x the operation's actual minutes / 60. Total = additional cost + (actual, or planned if actual is zero) + corrective cost, rounded. (E-MFG-WO-281, E-MFG-WO-282, E-MFG-WO-284)

- An operation row with a workstation and no hour rate, or a stale one, takes the workstation's. (E-MFG-WO-282)

#### MFG-R-083 Cost rows on a manufacture entry
The system must rebuild the entry's additional cost rows from nothing, adding against the company's operating cost account role (a workstation cost component row uses the component's own company account when it has one), the following rows. (E-MFG-BOM-PLAN-252, E-MFG-BOM-PLAN-253, E-MFG-BOM-PLAN-254, E-MFG-BOM-PLAN-255, E-MFG-BOM-PLAN-256, E-MFG-BOM-PLAN-257, E-MFG-BOM-PLAN-258, E-MFG-BOM-PLAN-259, E-MFG-BOM-PLAN-260, E-MFG-BOM-PLAN-261, E-MFG-BOM-PLAN-262, E-MFG-BOM-PLAN-263, E-MFG-BOM-PLAN-267, E-MFG-BOM-PLAN-265, E-MFG-BOM-PLAN-266, E-MFG-BOM-PLAN-267)

- Non-stock BOM items: amount x finished quantity / BOM quantity. (E-MFG-BOM-PLAN-254)
- Operation cost, split by workstation cost component when rates exist (shares rounded on a running total), else per operation or as one row. (E-MFG-BOM-PLAN-256, E-MFG-BOM-PLAN-257, E-MFG-BOM-PLAN-258, E-MFG-BOM-PLAN-265, E-MFG-BOM-PLAN-266)
- Remaining cost = (actual cost - already charged) / (completed - already consumed quantity) x min(remaining, entry quantity); planned cost per unit when nothing is completed. (E-MFG-BOM-PLAN-260)
- The order's additional operating cost / order quantity x finished quantity (not for semi-finished entries). (E-MFG-BOM-PLAN-267)
- Multi-level orders without a job card also add, after component-split or per-operation rows only (not when the single order-level row is used) and only while the remaining operating cost is not zero, the per-unit operating cost of the BOMs in the tree that have no operations (the top BOM included) x entry quantity. A job card that makes something other than the order's product receives neither the order's additional operating cost nor its corrective cost. (E-MFG-BOM-PLAN-262, E-MFG-BOM-PLAN-263)
- Operation rows are added only when the order's remaining operating cost is not zero. A job card entry is charged only its own operation, on quantity net of process loss. (E-MFG-BOM-PLAN-265, E-MFG-BOM-PLAN-260, E-MFG-BOM-PLAN-266)

#### MFG-R-084 Corrective cost in valuation
When the setting is on, and the entry does not make a semi-finished good, unbooked corrective cost must be spread over completed-but-not-produced quantity: (corrective cost - already booked on posted entries and receipts) / (completed - produced) x entry quantity. Completed is the smallest completed total over operations. (E-MFG-BOM-PLAN-268, E-MFG-BOM-PLAN-269, E-MFG-BOM-PLAN-270)

Design decision: the new system must guard a zero or negative divisor; the source does not. (E-MFG-BOM-PLAN-268)

#### MFG-R-085 Secondary items from production
A manufacture entry must receive the BOM's secondary items net of process loss; with the sub-assembly setting on and a multi-level order, the sub-assemblies' secondary items instead. (E-MFG-BOM-PLAN-287, E-MFG-BOM-PLAN-288)

- Each quantity is reduced by its loss and rounded; lines of zero or less are dropped. Sub-assembly quantities are grossed up for their BOM loss (needed x BOM quantity / good quantity), and the top BOM's own secondary lines are not included in that case. (E-MFG-BOM-PLAN-287, E-MFG-BOM-PLAN-288)

#### MFG-R-086 Cost on subcontracted operations
A subcontracting receipt (not a return) for a job card making the order's item must carry the order's additional and corrective operating cost, per unit = cost / order quantity (corrective, only when the corrective-cost setting is on: unbooked / max(remaining, received now)), rounded on running totals, keeping a user-chosen account. (E-MFG-BOM-PLAN-271, E-MFG-BOM-PLAN-272, E-MFG-BOM-PLAN-273, E-MFG-BOM-PLAN-274, E-MFG-BOM-PLAN-275)

### Masters: operations, routings, workstations

#### MFG-R-087 Operation and routing
An operation must have a unique name, optional default workstation, sub-operations (each once, not itself) whose minutes sum to the operation time, a corrective flag, and a batch-size card option. A routing is an ordered list of operations whose sequence numbers never decrease (a blank one is the previous plus 1) and can be disabled. Routing row cost = hour rate x minutes / 60, rounded. (E-MFG-REST-021, E-MFG-REST-022, E-MFG-REST-037, E-MFG-REST-165, E-MFG-REST-166, E-MFG-REST-175, E-MFG-REST-176, E-MFG-REST-177)

- A routing row takes the workstation's hour rate when its own is empty or zero, or when the workstation changed and the rate did not; a rate the user changed is kept. (E-MFG-REST-176)

#### MFG-R-088 Workstation and cost components
A workstation must have a unique name, capacity (default 1), status, working hour slots, a holiday list and cost rows. Each cost component appears once and may carry one expense account per company (non-group, expense type, same company). Hour rate = sum of component costs. A workstation type is a cost template; changing it updates only workstations whose costs still equal the old ones. (E-MFG-REST-040, E-MFG-REST-041, E-MFG-REST-042, E-MFG-REST-182, E-MFG-REST-183, E-MFG-REST-186, E-MFG-REST-187, E-MFG-REST-209, E-MFG-REST-210, E-MFG-REST-211, E-MFG-REST-212, E-MFG-REST-213)

Slots must start before they end (no crossing midnight) and enabled slots must not overlap; total hours count enabled slots only. A disabled workstation has status Off. (E-MFG-REST-183, E-MFG-REST-184, E-MFG-REST-185, E-MFG-REST-189)

- A new workstation with a type, or one whose type changes, takes the type's cost rows in place of its own when the type has any. The hour rate is always the sum, replacing a typed value. (E-MFG-REST-183, E-MFG-REST-186, E-MFG-REST-187)

#### MFG-R-089 Downtime
A downtime entry must record workstation, operator, reason and from and to times. When both times are present, to must be after from, minutes = hours x 60, and there must be no overlap with another entry of the workstation (touching ends allowed; the workstation is locked for the test). The rules do not say that the two times are mandatory, and nothing is checked when one is missing. (E-MFG-REST-009, E-MFG-REST-158, E-MFG-REST-159)

#### MFG-R-090 Manufacturing settings
One settings record must hold the switches in the settings table. Operations and job cards cannot be switched off while any non-cancelled BOM uses operations. (E-MFG-REST-012, E-MFG-REST-013, E-MFG-REST-014, E-MFG-REST-015, E-MFG-REST-016, E-MFG-REST-017, E-MFG-REST-160)

### Material requirements planning

#### MFG-R-091 Demand
For a date range the system must collect demand from master schedule rows (in stock units), sales forecasts, and sales orders not already in the schedule. (E-MFG-REST-268, E-MFG-REST-269, E-MFG-REST-270, E-MFG-REST-271, E-MFG-REST-272, E-MFG-REST-310)

- Order demand above the remaining scheduled quantity of the same item and date is added as unplanned demand. (E-MFG-REST-272)
- Forecast is first consumed by scheduled demand inside its period (each scheduled unit once), then spread evenly per day, then shared to schedule rows in proportion (largest remainder for whole units). (E-MFG-REST-310, E-MFG-REST-312, E-MFG-REST-311, E-MFG-REST-279, E-MFG-REST-313, E-MFG-REST-311, E-MFG-REST-312, E-MFG-REST-313)
- A From date after the To date is refused. (E-MFG-REST-268)
- Forecast quantity on a schedule or forecast row is not offset against sales orders: only scheduled quantity is, so both are demanded. A forecast period is one month (Monthly) or 7 days, excluding its end date, and only days inside the date range are kept. (E-MFG-REST-272, E-MFG-REST-311)

#### MFG-R-092 Netting and release
Rows must be netted in delivery-date order: first safety stock (once per item, when on) and free stock, then open purchase and subcontracting order supply, then work order supply, each earliest first. A supply covers only demand dated on or after it. (E-MFG-REST-288, E-MFG-REST-291, E-MFG-REST-292, E-MFG-REST-293, E-MFG-REST-294, E-MFG-REST-295, E-MFG-REST-296, E-MFG-REST-297, E-MFG-REST-298, E-MFG-REST-320, E-MFG-REST-321)

- Free stock = actual - reserved - reserved for production, subcontracting and production plan. Work order reservations that are also counted as reserved for production are deducted once. Free stock can be negative, and then none is allotted. (E-MFG-REST-273, E-MFG-REST-318, E-MFG-REST-294, E-MFG-REST-318, E-MFG-REST-319)
- A row is Purchase when the item is a purchase item without a BOM, else Manufacture. Materials = per-unit quantity x parent required quantity, netted and released in the same way. (E-MFG-REST-301, E-MFG-REST-304, E-MFG-REST-315)
- Release date = delivery date - ceil(lead time). Manufacture: minutes per unit x quantity / 1440 + buffer days; purchase: purchase days + buffer, 0 when no purchase time. (E-MFG-REST-290, E-MFG-REST-316)

Design decision: there must be one lead-time definition shared with the master schedule; the source uses two different ones (see the last section). (E-MFG-REST-316) (E-MFG-BOM-PLAN-443)

- Safety stock reserved from free stock is min(safety stock, free stock not below 0); the rest is added to the requirement. (E-MFG-REST-293)
- Supply: work orders quantity - produced, dated planned end; purchase lines (quantity - received) x conversion factor and subcontracting lines quantity - received, dated schedule date; only posted documents count, and closed, stopped or completed ones (and fully received purchase orders) are excluded. (E-MFG-REST-296, E-MFG-REST-297, E-MFG-REST-298)
- A component row takes the parent's release date as its delivery date and explodes the sub BOM named on the BOM line. A Manufacture row with nothing required has zero lead time. (E-MFG-REST-301, E-MFG-REST-316)

#### MFG-R-093 Order creation from the plan of requirements
Selected detailed rows must create draft purchase orders (one per supplier and release date; quantity = max(required, minimum order), converted to the purchase unit and rounded up for whole units, then one unit less when that still covers the need) and draft work orders (one per Manufacture row). A missing BOM or supplier refuses the whole request. A parent whose sub-assembly is also ordered does not use multi-level explosion. (E-MFG-REST-324, E-MFG-REST-322, E-MFG-REST-323, E-MFG-REST-324, E-MFG-REST-325, E-MFG-REST-326, E-MFG-REST-327, E-MFG-REST-328, E-MFG-REST-329, E-MFG-REST-330, E-MFG-REST-331)

Design decision: the server must re-read the rows and check permission for each document type created; the source trusts the caller's rows and checks only purchase order permission. (E-MFG-REST-322)

- Rows with nothing required are ignored. The minimum order quantity is applied row by row and not to work orders. (E-MFG-REST-322, E-MFG-REST-327, E-MFG-REST-329)
- A purchase order is dated the release date, even when past. A work order takes the required quantity (rounded up for a whole-number unit), planned start = release date or today and end = delivery date or today, and must still pass the normal work order checks. (E-MFG-REST-326, E-MFG-REST-329)
- When nothing is left to order, nothing is created and the user is told whether the rows are already covered or have nothing to order. All purchase orders are created before the work orders. (E-MFG-REST-403)

### Blanket orders

#### MFG-R-094 Blanket order
A blanket order (a price and quantity agreement over a period) must be Selling or Purchasing with that party, from and to dates (from not after to), company, currency and one row per item; only the to date may change after posting. (E-MFG-REST-002, E-MFG-REST-003, E-MFG-REST-124, E-MFG-REST-125, E-MFG-REST-126, E-MFG-REST-127, E-MFG-REST-004)

- A negative row quantity is refused. (E-MFG-REST-127)

#### MFG-R-095 Calls against a blanket order
Order rows ticked against a blanket order must match its type, party, currency and item, and ordered stock quantity is checked against round(quantity x (1 + allowance / 100) - already ordered). Design decision: going above it is a check at level warn by default, not a refusal; an entity may raise or lower it, and going on is recorded and shown on the exception list. [decision SWEEP-R2-2] A zero quantity row has no limit; a different rate only warns; a quotation is matched but not limited. The blanket order is locked during the check, and ordered quantity is recomputed from posted orders. (E-MFG-REST-147, E-MFG-REST-148, E-MFG-REST-149, E-MFG-REST-150, E-MFG-REST-151, E-MFG-REST-152, E-MFG-REST-153, E-MFG-REST-154, E-MFG-REST-155, E-MFG-REST-156)

This record belongs to selling and purchasing; it is specified here only because the source groups it with manufacturing.

- Reopening a closed order re-checks the pending quantity against the allowance, and editing the items of a posted order re-checks a net increase (rows newly added by the edit are not counted in the source). (E-MFG-REST-152, E-MFG-REST-153)

### Outward subcontracting

#### MFG-R-096 Subcontracting BOM
It must tie a subcontracted stock finished good flagged as subcontracted (not disabled, with a default BOM, and with a BOM of the item or its template, active and posted while the record is active) to an enabled non-stock service item with positive quantities; factor = service quantity / finished quantity. Only one active record per finished good. (E-SUBCON-001, E-SUBCON-107, E-SUBCON-108, E-SUBCON-109, E-SUBCON-110, E-SUBCON-111, E-SUBCON-112)

#### MFG-R-097 Service and goods quantities
On a subcontracted purchase or sales order, changing exactly one of finished-good quantity or service quantity must recompute the other by the BOM ratio; if both or neither changed, keep both. (E-SUBCON-118, E-SUBCON-119)

- Only rows whose item is the service item of an active subcontracting BOM, in that service unit, are adjusted. (E-SUBCON-118)
- A changed finished good with an unchanged service quantity counts as a finished-good change. On a new row that supplies both quantities, both are kept. (E-SUBCON-119)

#### MFG-R-098 Subcontracting order
It must be made from a posted, subcontracted purchase order that is not closed or on hold, with the same supplier, company, finished goods, service items and service rates. Making one from a fully received purchase order (received percentage of 100 or more) is a check at level warn by default. [decision MFG-R-098] (E-SUBCON-158, E-SUBCON-159, E-SUBCON-160, E-SUBCON-161, E-SUBCON-171)

- Line quantity = (service quantity - already subcontracted) / (service quantity / finished quantity). (E-SUBCON-171)
- Reserve warehouse must differ from the supplier warehouse. (E-SUBCON-162)
- The purchase order line records the subcontracted quantity, set to the full figure when complete. (E-SUBCON-176)
- Refused: a finished good line with no service row; a service item that is a stock item; a service row without a finished good. (E-SUBCON-159, E-SUBCON-171)
- Design decision: a received percentage of 100 or more is treated the same way as exactly 100, as a check at level warn by default. The user may go on, and an entity may raise the level. The source refuses exactly 100 and does not test above it. [decision MFG-R-098] (E-SUBCON-158)

#### MFG-R-099 Order costing
Line rate = material cost per unit (sum of BOM component base rate x quantity / BOM quantity, rounded; the direct BOM lines are used even when the order line takes exploded materials) + service cost per unit (service base amount / line quantity, matched by key) + additional cost per unit; amount = quantity x rate. Service amounts convert at the order's conversion rate. (E-SUBCON-163, E-SUBCON-164, E-SUBCON-165, E-SUBCON-166, E-SUBCON-167)

#### MFG-R-100 Order status and figures
Status: Draft, Open, Partial Material Transferred, Material Transferred, Partially Received, Completed, Closed, Cancelled, derived from percentage received first, then material sent per raw material. Only Closed may be set by hand, with write permission; closing releases reservations. The order must be posted, and the status of a Closed order cannot change while the purchase order is Closed or On Hold. Ordered and reserved quantities in stock follow each change. (E-SUBCON-168, E-SUBCON-169, E-SUBCON-172, E-SUBCON-173, E-SUBCON-174, E-SUBCON-175, E-SUBCON-318)

- Closing a purchase order closes its posted subcontracting orders. Material returned is not subtracted when deciding Material Transferred. (E-SUBCON-172, E-SUBCON-174)

#### MFG-R-101 Material to the job worker
The system must send material to the supplier warehouse, warning beyond required x (1 + over-transfer allowance / 100) net of returns [decision MFG-7], support reserving and unreserving it (taking over a production plan's reservation when present), and return unused material. (E-SUBCON-071, E-SUBCON-073, E-SUBCON-308, E-SUBCON-179, E-SUBCON-180, E-SUBCON-181, E-SUBCON-182, E-SUBCON-183, E-SUBCON-316)

In the source the allowance test described here is only the screen's condition for offering the action. Design decision: the server runs the same test, at level warn by default, and an entity may raise it. The posting limit belongs to the stock movement. [decision MFG-7] (E-SUBCON-072, E-SUBCON-073)

- Reservations are made only when the order's reserve-stock option is on. Closing the order cuts a partly used reservation to delivered + transferred + consumed and cancels the unused ones. (E-SUBCON-179, E-SUBCON-182, E-SUBCON-183)

#### MFG-R-102 Subcontracting receipt: quantities
A receipt must record accepted, rejected and process loss quantities per finished good; received = accepted + rejected + lost. Default = ordered - received, loss taken off the accepted part; for whole-number units loss is rounded on the cumulative quantity so partial receipts add up. (E-SUBCON-188, E-SUBCON-189, E-SUBCON-215, E-SUBCON-217)

Refusals: posting date in the future; closed or on-hold order (returns excepted); accepted quantity without a warehouse on the line or the header; accepted and rejected quantity both zero (secondary rows excepted); accepted equals rejected warehouse; combined purchase orders with different terms. (E-SUBCON-198, E-SUBCON-201, E-SUBCON-209, E-SUBCON-269)

- On a receipt that is not a return, an additional cost account that is not in the company currency and a repeated order cost row are also refused. (E-SUBCON-198)

#### MFG-R-103 Consumption
Each receipt must list consumed raw materials taken from the supplier warehouse, built from the BOM or from what was transferred (a setting). Consumed must be at least the BOM requirement, per material across the document, except for returns or transfer-based consumption with validation off; lines whose BOM allows alternative items add nothing to the requirement. (E-SUBCON-200, E-SUBCON-221, E-SUBCON-270, E-SUBCON-271)

- The requirement per material = quantity per unit x (accepted + rejected + lost) x conversion factor, without supplier-sourced materials and with phantom lines replaced by their parts. (E-SUBCON-271)
- The requirement comes from the BOM's own lines, or its exploded lines when the receipt line includes them, rounded per line and material. Without exploded lines, a line with a job card whose work order uses that BOM counts only the card's materials. (E-SUBCON-271)
- On the BOM basis, saving rebuilds the consumed rows unless one of them already carries a serial or batch number. (E-SUBCON-221)

#### MFG-R-104 Receipt costing
Order of calculation: (E-SUBCON-240, E-SUBCON-241, E-SUBCON-260, E-SUBCON-242, E-SUBCON-243, E-SUBCON-244, E-SUBCON-245, E-SUBCON-246, E-SUBCON-247, E-SUBCON-248, E-SUBCON-249, E-SUBCON-250, E-SUBCON-251, E-SUBCON-252, E-SUBCON-253, E-SUBCON-254, E-SUBCON-255, E-SUBCON-256, E-SUBCON-257, E-SUBCON-258, E-SUBCON-264, E-SUBCON-265)

1. Material cost per unit = sum(consumed x rate) / received quantity.
2. Additional costs: rebuild work order cost rows; take each order cost row's remaining amount x this receipt's share of pending quantity (capped at 1, never reversing sign); targeted rows go to their line, the rest by quantity or amount with running-total rounding. (E-SUBCON-244, E-SUBCON-249, E-SUBCON-250, E-SUBCON-252, E-SUBCON-243)
3. Rate = material + service + additional + landed - secondary credit per unit.
4. For a line with a BOM: amount = received x rate, less the percentage allocated to percentage-valued secondary items; rate = amount / accepted (or rejected) quantity.

- A line without a BOM has amount = accepted quantity x rate. (E-SUBCON-265)
- A return naming the returned receipt takes its additional costs from that receipt, in the returned proportion; a return from the rejected warehouse takes back none. (E-SUBCON-242, E-SUBCON-253, E-SUBCON-254, E-SUBCON-255)
- Refused: a cost row aimed at a line that is not a finished good; cost to spread when the finished goods total zero; the same order cost row twice. (E-SUBCON-243, E-SUBCON-248)
- A line's share of additional cost is divided by its accepted + rejected + lost quantity to give the cost per unit. (E-SUBCON-243)
- With the corrective cost setting on, the work order's corrective operation cost is added per unit: (cost - already booked) / max(order quantity - already received, this receipt's quantity). (E-SUBCON-247)

#### MFG-R-105 Secondary items on receipt
Secondary rows must be rebuilt from each line's BOM, priced Manual, at warehouse valuation (falling back to the item's rates and a buying price, and priced from the BOM cost only when the lookup gives zero or nothing without refusing). Design decision: under perpetual inventory, when no rate exists, the receipt is not refused; the secondary item is valued provisionally at zero and an exception asks for the rate [decision SWEEP-R2-4]; or as a percentage of finished cost; quantities are differences of rounded running totals. They need a quantity, no rejected quantity and a finished-good reference. (E-SUBCON-222, E-SUBCON-229, E-SUBCON-232, E-SUBCON-233, E-SUBCON-234, E-SUBCON-235, E-SUBCON-236, E-SUBCON-237, E-SUBCON-238, E-SUBCON-239, E-SUBCON-268)

- Each rebuild removes the existing secondary rows, so manual changes to them are lost. (E-SUBCON-239)

#### MFG-R-106 Returns
Returns must be possible for accepted goods and for rejected goods, reversing at the receipt's rates: cost rows scaled from the original, order costs stay behind when no goods of that order return (unless no other cost row could absorb the returned cost), service cost not taken back for rejected goods, secondary quantities taking the remainder on the last return. Supplier warehouse must match. (E-SUBCON-202, E-SUBCON-226, E-SUBCON-315, E-SUBCON-253, E-SUBCON-254, E-SUBCON-255, E-SUBCON-256, E-SUBCON-261, E-SUBCON-262, E-SUBCON-263, E-SUBCON-266, E-SUBCON-283, E-SUBCON-284)

- On an accepted-goods return the finished row's amount = quantity x (received / accepted of the original row) x (rate - additional cost per unit) + received quantity x additional cost per unit, and a secondary row takes the returned receipt's ledger rate. A rejected-goods return is refused when no rejected quantity is left. (E-SUBCON-266, E-SUBCON-262, E-SUBCON-284)
- Either return needs a posted source receipt. The accepted-goods return takes the quantity still returnable and carries no rejected quantity; the rejected-goods return maps only lines with rejected quantity left, as returned quantity out of the original rejected warehouse. (E-SUBCON-283, E-SUBCON-284)

#### MFG-R-107 Posting a receipt
Posting and cancelling must be one atomic operation covering order figures and status, stock ledger, reservations, consumed quantities, general ledger, reposting, job cards and production plan. (E-SUBCON-204, E-SUBCON-207)

- Posting and cancelling are refused for a Closed order (posting also for one On Hold), except on returns. (E-SUBCON-204, E-SUBCON-207)

#### MFG-R-108 General ledger of a receipt
With perpetual inventory only, the system must post by account role: (E-SUBCON-274, E-SUBCON-275, E-SUBCON-276, E-SUBCON-277, E-SUBCON-278, E-SUBCON-279, E-SUBCON-280)

| Event | Debit | Credit | Amount |
|---|---|---|---|
| Finished goods in | warehouse inventory | line expense | stock value change - service cost |
| Service | (same debit) | service expense, else line expense | service cost per unit x service quantity |
| Difference | stock adjustment | line expense | row amount - stock value change, signed |
| Additional cost | line expense | each cost row's account | cost per unit x received; row amount |
| Material consumed | material or line expense | supplier warehouse inventory | material amount |
| Landed cost | item expense (negative credit) | charge account | voucher charge |

In the source a warehouse for which no inventory account can be found (its own, an ancestor's, the company default or the only stock account) refuses the posting; only where no account results without a refusal, such as a row without a warehouse, are the finished goods lines skipped and reported. (E-SUBCON-275, E-SUBCON-277) Design decision: where no account results, in either case, the line posts to the unassigned postings account (a holding account for lines with no resolved account) and an exception is raised for someone to clear. The posting is not refused, no line is skipped and the journal balances. [decision MFG-R-108]

#### MFG-R-109 Service purchase receipt
The system must raise, by hand or automatically as a draft, one purchase receipt for the job-work service per subcontracting receipt: quantity = order ratio x (accepted + lost), rejected = ratio x rejected, so lost units are paid for. (E-SUBCON-281, E-SUBCON-285, E-SUBCON-286, E-SUBCON-287, E-SUBCON-288, E-SUBCON-289, E-SUBCON-292, E-SUBCON-293)

- A return raises none. The manual action is refused for an unposted receipt, when a non-return purchase receipt already exists, when no line names a purchase order, or when the orders differ in currency, taxes or discount. (E-SUBCON-281, E-SUBCON-285)
- The automatic receipt is made only when the buying setting is on and the user may create purchase receipts; Design decision: a failure to make or save it does not stop the subcontracting receipt. The goods receipt goes through, and the service receipt is raised as an exception. [decision SWEEP-R2-5] (E-SUBCON-281)
- Only one draft or posted non-return purchase receipt may refer to a subcontracting receipt; a purchase receipt naming one is checked again when it is validated, however it was created. (E-SUBCON-286)

### Inward subcontracting

#### MFG-R-110 Inward order
It must be made from a posted subcontracted sales order (not closed or on hold), name the customer's warehouse (owned by that customer), and give each finished good a BOM, delivery warehouse and at least one customer-provided material. (E-SUBCON-004, E-SUBCON-010, E-SUBCON-121, E-SUBCON-122, E-SUBCON-123, E-SUBCON-124, E-SUBCON-125, E-SUBCON-126, E-SUBCON-127, E-SUBCON-128, E-SUBCON-011, E-SUBCON-093)

- Two lines may not refer to the same sales order row. Line quantity = open service quantity (service stock quantity - already on inward orders) / (service quantity / finished quantity), rounded to the sales order quantity precision. (E-SUBCON-126, E-SUBCON-128)

#### MFG-R-111 Customer material and work orders
The system must receive customer material (required - received + returned + loss share), return only what no work order took (received - work order - returned), and create work orders limited to the producible quantity: the smallest over materials of free material (received - returned - on work orders) / requirement per unit (rounded down for whole-number units), and not above ordered - produced - pending. (E-SUBCON-135, E-SUBCON-136, E-SUBCON-137, E-SUBCON-139, E-SUBCON-140, E-SUBCON-141, E-SUBCON-142, E-SUBCON-143)

Work orders against an inward order must draw customer material only from the customer warehouse, within what was received less returned less allocated. The work order's target must be the line's delivery warehouse; a customer item is listed once and must be among the order's received items; other items may not come from a customer warehouse. (E-MFG-WO-264, E-MFG-WO-265)

#### MFG-R-112 Delivery and customer returns
Deliverable finished goods = min(ordered, produced) - delivered (produced - delivered when over-delivery is allowed); secondary items = produced - delivered when the setting includes them; returns up to delivered - returned. (E-SUBCON-145, E-SUBCON-146, E-SUBCON-147, E-SUBCON-148)

#### MFG-R-113 Inward status and percentages
Percentages of material received and returned, produced, loss, delivered and returned are rounded to 2 decimals; only customer-provided material counts, and received is capped at required for each material. Status: Draft, Open, Ongoing, Produced, Delivered, Returned, Closed, Cancelled, in the precedence returned, delivered, produced (each at 100 per cent or more), material received (any customer material). Only Closed may be set by hand, with write permission on a posted order; a Closed order's status cannot change while the sales order is Closed or On Hold. Cancel releases reservations. (E-SUBCON-130, E-SUBCON-131, E-SUBCON-132, E-SUBCON-133, E-SUBCON-306, E-SUBCON-153)

### Reports

#### MFG-R-114 Manufacturing reports
The system must answer the questions in this table. Every report must filter by company and by the viewer's record permissions (Design decision: the source applies neither consistently). (E-MFG-REST-333, E-MFG-REST-341, E-MFG-REST-370)

| Report | Question and key figure | Rules |
|---|---|---|
| BOM explorer, operations time | What is in a BOM at every level; minutes by operation | (E-MFG-REST-222, E-MFG-REST-223, E-MFG-REST-224, E-MFG-REST-225, E-MFG-REST-226, E-MFG-REST-227) |
| BOM stock analysis | Can we make N, or how many: smallest floor(available / per unit) | (E-MFG-REST-228, E-MFG-REST-229, E-MFG-REST-230, E-MFG-REST-231, E-MFG-REST-232, E-MFG-REST-233, E-MFG-REST-234, E-MFG-REST-235, E-MFG-REST-236, E-MFG-REST-237, E-MFG-REST-238, E-MFG-REST-239, E-MFG-REST-240, E-MFG-REST-241) |
| BOM variance | Required (scaled to output after loss) against consumed | (E-MFG-REST-242, E-MFG-REST-243, E-MFG-REST-244, E-MFG-REST-245, E-MFG-REST-246, E-MFG-REST-247) |
| Cost of poor quality | Corrective card hours x rate | (E-MFG-REST-248, E-MFG-REST-249, E-MFG-REST-250, E-MFG-REST-251, E-MFG-REST-252) |
| Downtime analysis | Hours lost per machine inside a window | (E-MFG-REST-253, E-MFG-REST-254, E-MFG-REST-255) |
| Forecast (exponential smoothing) | F(t) = F(t-1) + a x (A(t-1) - F(t-1)) | (E-MFG-REST-256, E-MFG-REST-257, E-MFG-REST-258, E-MFG-REST-259, E-MFG-REST-260, E-MFG-REST-261, E-MFG-REST-262, E-MFG-REST-263, E-MFG-REST-264) |
| Job card summary | Cards open and completed | (E-MFG-REST-265, E-MFG-REST-266, E-MFG-REST-267) |
| Process loss | Loss value = loss x finished value / (output + loss) | (E-MFG-REST-332, E-MFG-REST-333, E-MFG-REST-334, E-MFG-REST-335) |
| Production analytics | Orders by status per period, with Overdue | (E-MFG-REST-336, E-MFG-REST-337, E-MFG-REST-338, E-MFG-REST-339, E-MFG-REST-340) |
| Production plan summary | Pending per item, unreplaced loss only | (E-MFG-REST-341, E-MFG-REST-342, E-MFG-REST-343, E-MFG-REST-344, E-MFG-REST-345, E-MFG-REST-346) |
| Production planning | Material allotted to open orders in order | (E-MFG-REST-347, E-MFG-REST-100, E-MFG-REST-349, E-MFG-REST-350, E-MFG-REST-351, E-MFG-REST-352, E-MFG-REST-353, E-MFG-REST-354, E-MFG-REST-355, E-MFG-REST-356, E-MFG-REST-357, E-MFG-REST-358, E-MFG-REST-359, E-MFG-REST-360, E-MFG-REST-361, E-MFG-REST-362) |
| Consumed materials | Net = consumed - returned; extra above required | (E-MFG-REST-366, E-MFG-REST-367, E-MFG-REST-368, E-MFG-REST-103) |
| Work order stock | Which orders can be built from stock, shared by start date | (E-MFG-REST-370, E-MFG-REST-371, E-MFG-REST-372, E-MFG-REST-373, E-MFG-REST-374, E-MFG-REST-375, E-MFG-REST-376, E-MFG-REST-377, E-MFG-REST-378, E-MFG-REST-379) |
| Work order summary | Status, age, pending | (E-MFG-REST-380, E-MFG-REST-381, E-MFG-REST-382, E-MFG-REST-383, E-MFG-REST-384, E-MFG-REST-385, E-MFG-REST-386, E-MFG-REST-387, E-MFG-REST-388, E-MFG-REST-389) |
| Inward: to deliver, material to receive, summary | What is still owed and expected | (E-SUBCON-295, E-SUBCON-103, E-SUBCON-297, E-SUBCON-298, E-SUBCON-299) |
| Quality inspection summary | Accepted against rejected | (E-MFG-REST-363, E-MFG-REST-364, E-MFG-REST-365) |

- The cost of poor quality, downtime, forecast, job card summary, process loss, production analytics, consumed materials, work order summary, quality inspection summary and inward order reports refuse a From date after the To date. (E-MFG-REST-248, E-MFG-REST-253, E-MFG-REST-256, E-MFG-REST-265, E-MFG-REST-332, E-MFG-REST-336, E-MFG-REST-366, E-MFG-REST-380, E-MFG-REST-363, E-SUBCON-295)
- The forecast is refused without read permission on the source document type. (E-MFG-REST-258)
- Forecast report: the first forecast is the average of the periods with a non-zero value (that period's value when the average is zero), and periods from the from date onwards stay flat. (E-MFG-REST-257, E-MFG-REST-259)
- Monthly forecast: when the from date is inside a month, that month is treated as history (only data before the from date) and the first forecast column is the following month. (E-MFG-REST-400)

## 5. Calculations in full

The numbers are invented to illustrate the rules. They are not sample data from the source.

### 1. BOM cost

A BOM makes 10 units. Components: A, 20 units at 50; sub-assembly B, 10 units at the sub BOM's unit cost 120. One operation: hour rate 300, 40 minutes, batch size 5, not fixed-time, costed by BOM quantity. Secondary lines: a scrap item (Valuation Rate 30, stock quantity 5, loss 20 percent) and a co-product (percentage of component cost, 25).

| Step | Arithmetic | Result | Rules |
|---|---|---|---|
| Raw material | 20 x 50 + 10 x 120 | 2,200 | (E-MFG-BOM-PLAN-216, E-MFG-BOM-PLAN-237) |
| Operation cost | 300 x 40 / 60 | 200 | (E-MFG-BOM-PLAN-210) |
| Charged to the BOM | 200 / 5 x 10 | 400 | (E-MFG-BOM-PLAN-212, E-MFG-BOM-PLAN-214) |
| Scrap loss quantity | min(round(5 x 20 / 100), 5) | 1 | (E-MFG-BOM-PLAN-285) |
| Scrap cost | 30 x (5 - 1) | 120 | (E-MFG-BOM-PLAN-218, E-MFG-BOM-PLAN-219) |
| Co-product cost | (2,200 - 120) x 25 / 100 | 520 | (E-MFG-BOM-PLAN-217, E-MFG-BOM-PLAN-096) |
| Finished good percentage | 100 - 25 | 75 | (E-MFG-BOM-PLAN-168) |
| Secondary total (must not exceed raw material) | 120 + 520 | 640 | (E-MFG-BOM-PLAN-169) |
| BOM total | 400 + 2,200 - 640 | 1,960 (196 per unit) | (E-MFG-BOM-PLAN-209) |

### 2. Material shortage and purchase quantity

Projected stock is 40 kg and is considered; safety stock is 10 kg; two plan rows need 100 kg and 50 kg. The item is bought in 25 kg bags (whole units only); the minimum order quantity is 60 kg. (E-MFG-BOM-PLAN-569, E-MFG-BOM-PLAN-567, E-MFG-BOM-PLAN-572, E-MFG-BOM-PLAN-571)

| Step | Row 1 | Row 2 |
|---|---|---|
| available = 40 - used | 40 - 0 = 40 | 40 - 30 = 10 |
| shortage = max(0, required - (available - 10)) | 100 - 30 = 70 | 50 - 0 = 50 |
| used after row (+ required - shortage) | 30 | 30 |
| minimum applied = min(60, shortage) | 60 | 50 |
| bags = shortage / 25 (minimum already met) | 2.8 | 2.0 |
| rounded up | 3 bags | 2 bags |

### 3. Work order limit against a plan row

A plan row has planned quantity 100 (whole units), planned loss 5 percent, over-production allowance 0. (E-MFG-BOM-PLAN-623, E-MFG-BOM-PLAN-624, E-MFG-BOM-PLAN-625, E-MFG-BOM-PLAN-626, E-MFG-BOM-PLAN-627, E-MFG-BOM-PLAN-630)

1. Order quantity before loss = 100 / 0.95 = 105.263, rounded up to 106.
2. Work order 1 is posted for 60 with no loss: committed = (60 - 3) / 0.95 = 60.
3. Maximum for work order 2 = 106 - 60 = 46. Design decision: a quantity of 46 is within the limit; 47 gets a warning by default, and the user may still go on. [decision SWEEP-R2-2]
4. Pending shown for creation = 105.263 - 60 = 45.263, rounded up to 46. (E-MFG-BOM-PLAN-630)
5. Suppose instead work order 1 produced 52 and lost 8, with loss counting towards completion. committed = max(0, 52, (60 - 8) / 0.95 = 54.737) = 54.737. Maximum = 106 - 54.737 = 51.263, rounded up to 52. The planned loss on 60 is 3, so 5 units were lost beyond plan; they free about 5.26 units of the plan row to order again, and whole-unit rounding goes in the planner's favour.

### 4. Two lead times for the same work

1,000 units at 2 minutes each, buffer 1 day, one workstation, one 8-hour shift, no daily capacity.

| Method | Arithmetic | Days | Rules |
|---|---|---|---|
| Master schedule | 2,000 / 480 + 1 = 5.167, rounded up | 6 | (E-MFG-BOM-PLAN-442, E-MFG-BOM-PLAN-443, E-MFG-BOM-PLAN-444, E-MFG-BOM-PLAN-433) |
| Requirements planning | 2,000 / 1,440 + 1 = 2.389, rounded up | 3 | (E-MFG-REST-316) |

For a cumulative case in the master schedule: an item with capacity 50 per day, quantity 120 and buffer 1 takes 3.4 days; its component takes 5 purchase days plus buffer 2 = 7. Total 10.4, rounded up to 11 days, so a delivery on 20 March 2026 releases on 9 March 2026. (E-MFG-BOM-PLAN-424, E-MFG-BOM-PLAN-433, E-MFG-BOM-PLAN-442, E-MFG-BOM-PLAN-443, E-MFG-BOM-PLAN-445)

### 5. Job card material share

The order needs 10 kg for an operation of 3 units, split into three cards of 1 unit (quantity precision 3). (E-MFG-WO-137, E-MFG-WO-139)

| Card | round(10 x running total / 3) - held by others | Share |
|---|---|---|
| 1 | 3.333 - 0 | 3.333 |
| 2 | 6.667 - 3.333 | 3.334 |
| 3 | 10.000 - 6.667 | 3.333 |

### 6. Operating cost on a manufacture entry

Actual operating cost of the order's only operation is 1,200; 100 units are completed; 40 are already manufactured and were charged 480. An entry for 30 units takes (1,200 - 480) / (100 - 40) x min(60, 30) = 360. (E-MFG-BOM-PLAN-260)

Work order total: with additional cost 100, planned 450 (300 x 90 / 60), actual 0 and no corrective cost, total = 100 + 450 = 550. Once actual cost exists it replaces planned. (E-MFG-WO-281)

### 7. Subcontracting receipt rate

The order is for 100 units with service cost 20 per unit. The receipt has 95 accepted, 0 rejected, 5 lost. Consumption is 200 kg at 10. One order cost row has 500 left and all 100 units pending. One secondary row has own cost 100, and percentage-valued secondary items take 10 percent.

| Step | Arithmetic | Result | Rules |
|---|---|---|---|
| Received | 95 + 0 + 5 | 100 | (E-SUBCON-265) |
| Material per unit | 200 x 10 / 100 | 20 | (E-SUBCON-260) |
| Share of order cost | min(1, 100 / 100) x 500 | 500 | (E-SUBCON-249, E-SUBCON-252) |
| Additional per unit | 500 / 100 | 5 | (E-SUBCON-243) |
| Secondary credit per unit | 100 / 100 | 1 | (E-SUBCON-264) |
| Rate before allocation | 20 + 20 + 5 + 0 - 1 | 44 | (E-SUBCON-264) |
| Amount | 100 x 44 x (100 - 10) / 100 | 3,960 | (E-SUBCON-265) |
| Final rate | 3,960 / 95 | 41.684 (not rounded by the step) | (E-SUBCON-265) |
| Service receipt quantity | ratio x (95 + 5) | lost units are paid | (E-SUBCON-287) |

## 6. Settings

| Setting (neutral name) | Values and default | Effect | Rules |
|---|---|---|---|
| Operations and job cards | off by default | BOM operations and job cards; cannot be turned off while in use | (E-MFG-REST-015, E-MFG-REST-160) |
| Capacity planning off | off by default | When off, cards are scheduled on capacity | (E-MFG-REST-016) (E-MFG-WO-324) |
| Planning horizon | 30 days | Latest scheduled end; zero falls back to a constant | (E-MFG-REST-016) (E-MFG-WO-326) |
| Gap between operations | 10 minutes | Scheduling gap; empty means 0 | (E-MFG-REST-016, E-MFG-REST-163) |
| Overtime; production on holidays | off | Remove slot or holiday limits | (E-MFG-REST-016, E-MFG-REST-201) |
| Consume without manufacture | off | Material consumption entries against an order; while off, such an entry gets a warning by default [decision MFG-R-065] | (E-MFG-REST-013) |
| Material cost from consumption entries | off (needs the previous) | Valuation source | (E-MFG-REST-013) |
| Consumption basis | BOM (default) or Material Transferred; a BOM may override | How consumption is proposed | (E-MFG-REST-013) (E-MFG-BOM-PLAN-289) |
| Validate components against BOM | off (BOM basis only) | Unrequired transferred items are not added | (E-MFG-REST-013) (E-MFG-WO-402) |
| Over-production, sales order | percentage, no default | Plan and order ceilings; a plan or work order above the ceiling gets a warning by default [decision SWEEP-R2-2] | (E-MFG-REST-014) (E-MFG-BOM-PLAN-486) (E-MFG-WO-285) |
| Over-production, work order | percentage, no default | Plan row, production, card limits; plan row, production and card limits are warnings by default [decision SWEEP-R2-2] | (E-MFG-REST-014) (E-MFG-WO-296, E-MFG-WO-107) |
| Completion basis | Manufactured plus Process Loss (default) or Manufactured | What completes an order | (E-MFG-REST-014) |
| Extra material transfer | percentage | Transfer and request ceiling, a warning by default [decision SWEEP-R2-2]; transfer postings use over-production when zero | (E-MFG-WO-296, E-MFG-WO-372) |
| Excess job card transfer | off | Transfer beyond requirement; while off, going beyond it gets a warning by default [decision F2] | (E-MFG-REST-015) |
| Enforce time logs | off | Posting needs complete logs | (E-MFG-REST-015) |
| Corrective cost in valuation | off | MFG-R-084 | (E-MFG-REST-015) |
| Sub-assembly costs and secondary items | off | Multi-level orders without job cards | (E-MFG-REST-017) |
| Edit required items on work order | off | Rows kept, not regenerated | (E-MFG-REST-017) |
| Daily BOM cost update | off | Scheduler refreshes costs | (E-MFG-REST-017) (E-MFG-BOM-PLAN-410) |
| Serial or batch from work order | off by default | Created at posting | (E-MFG-REST-017) (E-MFG-WO-316) |
| Stock reservation; auto reserve; partial reservation (inventory) | auto reserve off | Reservation for plans and orders | (E-MFG-BOM-PLAN-637, E-MFG-BOM-PLAN-634) |
| Blanket order allowance (selling, buying) | percentage | Ceiling on call-offs, a warning by default [decision SWEEP-R2-2] | (E-MFG-REST-150) |
| Subcontracting consumption basis (buying) | BOM or Material Transferred for Subcontract | Receipt consumption | (E-SUBCON-221) |
| Validate consumed quantity (buying) | switch | Enforces BOM minimum with transfer basis | (E-SUBCON-270) |
| Over-transfer allowance (buying); over-delivery and receipt allowance (stock) | percentage | Limits for subcontract transfer and receipt; the tests the source applies on its screens run on the server, at level warn by default [decision MFG-7] | (E-SUBCON-154) |
| Auto service purchase receipt (buying) | switch | Draft receipt on posting a subcontracting receipt, not for returns and only if the user may create purchase receipts. A failure raises an exception and the goods receipt goes through [decision SWEEP-R2-5] | (E-SUBCON-281) |
| Deliver over-produced quantity; deliver secondary items (selling) | switches | Inward deliveries | (E-SUBCON-145, E-SUBCON-146) |
| Plan options: consider projected stock, safety stock, minimum order quantity, process loss, sub-assembly netting, exploded and subcontracted items, reserve stock | per plan | Planning calculation | (E-MFG-BOM-PLAN-569, E-MFG-BOM-PLAN-573, E-MFG-BOM-PLAN-557, E-MFG-BOM-PLAN-598, E-MFG-BOM-PLAN-637) |

Plan option defaults not shown above are not stated by the rules read for this page.

## 7. Architecture-neutral requirements

Each item below is an Architecture-neutral requirement.

1. Serialise all changes against one production plan row and take its lock before the work order's. (E-MFG-BOM-PLAN-622, E-MFG-BOM-PLAN-626, E-MFG-BOM-PLAN-628, E-MFG-BOM-PLAN-629)
2. Lock the parent document while testing a shared ceiling: blanket order, work order material requests, workstation downtime. (E-MFG-BOM-PLAN-622) (E-MFG-REST-147, E-MFG-REST-158) (E-MFG-WO-372, E-MFG-WO-427)
3. Derived figures (produced, transferred, consumed, reserved, percentages, status) must be recomputed from posted records, so that cancelling and repeating give the same result. (E-MFG-WO-290, E-MFG-WO-295, E-MFG-WO-353) (E-MFG-BOM-PLAN-483, E-MFG-BOM-PLAN-639) (E-MFG-REST-156)
4. Posting and its effects must be atomic: design BOM generation, card submission with its automatic manufacture entry, subcontracting receipt posting. (E-MFG-BOM-PLAN-335, E-MFG-BOM-PLAN-336) (E-MFG-WO-205) (E-SUBCON-204, E-SUBCON-207)
5. A long job must be restartable and visible: it must not commit a partial rewrite unnoticed, must not be queued before its input is stored, and must detect a dead worker. (E-MFG-BOM-PLAN-390, E-MFG-BOM-PLAN-392, E-MFG-BOM-PLAN-393, E-MFG-BOM-PLAN-402, E-MFG-BOM-PLAN-407)
6. Only one instance of a bulk job or design generation may be queued or running. (E-MFG-BOM-PLAN-323, E-MFG-BOM-PLAN-388)
7. Create-documents actions must be idempotent: net off what exists in draft or posted form before creating more. (E-MFG-BOM-PLAN-623, E-MFG-BOM-PLAN-630, E-MFG-BOM-PLAN-515, E-MFG-BOM-PLAN-522)
8. Every operation check that the source applies only on a screen also runs on the server, so people, API callers and agents get the same answer. Each such check is at level warn by default; an entity may raise or lower it. A screen-only check found in the cited source rules and not described on this page follows the same rule. Permission checks for each document created or changed are enforced as before. [decision MFG-7] (E-MFG-BOM-PLAN-510, E-MFG-BOM-PLAN-340, E-MFG-BOM-PLAN-528) (E-MFG-WO-230, E-MFG-WO-417, E-MFG-WO-439) (E-MFG-REST-322)
9. Records must keep an audit trail; settings changes are tracked. (E-MFG-REST-012)
10. Rounding must follow the stated order; shares must use running totals or largest remainder so parts add up. (E-MFG-WO-139) (E-SUBCON-243, E-SUBCON-246) (E-MFG-REST-313)

Back-dating and reposting of stock and ledger entries are defined by the inventory and posting pages. The only manufacturing statements here are that receipt posting includes reposting. (E-SUBCON-204)

## 8. India

The four rule packages contain no India-specific rule. The items below come from research and from the platform design, and are obligations or gaps to resolve, not source behaviour.

| Topic | What the evidence says | Claims |
|---|---|---|
| [India] ITC-04 return of job-work goods | Table 5A covers returns from the original job worker, 5B returns from another worker, 5C onward supply from the worker's premises, each with losses and wastes, for registered and unregistered parties | (claim 15-147) (claim 15-148) (claim 15-149) |
| Principal's flow in a small-business product | Job work out orders, send inputs, receive finished goods, account for charges; pre-close incomplete orders | (claim 15-040) (claim 15-039) |
| Job worker's flow | Material In and Material Out record the principal's material received and goods delivered | (claim 15-233) |

- [India] Product gap: the source's subcontracting records have no statutory due date, challan reference per onward movement or return-table classification that the rules show. The new design must add them or state that another page does. Design decision: keep job-worker custody per outward challan with loss and waste, because the ITC-04 tables above need it. (claim 15-147)
- [India] The platform's posting catalogue already has job-work dispatch and receipt events (J154, which carries an eligibility check, and J155, in [the posting rule catalogue](/core/posting-rule-catalogue/)). How a subcontracting receipt and material transfer raise them must be decided with the tax engine owner.
- [India] Time limits for return of inputs and capital goods, ITC-04 periodicity, e-way bill for job work and GST on the job-work service are not specified here: the two research files for this page do not hold claims that settle them.

## 9. Competing products and user pain points

| Product | Point | Claims |
|---|---|---|
| ERPNext | Secondary Items (co-product, by-product, additional finished good) from version 16; raw material cost can be shared by percentage | (claim 15-202) (claim 15-203) |
| ERPNext | Auto reservation on posting a sales order, work order or production plan | (claim 15-013) |
| ERPNext | Projected quantity deducts production, subcontracting and plan reservations | (claim 15-238) |
| ERPNext | Multiple consumption entries against one work order; supplier processes the buyer's material | (claim 08-192) (claim 08-099) |
| Odoo | Work in progress entries reflect consumption at posting, not manufacturing progress; separate WIP and overhead accounts | (claim 15-187) (claim 15-188) |
| TallyPrime | Job work for principal and worker, batch costs and dates | (claim 15-039) (claim 15-040) (claim 15-233) (claim 15-037) |
| BUSY | Plan lists multiple units, batch dates, production and job work, BOM planning, production variance | (claim 15-226) |
| GoFrugal | A customer credits ingredient quantity settings with reducing waste (vendor testimonial) | (claim 15-066) |

No manufacturing user complaint in the two research files meets the citation bar (the community reports are of medium confidence and unaudited), so none is used.

## 10. Do not copy without a decision

| What the source does | Why it is doubtful | Rules |
|---|---|---|
| A draft plan sets pending = planned for any row lacking a sales order or a material request, which is nearly every row | Condition looks inverted | (E-MFG-BOM-PLAN-459) |
| Recombining plan rows drops packed-item and request links; refetching assembly rows leaves earlier sub-assembly and material rows in place | Lost traceability | (E-MFG-BOM-PLAN-470, E-MFG-BOM-PLAN-471) |
| Plan actions trust the form for posted state; over-production errors are swallowed | Silent partial result. Decided: the server checks posted state, at level warn by default [decision MFG-7] | (E-MFG-BOM-PLAN-510, E-MFG-BOM-PLAN-520, E-MFG-BOM-PLAN-523) (E-SUBCON-137) |
| Subcontract purchase orders are inserted without validation; a missing supplier yields an empty one; of several active subcontracting BOMs the last wins; supplier lookup ignores company | Invalid documents | (E-MFG-BOM-PLAN-517, E-MFG-BOM-PLAN-518, E-MFG-BOM-PLAN-536) |
| The same item and BOM under two manufacturing types overwrite instead of adding (medium confidence) | Under-planning | (E-MFG-BOM-PLAN-594) |
| A purchase-unit quantity is compared with a stock-unit BOM quantity | Unit error | (E-MFG-BOM-PLAN-606) |
| Sub-assembly reservations are keyed to the finished-good row (medium); auto-reserve is set even with reservation off; two paths use different default warehouses | Wrong or inconsistent reservations | (E-MFG-BOM-PLAN-635, E-MFG-BOM-PLAN-637, E-MFG-BOM-PLAN-634, E-MFG-BOM-PLAN-638) |
| Lead-time netting has no zero or negative divisor guard; order quantity is not guarded | Errors or nonsense values | (E-MFG-BOM-PLAN-268, E-MFG-BOM-PLAN-271) |
| BOM replacement and cost update commit midway; job queued before its row is committed; a dead batch leaves the log In Progress; updates bypass save validation; replacement takes no row lock | Partial, unrepeatable rewrites | (E-MFG-BOM-PLAN-388, E-MFG-BOM-PLAN-390, E-MFG-BOM-PLAN-392, E-MFG-BOM-PLAN-393, E-MFG-BOM-PLAN-396, E-MFG-BOM-PLAN-402) |
| Generated BOMs and material requests ignore permissions | Privilege bypass | (E-MFG-BOM-PLAN-340, E-MFG-BOM-PLAN-528) |
| A supplier-sourced leaf part still gets a rate in design costing, though BOMs price it zero | Inconsistent estimate | (E-MFG-BOM-PLAN-376) |
| Timer remaining test differs from the form; timer counts parallel operators separately while card time uses the union | Inconsistent time | (E-MFG-WO-243, E-MFG-WO-242, E-MFG-WO-117, E-MFG-WO-215) |
| A Stopped order can be overridden to In Process (medium); one status is spelled two ways | State integrity. Decided: a Stopped order stays Stopped until re-opened [decision MFG-R-056] | (E-MFG-WO-291, E-MFG-WO-014, E-MFG-WO-018) |
| Rows are inserted into a posted work order for unrequired transferred items | Posted document changes | (E-MFG-WO-402) |
| Project BOM lookup can return a draft or cancelled BOM; a BOM lookup has no permission check; pending quantity for new cards is taken from the client | Unsafe inputs. Decided for the pending quantity: the server uses its own figure [decision MFG-R-068] | (E-MFG-WO-411, E-MFG-WO-417, E-MFG-WO-439) |
| Only visible job cards block closing an order | Hidden open work | (E-MFG-WO-442) |
| Order transferred quantity is derived from operation completion | Differs from stock | (E-MFG-WO-169) |
| The server method for a corrective card does not repeat the screen's conditions | Weak control. Decided: the server checks them, at level warn by default [decision MFG-7] | (E-MFG-WO-230) |
| Saving a workstation overwrites user routing rates, unrounded | Lost user data | (E-MFG-REST-176, E-MFG-REST-190) |
| Slot length check ignores enabled flag and time of day; shifts cannot cross midnight; only holidays move a date | Unrealistic scheduling | (E-MFG-REST-202, E-MFG-REST-185, E-MFG-REST-191) |
| Renaming Open to Not Started changes a colour | Label used as logic | (E-MFG-REST-196, E-MFG-REST-197) |
| Planning: zero forecast is not carried; subcontracting supply has no unit conversion; order creation trusts caller rows; minimum quantity applied per row and not to work orders | Wrong supply or quantity | (E-MFG-REST-259, E-MFG-REST-298, E-MFG-REST-297, E-MFG-REST-322, E-MFG-REST-327, E-MFG-REST-329) |
| Planning uses a 24-hour day, unlike the master schedule | Two answers to one question | (E-MFG-REST-316) (E-MFG-BOM-PLAN-443, E-MFG-BOM-PLAN-444) |
| Reports: no company or permission filter, incoming value may include other lines, translated labels drive counts, one stock balance shared between outputs and materials; a report fails when all per-unit quantities are zero; an empty operation filter does not restrict | Wrong or leaking figures | (E-MFG-REST-231, E-MFG-REST-250, E-MFG-REST-333, E-MFG-REST-370, E-MFG-REST-384, E-MFG-REST-357, E-MFG-REST-359) |
| Only the first purchase order line per order and item is read in one summary | Under-reporting | (E-MFG-REST-346) |
| Exchange rate fetched from outside during item lookup | Hidden external dependency | (E-MFG-REST-132) |
| Unguarded divisions in subcontracting; no fallback without customer material | Failures or wrong limits | (E-SUBCON-131, E-SUBCON-135, E-SUBCON-265) |
| Mapped receipt amount ignores chosen quantity and loss | Wrong amount until recalculated | (E-SUBCON-188) |
| Percentages read from the live BOM; of two service rows with one key only the last counts | Figures change after the fact or are lost | (E-SUBCON-231, E-SUBCON-165) |
| A negative service receipt line can be produced; a failed automatic posting becomes a comment | Hidden failure | (E-SUBCON-290, E-SUBCON-291) |
| Inward order lines and service lines are paired by position in the browser | Wrong rows | (E-SUBCON-091, E-SUBCON-092) |
| Recalculation can move a subcontracting order out of Closed | State integrity | (E-SUBCON-132, E-SUBCON-172) |
| Finished goods lines with no resolvable inventory account and no refusal (a row without a warehouse) are skipped and only reported | Unbalanced books. Decided: the line posts to the unassigned postings account with an exception [decision MFG-R-108] | (E-SUBCON-275, E-SUBCON-277) |

## 11. Open questions

Behaviour the rules leave unsettled:

- Planning and BOM: whether the reservation methods accept a plan object; whether sub-assembly reservation keys are intended; which step can still raise over-production when a plan creates an order with validation off; cancelling a plan with posted orders relies on framework link checks. (E-MFG-BOM-PLAN-632, E-MFG-BOM-PLAN-635, E-MFG-BOM-PLAN-520, E-MFG-BOM-PLAN-493)
- Whether BOM update logs are cleared; no caller was found for two helpers; whether later validation replaces a converted variant rate; rounding of workstation rates on the form. (E-MFG-BOM-PLAN-380, E-MFG-BOM-PLAN-185, E-MFG-BOM-PLAN-434, E-MFG-BOM-PLAN-282, E-MFG-BOM-PLAN-093)
- Answered: a new plan can be flagged by automatic reservation although reservation is disabled, until the next validation clears the flag (E-MFG-BOM-PLAN-637). Still open: unit mismatch in share splitting; which package owns defaults on created documents. (E-MFG-BOM-PLAN-637, E-MFG-BOM-PLAN-606, E-MFG-BOM-PLAN-518, E-MFG-BOM-PLAN-521)
- Work orders: an undeclared tree field; transferred quantity from cards; completion with neither quantity nor end time; subcontracted card without an active subcontracting BOM; timer test; reservation flag on rebuilt rows (answered: rows generated while a new order is first validated lack it until a later validation copies it, E-MFG-WO-261); other ways to replace Stopped; exclusion of returns by purpose; client-sent pending quantity. (E-MFG-WO-030, E-MFG-WO-169, E-MFG-WO-204, E-MFG-WO-212, E-MFG-WO-243, E-MFG-WO-261, E-MFG-WO-291, E-MFG-WO-426, E-MFG-WO-439)
- Reports and lookups: contents of finished value in process loss; mandatory filters; price lookup helpers; order of planning rows and top-level warehouse; status chart labels; shared stock balance. Answered: the select permission on Blanket Order lets a role pick one in a link field without opening or editing it (E-MFG-REST-006); the Job Card Summary has no row limit (E-MFG-REST-265); on Work Order Summary charts an order with neither actual nor planned start date gets age 0, and one without a planned start date is charted in the period containing today (E-MFG-REST-382, E-MFG-REST-386). (E-MFG-REST-333, E-MFG-REST-097, E-MFG-REST-006, E-MFG-REST-025, E-MFG-REST-132, E-MFG-REST-139, E-MFG-REST-265, E-MFG-REST-304, E-MFG-REST-329, E-MFG-REST-116, E-MFG-REST-382, E-MFG-REST-386, E-MFG-REST-384, E-MFG-REST-357, E-MFG-REST-359)
- Subcontracting: return rate filters for secondary items (medium confidence); purchase receipt lines without a purchase order; a zero accepted and rejected row in the final rate step; mapped amount; producible minimum without customer material (answered: a line with no customer-provided material row that has a required quantity makes the whole call fail, E-SUBCON-135); no caller for a job card received quantity. (E-SUBCON-262, E-SUBCON-290, E-SUBCON-265, E-SUBCON-188, E-SUBCON-135, E-SUBCON-214)

Questions this page adds for the product owner:

1. Which lead-time definition wins (Calculation 4)?
2. Should an unposted or cancelled BOM ever be selectable through a project (MFG-R-050)?
3. Which work-in-progress accounting applies to material sitting in WIP and to job-worker stock, and does a manufacture entry raise its own posting event? The rules here give costs and the subcontracting receipt entries only; the work order's own journal is owned by inventory valuation and the posting engine.
4. Is blanket order part of this page or of selling and buying?

## 12. Traceability

The test hint is the subject of a test recorded in one of the cited rules. Where none matches, it is marked "(no matching test)" and is a check proposed from the requirement.

| Requirement | Rules | Test hint |
|---|---|---|
| MFG-R-001 | E-MFG-BOM-PLAN-003, E-MFG-BOM-PLAN-006, E-MFG-BOM-PLAN-008, E-MFG-BOM-PLAN-191, E-MFG-BOM-PLAN-198, E-MFG-BOM-PLAN-279, E-MFG-BOM-PLAN-072, E-MFG-BOM-PLAN-004 | Design decision: (no matching test) BOM without components is refused; a zero quantity gets a warning by default [decision SWEEP-R2-1] |
| MFG-R-002 | E-MFG-BOM-PLAN-016, E-MFG-BOM-PLAN-017, E-MFG-BOM-PLAN-018, E-MFG-BOM-PLAN-019, E-MFG-BOM-PLAN-178, E-MFG-BOM-PLAN-091, E-MFG-BOM-PLAN-193, E-MFG-BOM-PLAN-152, E-MFG-BOM-PLAN-194, E-MFG-BOM-PLAN-195, E-MFG-BOM-PLAN-175, E-MFG-BOM-PLAN-177, E-MFG-BOM-PLAN-216, E-MFG-BOM-PLAN-656 | conversion factor follows changed uom |
| MFG-R-003 | E-MFG-BOM-PLAN-024, E-MFG-BOM-PLAN-025, E-MFG-BOM-PLAN-160 | fg item not allowed in secondary items |
| MFG-R-004 | E-MFG-BOM-PLAN-020, E-MFG-BOM-PLAN-021, E-MFG-BOM-PLAN-232, E-MFG-BOM-PLAN-174, E-MFG-BOM-PLAN-229, E-MFG-BOM-PLAN-230, E-MFG-BOM-PLAN-231, E-MFG-BOM-PLAN-077, E-MFG-BOM-PLAN-189, E-MFG-BOM-PLAN-190, E-MFG-BOM-PLAN-073 | new BOM with operations needs operations enabled |
| MFG-R-005 | E-MFG-BOM-PLAN-156, E-MFG-BOM-PLAN-157, E-MFG-BOM-PLAN-158, E-MFG-BOM-PLAN-159, E-MFG-BOM-PLAN-154, E-MFG-BOM-PLAN-155, E-MFG-BOM-PLAN-202, E-MFG-BOM-PLAN-203, E-MFG-BOM-PLAN-206 | operation BOM materials expand on single pass submit |
| MFG-R-006 | E-MFG-BOM-PLAN-153, E-MFG-BOM-PLAN-179, E-MFG-BOM-PLAN-191, E-MFG-BOM-PLAN-195, E-MFG-BOM-PLAN-198, E-MFG-BOM-PLAN-199, E-MFG-BOM-PLAN-226, E-MFG-BOM-PLAN-249, E-MFG-BOM-PLAN-657 | do not include manufacturing and fixed items |
| MFG-R-007 | E-MFG-BOM-PLAN-200, E-MFG-BOM-PLAN-201 | BOM recursion transitive |
| MFG-R-008 | E-MFG-BOM-PLAN-092, E-MFG-BOM-PLAN-187, E-MFG-BOM-PLAN-188, E-MFG-BOM-PLAN-166, E-MFG-BOM-PLAN-227 | default BOM |
| MFG-R-009 | E-MFG-BOM-PLAN-002, E-MFG-BOM-PLAN-080, E-MFG-BOM-PLAN-148, E-MFG-BOM-PLAN-149, E-MFG-BOM-PLAN-150 | version index |
| MFG-R-010 | E-MFG-BOM-PLAN-280, E-MFG-BOM-PLAN-281, E-MFG-BOM-PLAN-083 | variant BOM keeps quantity per unit of the template |
| MFG-R-011 | E-MFG-BOM-PLAN-221, E-MFG-BOM-PLAN-222, E-MFG-BOM-PLAN-223, E-MFG-BOM-PLAN-224, E-MFG-BOM-PLAN-225, E-MFG-BOM-PLAN-286 | exploded items ignore phantom process loss |
| MFG-R-012 | E-MFG-BOM-PLAN-145, E-MFG-BOM-PLAN-146, E-MFG-BOM-PLAN-276, E-MFG-BOM-PLAN-277 | BOM tree representation |
| MFG-R-013 | E-MFG-BOM-PLAN-180, E-MFG-BOM-PLAN-219, E-MFG-BOM-PLAN-236, E-MFG-BOM-PLAN-237, E-MFG-BOM-PLAN-239, E-MFG-BOM-PLAN-240, E-MFG-BOM-PLAN-181, E-MFG-BOM-PLAN-005, E-MFG-BOM-PLAN-216 | valuation rate ignores stock of other company |
| MFG-R-014 | E-MFG-BOM-PLAN-192, E-MFG-BOM-PLAN-196, E-MFG-BOM-PLAN-197 | price list in BOM currency uses BOM conversion rate |
| MFG-R-015 | E-MFG-BOM-PLAN-210, E-MFG-BOM-PLAN-212, E-MFG-BOM-PLAN-214, E-MFG-BOM-PLAN-213, E-MFG-BOM-PLAN-215, E-MFG-BOM-PLAN-211 | BOM cost with fg based operating cost |
| MFG-R-016 | E-MFG-BOM-PLAN-096, E-MFG-BOM-PLAN-168, E-MFG-BOM-PLAN-217, E-MFG-BOM-PLAN-218, E-MFG-BOM-PLAN-219, E-MFG-BOM-PLAN-285, E-MFG-BOM-PLAN-169, E-MFG-BOM-PLAN-170, E-MFG-BOM-PLAN-661 | valuation rate secondary item cost net of process loss |
| MFG-R-017 | E-MFG-BOM-PLAN-095, E-MFG-BOM-PLAN-097, E-MFG-BOM-PLAN-209, E-MFG-BOM-PLAN-216 | base costs are rounded for foreign currency BOM |
| MFG-R-018 | E-MFG-BOM-PLAN-233, E-MFG-BOM-PLAN-234 | clearing process loss percentage clears process loss quantity |
| MFG-R-019 | E-MFG-BOM-PLAN-182, E-MFG-BOM-PLAN-183, E-MFG-BOM-PLAN-184 | update cost saves the stored BOM not the posted one |
| MFG-R-020 | E-MFG-BOM-PLAN-396, E-MFG-BOM-PLAN-398, E-MFG-BOM-PLAN-399, E-MFG-BOM-PLAN-400, E-MFG-BOM-PLAN-401, E-MFG-BOM-PLAN-408, E-MFG-BOM-PLAN-384, E-MFG-BOM-PLAN-385, E-MFG-BOM-PLAN-386, E-MFG-BOM-PLAN-387 | replace refuses semi finished goods operation BOMs |
| MFG-R-021 | E-MFG-BOM-PLAN-391, E-MFG-BOM-PLAN-403, E-MFG-BOM-PLAN-404, E-MFG-BOM-PLAN-407, E-MFG-BOM-PLAN-410, E-MFG-BOM-PLAN-042, E-MFG-BOM-PLAN-388, E-MFG-BOM-PLAN-411, E-MFG-BOM-PLAN-392, E-MFG-BOM-PLAN-667 | update cost without leaf BOMs completes |
| MFG-R-022 | E-MFG-BOM-PLAN-029, E-MFG-BOM-PLAN-031, E-MFG-BOM-PLAN-032, E-MFG-BOM-PLAN-034, E-MFG-BOM-PLAN-036, E-MFG-BOM-PLAN-037, E-MFG-BOM-PLAN-038, E-MFG-BOM-PLAN-039, E-MFG-BOM-PLAN-040, E-MFG-BOM-PLAN-293, E-MFG-BOM-PLAN-337 | finished run does not stay in progress |
| MFG-R-023 | E-MFG-BOM-PLAN-300, E-MFG-BOM-PLAN-301, E-MFG-BOM-PLAN-302, E-MFG-BOM-PLAN-303, E-MFG-BOM-PLAN-304, E-MFG-BOM-PLAN-305, E-MFG-BOM-PLAN-325, E-MFG-BOM-PLAN-326, E-MFG-BOM-PLAN-327, E-MFG-BOM-PLAN-353, E-MFG-BOM-PLAN-328, E-MFG-BOM-PLAN-332 | design file must be a step or csv file |
| MFG-R-024 | E-MFG-BOM-PLAN-140, E-MFG-BOM-PLAN-362, E-MFG-BOM-PLAN-363, E-MFG-BOM-PLAN-364, E-MFG-BOM-PLAN-365, E-MFG-BOM-PLAN-366, E-MFG-BOM-PLAN-367, E-MFG-BOM-PLAN-368, E-MFG-BOM-PLAN-317, E-MFG-BOM-PLAN-318, E-MFG-BOM-PLAN-123 | create items makes items only for parts used in BOMs |
| MFG-R-025 | E-MFG-BOM-PLAN-319, E-MFG-BOM-PLAN-322, E-MFG-BOM-PLAN-323, E-MFG-BOM-PLAN-335, E-MFG-BOM-PLAN-336, E-MFG-BOM-PLAN-340, E-MFG-BOM-PLAN-346, E-MFG-BOM-PLAN-347, E-MFG-BOM-PLAN-348, E-MFG-BOM-PLAN-355, E-MFG-BOM-PLAN-356, E-MFG-BOM-PLAN-357, E-MFG-BOM-PLAN-358 | create BOMs needs submitted design |
| MFG-R-026 | E-MFG-BOM-PLAN-309, E-MFG-BOM-PLAN-310, E-MFG-BOM-PLAN-311, E-MFG-BOM-PLAN-312, E-MFG-BOM-PLAN-313, E-MFG-BOM-PLAN-663 | revision changes need read permission on the previous revision |
| MFG-R-027 | E-MFG-BOM-PLAN-369, E-MFG-BOM-PLAN-370, E-MFG-BOM-PLAN-371, E-MFG-BOM-PLAN-372, E-MFG-BOM-PLAN-373, E-MFG-BOM-PLAN-374, E-MFG-BOM-PLAN-375, E-MFG-BOM-PLAN-376, E-MFG-BOM-PLAN-378, E-MFG-BOM-PLAN-379 | assembly cost is the cost of its raw materials |
| MFG-R-028 | E-MFG-BOM-PLAN-066, E-MFG-BOM-PLAN-067, E-MFG-BOM-PLAN-641, E-MFG-BOM-PLAN-642, E-MFG-BOM-PLAN-643, E-MFG-BOM-PLAN-644, E-MFG-BOM-PLAN-645, E-MFG-BOM-PLAN-646, E-MFG-BOM-PLAN-647, E-MFG-BOM-PLAN-648, E-MFG-BOM-PLAN-649 | selected items need no demand quantity |
| MFG-R-029 | E-MFG-BOM-PLAN-414, E-MFG-BOM-PLAN-415, E-MFG-BOM-PLAN-416, E-MFG-BOM-PLAN-417, E-MFG-BOM-PLAN-425, E-MFG-BOM-PLAN-651, E-MFG-BOM-PLAN-652, E-MFG-BOM-PLAN-428, E-MFG-BOM-PLAN-429, E-MFG-BOM-PLAN-430, E-MFG-BOM-PLAN-447, E-MFG-BOM-PLAN-426, E-MFG-BOM-PLAN-431, E-MFG-BOM-PLAN-432 | delivery schedules leave out delivered and closed orders |
| MFG-R-030 | E-MFG-BOM-PLAN-424, E-MFG-BOM-PLAN-433, E-MFG-BOM-PLAN-442, E-MFG-BOM-PLAN-443, E-MFG-BOM-PLAN-444, E-MFG-BOM-PLAN-445 | cumulative lead time follows the longest path |
| MFG-R-031 | E-MFG-BOM-PLAN-058, E-MFG-BOM-PLAN-059, E-MFG-BOM-PLAN-060, E-MFG-BOM-PLAN-061, E-MFG-BOM-PLAN-062, E-MFG-BOM-PLAN-063, E-MFG-BOM-PLAN-064, E-MFG-BOM-PLAN-474, E-MFG-BOM-PLAN-475, E-MFG-BOM-PLAN-539, E-MFG-BOM-PLAN-476, E-MFG-BOM-PLAN-477, E-MFG-BOM-PLAN-478, E-MFG-BOM-PLAN-479, E-MFG-BOM-PLAN-480, E-MFG-BOM-PLAN-481 | consolidated orders make one row and record planned quantity |
| MFG-R-032 | E-MFG-BOM-PLAN-451, E-MFG-BOM-PLAN-453, E-MFG-BOM-PLAN-454, E-MFG-BOM-PLAN-462, E-MFG-BOM-PLAN-463 | row warehouse of another company is rejected |
| MFG-R-033 | E-MFG-BOM-PLAN-485, E-MFG-BOM-PLAN-486, E-MFG-BOM-PLAN-487, E-MFG-BOM-PLAN-547, E-MFG-BOM-PLAN-491, E-MFG-BOM-PLAN-551, E-MFG-BOM-PLAN-480 | planned quantity of bundle component on two rows |
| MFG-R-034 | E-MFG-BOM-PLAN-529, E-MFG-BOM-PLAN-530, E-MFG-BOM-PLAN-531, E-MFG-BOM-PLAN-532, E-MFG-BOM-PLAN-533, E-MFG-BOM-PLAN-534, E-MFG-BOM-PLAN-535, E-MFG-BOM-PLAN-536, E-MFG-BOM-PLAN-537, E-MFG-BOM-PLAN-061, E-MFG-REST-034 | remaining sub assembly stock consumed across finished goods |
| MFG-R-035 | E-MFG-BOM-PLAN-591, E-MFG-BOM-PLAN-598, E-MFG-BOM-PLAN-562, E-MFG-BOM-PLAN-563, E-MFG-BOM-PLAN-565, E-MFG-BOM-PLAN-677 | sub assembly rows are not requested as raw materials |
| MFG-R-036 | E-MFG-BOM-PLAN-569, E-MFG-BOM-PLAN-567, E-MFG-BOM-PLAN-570, E-MFG-BOM-PLAN-571, E-MFG-BOM-PLAN-572, E-MFG-BOM-PLAN-579, E-MFG-BOM-PLAN-580, E-MFG-BOM-PLAN-566 | min order quantity keeps small shortages in purchase uom |
| MFG-R-037 | E-MFG-BOM-PLAN-573, E-MFG-BOM-PLAN-574, E-MFG-BOM-PLAN-575, E-MFG-BOM-PLAN-576, E-MFG-BOM-PLAN-577 | minimum order quantity surplus carries across sales orders |
| MFG-R-038 | E-MFG-BOM-PLAN-593, E-MFG-BOM-PLAN-602, E-MFG-BOM-PLAN-603, E-MFG-BOM-PLAN-605, E-MFG-BOM-PLAN-606, E-MFG-BOM-PLAN-607, E-MFG-BOM-PLAN-608 | material request quantity purchase and material transfer |
| MFG-R-039 | E-MFG-BOM-PLAN-502, E-MFG-BOM-PLAN-503, E-MFG-BOM-PLAN-538, E-MFG-BOM-PLAN-505, E-MFG-BOM-PLAN-506, E-MFG-BOM-PLAN-511, E-MFG-BOM-PLAN-538 | set status requires write permission |
| MFG-R-040 | E-MFG-BOM-PLAN-520, E-MFG-BOM-PLAN-513, E-MFG-BOM-PLAN-514, E-MFG-BOM-PLAN-520, E-MFG-BOM-PLAN-610, E-MFG-BOM-PLAN-510 | repeated create does not duplicate drafts |
| MFG-R-041 | E-MFG-BOM-PLAN-515, E-MFG-BOM-PLAN-516, E-MFG-BOM-PLAN-517, E-MFG-BOM-PLAN-518, E-MFG-BOM-PLAN-623 | subcontract purchase order fills ordered quantity |
| MFG-R-042 | E-MFG-BOM-PLAN-522, E-MFG-BOM-PLAN-523, E-MFG-BOM-PLAN-524, E-MFG-BOM-PLAN-525, E-MFG-BOM-PLAN-526, E-MFG-BOM-PLAN-527, E-MFG-BOM-PLAN-528 | partial material request keeps the plan open for requests |
| MFG-R-043 | E-MFG-BOM-PLAN-622, E-MFG-BOM-PLAN-623, E-MFG-BOM-PLAN-624, E-MFG-BOM-PLAN-625, E-MFG-BOM-PLAN-626, E-MFG-BOM-PLAN-627, E-MFG-BOM-PLAN-628, E-MFG-BOM-PLAN-629 | whole number sub assembly rounds up for process loss |
| MFG-R-044 | E-MFG-BOM-PLAN-630 | whole number replacement rounds up |
| MFG-R-045 | E-MFG-BOM-PLAN-482, E-MFG-BOM-PLAN-483, E-MFG-BOM-PLAN-484, E-MFG-BOM-PLAN-639, E-MFG-BOM-PLAN-640 | subcontracting receipt sets the accepted sub assembly received quantity |
| MFG-R-046 | E-MFG-BOM-PLAN-492, E-MFG-BOM-PLAN-493, E-MFG-BOM-PLAN-499, E-MFG-BOM-PLAN-611, E-MFG-BOM-PLAN-612, E-MFG-BOM-PLAN-613, E-MFG-BOM-PLAN-614, E-MFG-BOM-PLAN-615, E-MFG-BOM-PLAN-502 | reserved quantity for production plan for work order |
| MFG-R-047 | E-MFG-BOM-PLAN-494, E-MFG-BOM-PLAN-501, E-MFG-BOM-PLAN-631, E-MFG-BOM-PLAN-632, E-MFG-BOM-PLAN-633, E-MFG-BOM-PLAN-634, E-MFG-BOM-PLAN-636 | stock reservation against production plan |
| MFG-R-048 | E-MFG-BOM-PLAN-493, E-MFG-BOM-PLAN-496, E-MFG-BOM-PLAN-497, E-MFG-BOM-PLAN-500, E-MFG-BOM-PLAN-631 | (no matching test) cancel a plan with draft work orders and see them deleted |
| MFG-R-049 | E-MFG-WO-001, E-MFG-WO-002, E-MFG-WO-003, E-MFG-WO-004, E-MFG-WO-005, E-MFG-WO-006, E-MFG-WO-007, E-MFG-WO-008, E-MFG-WO-009, E-MFG-WO-010, E-MFG-WO-011, E-MFG-WO-012, E-MFG-WO-013, E-MFG-WO-349 | (no matching test) work order with zero quantity is refused |
| MFG-R-050 | E-MFG-WO-410, E-MFG-WO-411, E-MFG-WO-412, E-MFG-WO-490 | variant work order requires the template row in stock uom |
| MFG-R-051 | E-MFG-WO-002, E-MFG-WO-357, E-MFG-WO-358, E-MFG-WO-266, E-MFG-WO-256, E-MFG-WO-359, E-MFG-WO-360, E-MFG-WO-413, E-MFG-WO-414, E-MFG-WO-361 | changed header source warehouse wins over BOM rows |
| MFG-R-052 | E-MFG-WO-336, E-MFG-WO-337, E-MFG-WO-338, E-MFG-WO-339, E-MFG-WO-340, E-MFG-WO-341, E-MFG-WO-342, E-MFG-WO-433, E-MFG-WO-267, E-MFG-WO-268, E-MFG-WO-269, E-MFG-WO-270 | multi level operation time with batch size |
| MFG-R-053 | E-MFG-WO-255, E-MFG-WO-348, E-MFG-WO-349, E-MFG-WO-351, E-MFG-WO-258, E-MFG-WO-280, E-MFG-WO-263, E-MFG-WO-306, E-MFG-WO-271, E-MFG-WO-350, E-MFG-WO-323 | WIP warehouse required when tracking semi finished goods |
| MFG-R-054 | E-MFG-WO-272, E-MFG-WO-273, E-MFG-WO-285, E-MFG-WO-287, E-MFG-WO-434, E-MFG-WO-435, E-MFG-WO-259 | closed work order keeps produced quantity on sales order |
| MFG-R-055 | E-MFG-WO-249, E-MFG-WO-250, E-MFG-WO-352 | work order completed on manufactured quantity makes lost quantity again |
| MFG-R-056 | E-MFG-WO-288, E-MFG-WO-290, E-MFG-WO-291, E-MFG-WO-292, E-MFG-WO-293, E-MFG-WO-436, E-MFG-WO-437, E-MFG-WO-442 | job card cancel keeps closed and stopped status |
| MFG-R-057 | E-MFG-WO-307, E-MFG-WO-309, E-MFG-WO-329, E-MFG-WO-460, E-MFG-WO-461, E-MFG-WO-463 | planned quantity leaves out process loss |
| MFG-R-058 | E-MFG-WO-310, E-MFG-WO-311, E-MFG-WO-312, E-MFG-WO-328, E-MFG-WO-442 | close work order |
| MFG-R-059 | E-MFG-WO-316, E-MFG-WO-317, E-MFG-WO-318, E-MFG-WO-319, E-MFG-WO-320, E-MFG-WO-321, E-MFG-WO-322, E-MFG-WO-489 | auto serial no batch creation |
| MFG-R-060 | E-MFG-WO-452, E-MFG-WO-453, E-MFG-WO-454, E-MFG-WO-455, E-MFG-WO-458, E-MFG-WO-464, E-MFG-WO-465, E-MFG-WO-418 | material request quantity scales with requested quantity |
| MFG-R-061 | E-MFG-WO-372, E-MFG-WO-427 | material request allows transfer extra materials percentage |
| MFG-R-062 | E-MFG-WO-353, E-MFG-WO-363, E-MFG-WO-364, E-MFG-WO-365, E-MFG-WO-366, E-MFG-WO-367, E-MFG-WO-373, E-MFG-WO-374, E-MFG-WO-375, E-MFG-WO-364, E-MFG-WO-424, E-MFG-WO-368, E-MFG-WO-369, E-MFG-WO-295, E-MFG-WO-296, E-MFG-WO-298, E-MFG-WO-401, E-MFG-WO-402 | job card transfer takes only its operation rows |
| MFG-R-063 | E-MFG-WO-228, E-MFG-WO-229, E-MFG-WO-466 | return components within job card transfer |
| MFG-R-064 | E-MFG-WO-313, E-MFG-WO-370, E-MFG-WO-371, E-MFG-WO-375, E-MFG-WO-376, E-MFG-WO-377, E-MFG-WO-378, E-MFG-WO-386, E-MFG-WO-387, E-MFG-WO-388, E-MFG-WO-389, E-MFG-WO-390, E-MFG-WO-399, E-MFG-WO-404 | consumption is shared over row reservations of one material |
| MFG-R-065 | E-MFG-WO-208, E-MFG-WO-418, E-MFG-WO-419, E-MFG-BOM-PLAN-289, E-MFG-WO-209, E-MFG-WO-304, E-MFG-REST-392 | make stock entry for customer provided item |
| MFG-R-066 | E-MFG-WO-299, E-MFG-WO-300, E-MFG-WO-420 | manufacture cannot be cancelled below the disassembled quantity |
| MFG-R-067 | E-MFG-WO-380, E-MFG-WO-382, E-MFG-WO-383, E-MFG-WO-384, E-MFG-WO-385 | create BOM keeps fixed and batch operation times |
| MFG-R-068 | E-MFG-WO-324, E-MFG-WO-439, E-MFG-WO-440, E-MFG-WO-441, E-MFG-WO-446, E-MFG-WO-449, E-MFG-WO-450, E-MFG-WO-107 | Design decision: (no matching test) card quantities above the over-production limit get a warning by default [decision SWEEP-R2-2] |
| MFG-R-069 | E-MFG-WO-135, E-MFG-WO-136, E-MFG-WO-137, E-MFG-WO-138, E-MFG-WO-139, E-MFG-WO-140 | (no matching test) three equal cards of 10 kg over 3 units share to 10 kg |
| MFG-R-070 | E-MFG-WO-122, E-MFG-WO-123, E-MFG-WO-124, E-MFG-WO-125, E-MFG-WO-126, E-MFG-WO-127, E-MFG-WO-128, E-MFG-WO-129, E-MFG-WO-130, E-MFG-WO-131, E-MFG-WO-132, E-MFG-WO-326, E-MFG-WO-327 | (no matching test) no free workstation of the type refuses scheduling |
| MFG-R-071 | E-MFG-WO-177, E-MFG-WO-482, E-MFG-WO-195, E-MFG-WO-197, E-MFG-WO-198, E-MFG-WO-118, E-MFG-WO-119, E-MFG-WO-120, E-MFG-WO-196, E-MFG-WO-117, E-MFG-WO-215, E-MFG-WO-480 | two operators on one job charge the workstation once |
| MFG-R-072 | E-MFG-WO-199, E-MFG-WO-200, E-MFG-WO-201, E-MFG-WO-111, E-MFG-WO-203, E-MFG-WO-110, E-MFG-WO-111, E-MFG-WO-121, E-MFG-WO-154, E-MFG-WO-206 | completion keeps process loss across cycles |
| MFG-R-073 | E-MFG-WO-114, E-MFG-WO-158, E-MFG-WO-180, E-MFG-WO-181, E-MFG-WO-182, E-MFG-WO-183, E-MFG-WO-184, E-MFG-WO-185, E-MFG-WO-186, E-MFG-WO-187 | Design decision: (no matching test) card exceeding the earlier operation completed quantity gets a warning by default [decision SWEEP-R2-2] |
| MFG-R-074 | E-MFG-WO-144, E-MFG-WO-145, E-MFG-WO-146, E-MFG-WO-147, E-MFG-WO-148, E-MFG-WO-149, E-MFG-WO-150, E-MFG-WO-188, E-MFG-WO-104 | (no matching test) posting a paused card is warned about and can go on [decision MFG-R-071] |
| MFG-R-075 | E-MFG-WO-155, E-MFG-WO-156, E-MFG-WO-159, E-MFG-WO-344, E-MFG-WO-345, E-MFG-WO-444, E-MFG-WO-445 | operation targets include upstream process loss |
| MFG-R-076 | E-MFG-WO-302, E-MFG-WO-303, E-MFG-WO-304 | semi fg process loss of an intermediate operation rolls up to work order |
| MFG-R-077 | E-MFG-WO-106, E-MFG-WO-160, E-MFG-WO-161, E-MFG-WO-162, E-MFG-WO-161, E-MFG-WO-164, E-MFG-WO-165, E-MFG-WO-166, E-MFG-WO-167, E-MFG-WO-168, E-MFG-WO-220, E-MFG-WO-221, E-MFG-WO-222, E-MFG-WO-223, E-MFG-WO-224, E-MFG-WO-225, E-MFG-WO-226, E-MFG-REST-396 | job card material request is not capped with excess transfer |
| MFG-R-078 | E-MFG-WO-205, E-MFG-WO-207, E-MFG-WO-208, E-MFG-WO-209, E-MFG-WO-210, E-MFG-WO-262 | semi fg produced quantity across split job cards |
| MFG-R-079 | E-MFG-WO-157, E-MFG-WO-230 | corrective costing |
| MFG-R-080 | E-MFG-WO-212, E-MFG-WO-213 | (no matching test) no open quantity left refuses the purchase order |
| MFG-R-081 | E-MFG-WO-191, E-MFG-WO-231, E-MFG-WO-232, E-MFG-WO-233, E-MFG-WO-234, E-MFG-WO-235, E-MFG-WO-236, E-MFG-WO-237, E-MFG-WO-236, E-MFG-WO-239, E-MFG-WO-240, E-MFG-WO-241, E-MFG-WO-242, E-MFG-WO-243, E-MFG-WO-244, E-MFG-WO-245, E-MFG-WO-246, E-MFG-WO-247, E-MFG-REST-192, E-MFG-REST-193, E-MFG-REST-194, E-MFG-REST-206, E-MFG-WO-227, E-MFG-REST-207, E-MFG-REST-398 | no timer action for read only user |
| MFG-R-082 | E-MFG-WO-281, E-MFG-WO-282, E-MFG-WO-284 | planned operating cost |
| MFG-R-083 | E-MFG-BOM-PLAN-252, E-MFG-BOM-PLAN-253, E-MFG-BOM-PLAN-254, E-MFG-BOM-PLAN-255, E-MFG-BOM-PLAN-256, E-MFG-BOM-PLAN-257, E-MFG-BOM-PLAN-258, E-MFG-BOM-PLAN-259, E-MFG-BOM-PLAN-260, E-MFG-BOM-PLAN-261, E-MFG-BOM-PLAN-262, E-MFG-BOM-PLAN-263, E-MFG-BOM-PLAN-267, E-MFG-BOM-PLAN-265, E-MFG-BOM-PLAN-266, E-MFG-BOM-PLAN-267 | operating cost without workstation costs is charged per unit |
| MFG-R-084 | E-MFG-BOM-PLAN-268, E-MFG-BOM-PLAN-269, E-MFG-BOM-PLAN-270 | semi fg corrective operation cost is spread over finished good quantity |
| MFG-R-085 | E-MFG-BOM-PLAN-287, E-MFG-BOM-PLAN-288 | set op cost and secondary items from sub assemblies |
| MFG-R-086 | E-MFG-BOM-PLAN-271, E-MFG-BOM-PLAN-272, E-MFG-BOM-PLAN-273, E-MFG-BOM-PLAN-274, E-MFG-BOM-PLAN-275 | subcontracted final operation books work order costs |
| MFG-R-087 | E-MFG-REST-021, E-MFG-REST-022, E-MFG-REST-037, E-MFG-REST-165, E-MFG-REST-166, E-MFG-REST-175, E-MFG-REST-176, E-MFG-REST-177 | (no matching test) routing with decreasing sequence numbers is refused |
| MFG-R-088 | E-MFG-REST-040, E-MFG-REST-041, E-MFG-REST-042, E-MFG-REST-182, E-MFG-REST-183, E-MFG-REST-186, E-MFG-REST-187, E-MFG-REST-209, E-MFG-REST-210, E-MFG-REST-211, E-MFG-REST-212, E-MFG-REST-213, E-MFG-REST-184, E-MFG-REST-185, E-MFG-REST-189 | (no matching test) overlapping enabled working slots are refused |
| MFG-R-089 | E-MFG-REST-009, E-MFG-REST-158, E-MFG-REST-159 | (no matching test) overlapping downtime is refused; touching ends accepted |
| MFG-R-090 | E-MFG-REST-012, E-MFG-REST-013, E-MFG-REST-014, E-MFG-REST-015, E-MFG-REST-016, E-MFG-REST-017, E-MFG-REST-160 | (no matching test) turning operations off with a BOM using them is refused |
| MFG-R-091 | E-MFG-REST-268, E-MFG-REST-269, E-MFG-REST-270, E-MFG-REST-271, E-MFG-REST-272, E-MFG-REST-310, E-MFG-REST-312, E-MFG-REST-311, E-MFG-REST-279, E-MFG-REST-313, E-MFG-REST-311, E-MFG-REST-312, E-MFG-REST-313 | overlapping forecast periods use up demand in any row order |
| MFG-R-092 | E-MFG-REST-288, E-MFG-REST-291, E-MFG-REST-292, E-MFG-REST-293, E-MFG-REST-294, E-MFG-REST-295, E-MFG-REST-296, E-MFG-REST-297, E-MFG-REST-298, E-MFG-REST-320, E-MFG-REST-321, E-MFG-REST-273, E-MFG-REST-318, E-MFG-REST-319, E-MFG-REST-301, E-MFG-REST-304, E-MFG-REST-315, E-MFG-REST-290, E-MFG-REST-316, E-MFG-BOM-PLAN-443 | free stock counts a work order reservation once |
| MFG-R-093 | E-MFG-REST-324, E-MFG-REST-322, E-MFG-REST-323, E-MFG-REST-324, E-MFG-REST-325, E-MFG-REST-326, E-MFG-REST-327, E-MFG-REST-328, E-MFG-REST-329, E-MFG-REST-330, E-MFG-REST-331, E-MFG-REST-403 | make order creates draft purchase and work orders |
| MFG-R-094 | E-MFG-REST-002, E-MFG-REST-003, E-MFG-REST-124, E-MFG-REST-125, E-MFG-REST-126, E-MFG-REST-127 | Design decision: (no matching test) call-off above quantity plus allowance gets a warning by default [decision SWEEP-R2-2] |
| MFG-R-095 | E-MFG-REST-147, E-MFG-REST-148, E-MFG-REST-149, E-MFG-REST-150, E-MFG-REST-151, E-MFG-REST-152, E-MFG-REST-153, E-MFG-REST-154, E-MFG-REST-155, E-MFG-REST-156 | Design decision: (no matching test) order above the blanket quantity plus allowance gets a warning by default [decision SWEEP-R2-2] |
| MFG-R-096 | E-SUBCON-001, E-SUBCON-107, E-SUBCON-108, E-SUBCON-109, E-SUBCON-110, E-SUBCON-111, E-SUBCON-112 | (no matching test) second active subcontracting BOM for a finished good is refused |
| MFG-R-097 | E-SUBCON-118, E-SUBCON-119 | (no matching test) changing only the service quantity recomputes the goods quantity |
| MFG-R-098 | E-SUBCON-158, E-SUBCON-159, E-SUBCON-160, E-SUBCON-161, E-SUBCON-171, E-SUBCON-162, E-SUBCON-176 | (no matching test) order from a closed purchase order is refused |
| MFG-R-099 | E-SUBCON-163, E-SUBCON-164, E-SUBCON-165, E-SUBCON-166, E-SUBCON-167 | (no matching test) line rate equals material plus service plus additional cost |
| MFG-R-100 | E-SUBCON-168, E-SUBCON-169, E-SUBCON-172, E-SUBCON-173, E-SUBCON-174, E-SUBCON-175, E-SUBCON-318 | (no matching test) closing releases reservations |
| MFG-R-101 | E-SUBCON-071, E-SUBCON-073, E-SUBCON-308, E-SUBCON-179, E-SUBCON-180, E-SUBCON-181, E-SUBCON-182, E-SUBCON-183, E-SUBCON-316, E-SUBCON-072 | (no matching test) transfer beyond requirement plus allowance is warned |
| MFG-R-102 | E-SUBCON-188, E-SUBCON-189, E-SUBCON-215, E-SUBCON-217, E-SUBCON-198, E-SUBCON-201, E-SUBCON-209, E-SUBCON-269 | (no matching test) accepted equal to rejected warehouse is refused |
| MFG-R-103 | E-SUBCON-200, E-SUBCON-221, E-SUBCON-270, E-SUBCON-271 | BOM required quantity validation based on transfer |
| MFG-R-104 | E-SUBCON-240, E-SUBCON-241, E-SUBCON-260, E-SUBCON-242, E-SUBCON-243, E-SUBCON-244, E-SUBCON-245, E-SUBCON-246, E-SUBCON-247, E-SUBCON-248, E-SUBCON-249, E-SUBCON-250, E-SUBCON-251, E-SUBCON-252, E-SUBCON-253, E-SUBCON-254, E-SUBCON-255, E-SUBCON-256, E-SUBCON-257, E-SUBCON-258, E-SUBCON-264, E-SUBCON-265 | receipt of two orders takes each order share of additional costs |
| MFG-R-105 | E-SUBCON-222, E-SUBCON-229, E-SUBCON-232, E-SUBCON-233, E-SUBCON-234, E-SUBCON-235, E-SUBCON-236, E-SUBCON-237, E-SUBCON-238, E-SUBCON-239, E-SUBCON-268 | secondary items for subcontracting receipt |
| MFG-R-106 | E-SUBCON-202, E-SUBCON-226, E-SUBCON-315, E-SUBCON-253, E-SUBCON-254, E-SUBCON-255, E-SUBCON-256, E-SUBCON-261, E-SUBCON-262, E-SUBCON-263, E-SUBCON-266, E-SUBCON-283, E-SUBCON-284 | return of accepted quantity values goods at receipt rate |
| MFG-R-107 | E-SUBCON-204, E-SUBCON-207 | (no matching test) a failed posting leaves no stock or ledger entries |
| MFG-R-108 | E-SUBCON-274, E-SUBCON-275, E-SUBCON-276, E-SUBCON-277, E-SUBCON-278, E-SUBCON-279, E-SUBCON-280 | subcontracting receipt for service expense account |
| MFG-R-109 | E-SUBCON-281, E-SUBCON-285, E-SUBCON-286, E-SUBCON-287, E-SUBCON-288, E-SUBCON-289, E-SUBCON-292, E-SUBCON-293 | purchase receipt keeps purchase order currency |
| MFG-R-110 | E-SUBCON-004, E-SUBCON-010, E-SUBCON-121, E-SUBCON-122, E-SUBCON-123, E-SUBCON-124, E-SUBCON-125, E-SUBCON-126, E-SUBCON-127, E-SUBCON-128, E-SUBCON-011, E-SUBCON-093 | (no matching test) finished good without customer material is refused |
| MFG-R-111 | E-SUBCON-135, E-SUBCON-136, E-SUBCON-137, E-SUBCON-139, E-SUBCON-140, E-SUBCON-141, E-SUBCON-142, E-SUBCON-143, E-MFG-WO-264, E-MFG-WO-265 | (no matching test) producible quantity is the smallest material ratio |
| MFG-R-112 | E-SUBCON-145, E-SUBCON-146, E-SUBCON-147, E-SUBCON-148 | (no matching test) delivery limited to lower of ordered and produced |
| MFG-R-113 | E-SUBCON-130, E-SUBCON-131, E-SUBCON-132, E-SUBCON-133, E-SUBCON-306, E-SUBCON-153 | (no matching test) full delivery shows Delivered |
| MFG-R-114 | E-MFG-REST-333, E-MFG-REST-341, E-MFG-REST-370, E-MFG-REST-222, E-MFG-REST-223, E-MFG-REST-224, E-MFG-REST-225, E-MFG-REST-226, E-MFG-REST-227, E-MFG-REST-228, E-MFG-REST-229, E-MFG-REST-230, E-MFG-REST-231, E-MFG-REST-232, E-MFG-REST-233, E-MFG-REST-234, E-MFG-REST-235, E-MFG-REST-236, E-MFG-REST-237, E-MFG-REST-238, E-MFG-REST-239, E-MFG-REST-240, E-MFG-REST-241, E-MFG-REST-242, E-MFG-REST-243, E-MFG-REST-244, E-MFG-REST-245, E-MFG-REST-246, E-MFG-REST-247, E-MFG-REST-248, E-MFG-REST-249, E-MFG-REST-250, E-MFG-REST-251, E-MFG-REST-252, E-MFG-REST-253, E-MFG-REST-254, E-MFG-REST-255, E-MFG-REST-256, E-MFG-REST-257, E-MFG-REST-258, E-MFG-REST-259, E-MFG-REST-260, E-MFG-REST-261, E-MFG-REST-262, E-MFG-REST-263, E-MFG-REST-264, E-MFG-REST-265, E-MFG-REST-266, E-MFG-REST-267, E-MFG-REST-332, E-MFG-REST-334, E-MFG-REST-335, E-MFG-REST-336, E-MFG-REST-337, E-MFG-REST-338, E-MFG-REST-339, E-MFG-REST-340, E-MFG-REST-342, E-MFG-REST-343, E-MFG-REST-344, E-MFG-REST-345, E-MFG-REST-346, E-MFG-REST-347, E-MFG-REST-100, E-MFG-REST-349, E-MFG-REST-350, E-MFG-REST-351, E-MFG-REST-352, E-MFG-REST-353, E-MFG-REST-354, E-MFG-REST-355, E-MFG-REST-356, E-MFG-REST-357, E-MFG-REST-358, E-MFG-REST-359, E-MFG-REST-360, E-MFG-REST-361, E-MFG-REST-362, E-MFG-REST-366, E-MFG-REST-367, E-MFG-REST-368, E-MFG-REST-103, E-MFG-REST-371, E-MFG-REST-372, E-MFG-REST-373, E-MFG-REST-374, E-MFG-REST-375, E-MFG-REST-376, E-MFG-REST-377, E-MFG-REST-378, E-MFG-REST-379, E-MFG-REST-380, E-MFG-REST-381, E-MFG-REST-382, E-MFG-REST-383, E-MFG-REST-384, E-MFG-REST-385, E-MFG-REST-386, E-MFG-REST-387, E-MFG-REST-388, E-MFG-REST-389, E-SUBCON-295, E-SUBCON-103, E-SUBCON-297, E-SUBCON-298, E-SUBCON-299, E-MFG-REST-363, E-MFG-REST-364, E-MFG-REST-365, E-MFG-REST-400 | process loss value for intermediate operation |
