# Bills of material, production planning and scheduling (E-MFG-BOM-PLAN)

This chapter is a guide to the rules in research/kb/rules/E-MFG-BOM-PLAN.jsonl. Numbers such as E-MFG-BOM-PLAN-001 are rule ids; the rules hold the exact conditions, formulas and citations.

## Purpose and scope

The package describes what a product is made of, how that recipe is built and costed, and how demand is turned into Work Orders, subcontract Purchase Orders, Material Requests and stock reservations. It has six parts:

1. The bill of materials (BOM): structure, validation, costing, tree and comparison.
2. The BOM Creator: building a multi-level product from a CAD (STEP) or CSV file or by hand, then generating one BOM per item.
3. The BOM Update Tool and BOM Update Log: replacing a BOM everywhere and recosting all BOMs.
4. Sales Forecast and Master Production Schedule: demand by item, date and warehouse, with lead times.
5. Production Plan: demand, sub-assemblies, raw material needs, documents created from the plan and reservations.
6. Pieces that live in other documents: operating cost on Manufacture and subcontracting entries, Work Order limits against a plan, subcontract Purchase Order lines.

Work Order execution and Job Cards belong to other packages; this package covers only what they read from or write back to BOMs and plans.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| BOM | Recipe that makes a quantity of one item | item, quantity, currency, costing basis, cost totals, routing, process loss, phantom, default and active flags | Child tables below; may use other BOMs as sub BOMs; may come from a BOM Creator | Submittable; is_active and is_default editable after submission E-MFG-BOM-PLAN-001, E-MFG-BOM-PLAN-003, E-MFG-BOM-PLAN-004 |
| BOM Item | Component line | item, quantity, unit, conversion factor, rate, sub BOM, supplier sourced, do not explode | Child of BOM | With parent E-MFG-BOM-PLAN-015, E-MFG-BOM-PLAN-016, E-MFG-BOM-PLAN-017, E-MFG-BOM-PLAN-018, E-MFG-BOM-PLAN-019 |
| BOM Operation | Production step | operation, workstation or type, minutes, hour rate, batch size, output item and step BOM for semi-finished goods | Child of BOM | With parent E-MFG-BOM-PLAN-020, E-MFG-BOM-PLAN-021, E-MFG-BOM-PLAN-022, E-MFG-BOM-PLAN-023 |
| BOM Secondary Item | Co-product, by-product, scrap or extra finished good | type, quantity, process loss, valuation type, cost or allocation percentage | Child of BOM | With parent E-MFG-BOM-PLAN-024, E-MFG-BOM-PLAN-025 |
| BOM Explosion Item | Flattened list of leaf materials | item, stock quantity, rate, consumption per finished unit | Child of BOM, rebuilt on save | Read only E-MFG-BOM-PLAN-026, E-MFG-BOM-PLAN-027 |
| BOM Website Item | Component line for web display | item, name, description, quantity, image | Child table | E-MFG-BOM-PLAN-048, E-MFG-BOM-PLAN-049 |
| BOM Website Operation | Operation line for web display | operation, minutes, workstation, images | Child table | E-MFG-BOM-PLAN-050 |
| BOM Creator | Design workspace for a multi-level product | finished item, source file, costing settings, revision, status, error log | Child tables below; generates BOMs | Submittable, amendable through revisions E-MFG-BOM-PLAN-028, E-MFG-BOM-PLAN-029, E-MFG-BOM-PLAN-030, E-MFG-BOM-PLAN-031, E-MFG-BOM-PLAN-032, E-MFG-BOM-PLAN-033, E-MFG-BOM-PLAN-034, E-MFG-BOM-PLAN-035 |
| BOM Creator Item | Part node of the design tree | part number and name, node and parent numbers, item, quantity, flags, change flag | Child of BOM Creator | E-MFG-BOM-PLAN-036, E-MFG-BOM-PLAN-037, E-MFG-BOM-PLAN-038 |
| BOM Creator Operation | Planned operation of a design node | operation, workstation type, minutes, output node or item | Child of BOM Creator | E-MFG-BOM-PLAN-039 |
| BOM Creator Material | Material assigned to a node or operation | design node, operation, source operation or part node or item, quantity | Child of BOM Creator | E-MFG-BOM-PLAN-040 |
| BOM Update Log | One replacement or cost-update run | current and new BOM, update type, status, current level, batches | Has BOM Update Batch rows | Submittable; no cancel right E-MFG-BOM-PLAN-041, E-MFG-BOM-PLAN-042, E-MFG-BOM-PLAN-043 |
| BOM Update Batch | One batch of BOMs at one level | level, batch number, BOM list, Pending or Completed | Child of BOM Update Log | E-MFG-BOM-PLAN-044 |
| BOM Update Tool | Single-record control page | current BOM, new BOM, two buttons | Creates BOM Update Log | Not submittable E-MFG-BOM-PLAN-045, E-MFG-BOM-PLAN-046, E-MFG-BOM-PLAN-047 |
| Master Production Schedule | Time-phased demand and release dates | company, from and to date, parent warehouse, forecast, sources, items | Child table below; reads Sales Orders, Material Requests, Sales Forecast | Not submittable, renamable E-MFG-BOM-PLAN-051, E-MFG-BOM-PLAN-052, E-MFG-BOM-PLAN-053, E-MFG-BOM-PLAN-054 |
| Master Production Schedule Item | One demand line | item, warehouse, delivery date, planned quantity, cumulative lead time, release date, BOM, unit | Child of Master Production Schedule | E-MFG-BOM-PLAN-055 |
| Production Plan | Plan that turns demand into documents | company, source type, assembly rows, sub-assembly rows, material rows, warehouses, options, totals, status | Reads Sales Orders and Material Requests; creates Work Orders, Purchase Orders, Material Requests, reservations. Its own row tables are defined outside this package | Submittable, amendable E-MFG-BOM-PLAN-056, E-MFG-BOM-PLAN-057, E-MFG-BOM-PLAN-058, E-MFG-BOM-PLAN-059, E-MFG-BOM-PLAN-060, E-MFG-BOM-PLAN-061, E-MFG-BOM-PLAN-062, E-MFG-BOM-PLAN-063, E-MFG-BOM-PLAN-064 |
| Sales Forecast | Demand estimate per item and period | company, items, parent warehouse, from date, number of periods, frequency, status | Child table below; feeds one Master Production Schedule | Submittable E-MFG-BOM-PLAN-065, E-MFG-BOM-PLAN-066, E-MFG-BOM-PLAN-067, E-MFG-BOM-PLAN-068 |
| Sales Forecast Item | One forecast line | item, unit, delivery date, demand quantity, warehouse | Child of Sales Forecast | E-MFG-BOM-PLAN-069 |

## Lifecycle and states

### BOM

- Draft, submitted, cancelled. Active and default flags stay editable after submission, and ticking default forces active E-MFG-BOM-PLAN-004, E-MFG-BOM-PLAN-092.
- Submit updates the item's default BOM, the originating BOM Creator, and warns if a perpetual-inventory company has no operating cost account E-MFG-BOM-PLAN-164, E-MFG-BOM-PLAN-165, E-MFG-BOM-PLAN-167.
- Cancel clears active and default, is refused while the BOM is used elsewhere, then reassigns the default E-MFG-BOM-PLAN-166, E-MFG-BOM-PLAN-187, E-MFG-BOM-PLAN-188.
- A change after submission rechecks links and default handling E-MFG-BOM-PLAN-171. Reactivation needs active submitted sub BOMs E-MFG-BOM-PLAN-226; deactivation or cancel is blocked while an active parent BOM or an active Subcontracting BOM uses it E-MFG-BOM-PLAN-227.
- A new BOM is named from the item code and a three digit index, within 140 characters. The first lookup in practice finds nothing, so the index starts at 1; a higher index is computed only when that name already exists E-MFG-BOM-PLAN-148, E-MFG-BOM-PLAN-149, E-MFG-BOM-PLAN-150.

### BOM Creator

Status is derived, in order: Draft, Cancelled, Superseded (a submitted revision exists), Completed (all BOMs exist), otherwise submitted states, with In Progress and Failed set by the background job E-MFG-BOM-PLAN-293, E-MFG-BOM-PLAN-337. A submitted design can be edited only while Submitted or Failed; imported CAD parts cannot be removed E-MFG-BOM-PLAN-292, E-MFG-BOM-PLAN-309, E-MFG-BOM-PLAN-310. Changes to a finished design need a new revision E-MFG-BOM-PLAN-312, E-MFG-BOM-PLAN-313. Submit and cancel also refresh the previous revision's status E-MFG-BOM-PLAN-291.

### BOM Update Log

Queued, In Progress, Completed, Failed or Cancelled. Submitting queues the job E-MFG-BOM-PLAN-389; discarding a draft marks it Cancelled E-MFG-BOM-PLAN-383. A replacement goes In Progress and then finishes or fails E-MFG-BOM-PLAN-390, E-MFG-BOM-PLAN-407. A cost update moves level by level E-MFG-BOM-PLAN-391, E-MFG-BOM-PLAN-394.

### Production Plan

- Stored status follows the document state (Draft, Submitted, Cancelled). Produced quantity above zero gives In Process or Completed. Unless Completed, Material Requested applies when every raw material row with a quantity is fully requested, and In Process applies (overriding it) when any row has an ordered quantity E-MFG-BOM-PLAN-503, E-MFG-BOM-PLAN-505, E-MFG-BOM-PLAN-506. The list shows Submitted as Not Started and hides Closed E-MFG-BOM-PLAN-117.
- Completed means every assembly row has planned minus produced below 0.000001 and every submitted Work Order of the plan that is not Closed or Stopped is Completed E-MFG-BOM-PLAN-538, E-MFG-BOM-PLAN-538.
- Closed is set by hand on a submitted plan, needs write permission, releases untouched reservations and recalculates bins; reopening derives the status again E-MFG-BOM-PLAN-501, E-MFG-BOM-PLAN-502. A closed or completed plan creates no new documents E-MFG-BOM-PLAN-511.
- Discard of a draft writes Cancelled E-MFG-BOM-PLAN-449.
- Progress from Work Orders updates produced and pending quantities and can change the status; entering or leaving Completed recalculates reserved stock E-MFG-BOM-PLAN-482, E-MFG-BOM-PLAN-483, E-MFG-BOM-PLAN-484.

### Sales Forecast and Master Production Schedule

A new forecast starts as Planned E-MFG-BOM-PLAN-641; discard or cancel writes Cancelled E-MFG-BOM-PLAN-646. It becomes MPS Generated while any schedule refers to it and returns to Planned otherwise E-MFG-BOM-PLAN-440, E-MFG-BOM-PLAN-441, E-MFG-BOM-PLAN-653.

## Main flows

### Authoring and saving a BOM

1. Pick the finished item (stock item, or non-stock item for a phantom BOM) and quantity E-MFG-BOM-PLAN-003, E-MFG-BOM-PLAN-072, E-MFG-BOM-PLAN-279, E-MFG-BOM-PLAN-191.
2. Optionally choose a routing; its operations replace the table, ordered by sequence and position. A disabled routing is refused when newly set E-MFG-BOM-PLAN-087, E-MFG-BOM-PLAN-173, E-MFG-BOM-PLAN-174, E-MFG-BOM-PLAN-229, E-MFG-BOM-PLAN-230, E-MFG-BOM-PLAN-231.
3. Enter components. The form and server fill description, unit, conversion factor, sub BOM, rate and flags; only empty fields are filled on save, and a value of zero counts as empty; a component that may be exploded and names no sub BOM receives the item's default BOM E-MFG-BOM-PLAN-088, E-MFG-BOM-PLAN-089, E-MFG-BOM-PLAN-175, E-MFG-BOM-PLAN-177, E-MFG-BOM-PLAN-178. Missing conversion factors are filled or refreshed E-MFG-BOM-PLAN-152, E-MFG-BOM-PLAN-161, E-MFG-BOM-PLAN-193, E-MFG-BOM-PLAN-194.
4. For semi-finished goods tracking, give each step an output item, mark exactly one final step and attach materials to steps, by hand or by importing a step BOM E-MFG-BOM-PLAN-074, E-MFG-BOM-PLAN-100, E-MFG-BOM-PLAN-154, E-MFG-BOM-PLAN-155, E-MFG-BOM-PLAN-156, E-MFG-BOM-PLAN-202, E-MFG-BOM-PLAN-203, E-MFG-BOM-PLAN-204, E-MFG-BOM-PLAN-205, E-MFG-BOM-PLAN-206, E-MFG-BOM-PLAN-207.
5. Validation runs in a fixed order E-MFG-BOM-PLAN-153: route and company, operations setting, item and currencies, operation outputs and materials, exchange rates and row details, material checks, routing and operations, quantities and costs, then semi-finished goods, secondary items and cost allocation. Missing conversion factors are filled before validation E-MFG-BOM-PLAN-152, and recursion is checked when the document is saved E-MFG-BOM-PLAN-200.
6. After saving, the cached child list is cleared and recursion checked E-MFG-BOM-PLAN-163, E-MFG-BOM-PLAN-200, E-MFG-BOM-PLAN-201.

### Building BOMs from a design (BOM Creator)

1. Create the design, attach a STEP or CSV file or enter parts by hand E-MFG-BOM-PLAN-118, E-MFG-BOM-PLAN-119, E-MFG-BOM-PLAN-120, E-MFG-BOM-PLAN-119.
2. The file is read into a tree E-MFG-BOM-PLAN-300, E-MFG-BOM-PLAN-325, E-MFG-BOM-PLAN-326, E-MFG-BOM-PLAN-327, E-MFG-BOM-PLAN-328, E-MFG-BOM-PLAN-329, E-MFG-BOM-PLAN-330, E-MFG-BOM-PLAN-331, E-MFG-BOM-PLAN-332, E-MFG-BOM-PLAN-333; A STEP design is refused when more than 5000 part nodes are expanded, counting a shared part each time it appears E-MFG-BOM-PLAN-141, E-MFG-BOM-PLAN-332. Quantities in a STEP file are the number of usage links between a parent and a child E-MFG-BOM-PLAN-331.
3. Rows are created or merged with existing work; manual rows survive re-import (the unit conversion factor, model file and placements of an old file row are not carried over), and parts are identified by their path E-MFG-BOM-PLAN-301, E-MFG-BOM-PLAN-302, E-MFG-BOM-PLAN-303, E-MFG-BOM-PLAN-304, E-MFG-BOM-PLAN-305, E-MFG-BOM-PLAN-353.
4. Parts are matched to items: earlier designs, item code, then fuzzy code and name comparison with description evidence. Suggestions below 70 are dropped and only a single best score of at least 90 is preselected E-MFG-BOM-PLAN-140, E-MFG-BOM-PLAN-315, E-MFG-BOM-PLAN-123, E-MFG-BOM-PLAN-361, E-MFG-BOM-PLAN-362, E-MFG-BOM-PLAN-363, E-MFG-BOM-PLAN-364, E-MFG-BOM-PLAN-365, E-MFG-BOM-PLAN-366, E-MFG-BOM-PLAN-367, E-MFG-BOM-PLAN-368.
5. Missing items can be created in bulk E-MFG-BOM-PLAN-123, E-MFG-BOM-PLAN-124, E-MFG-BOM-PLAN-317, E-MFG-BOM-PLAN-318.
6. Every save runs a fixed pipeline: reset changed parts, import, name, costing E-MFG-BOM-PLAN-290, E-MFG-BOM-PLAN-295, E-MFG-BOM-PLAN-307, E-MFG-BOM-PLAN-308, E-MFG-BOM-PLAN-311.
7. Submit, then request BOM creation. All plan problems are reported together; a background job builds BOMs bottom up, reuses BOMs already made from this design, submits each without permission checks, and rolls back entirely on any error E-MFG-BOM-PLAN-319, E-MFG-BOM-PLAN-322, E-MFG-BOM-PLAN-323, E-MFG-BOM-PLAN-335, E-MFG-BOM-PLAN-336, E-MFG-BOM-PLAN-338, E-MFG-BOM-PLAN-339, E-MFG-BOM-PLAN-340.
8. The build plan is either the part tree E-MFG-BOM-PLAN-354, E-MFG-BOM-PLAN-355, E-MFG-BOM-PLAN-356, E-MFG-BOM-PLAN-357, E-MFG-BOM-PLAN-358, E-MFG-BOM-PLAN-359, E-MFG-BOM-PLAN-360 or the operation and material tables E-MFG-BOM-PLAN-341, E-MFG-BOM-PLAN-342, E-MFG-BOM-PLAN-343, E-MFG-BOM-PLAN-344, E-MFG-BOM-PLAN-345, E-MFG-BOM-PLAN-346, E-MFG-BOM-PLAN-347, E-MFG-BOM-PLAN-348, E-MFG-BOM-PLAN-349, E-MFG-BOM-PLAN-350, E-MFG-BOM-PLAN-351, E-MFG-BOM-PLAN-352; the choice depends on per-operation item production E-MFG-BOM-PLAN-314, E-MFG-BOM-PLAN-334.
9. A later change is a new revision, with an added, removed and changed comparison E-MFG-BOM-PLAN-125, E-MFG-BOM-PLAN-312, E-MFG-BOM-PLAN-313. A BOM's components can be copied into a design as a tree E-MFG-BOM-PLAN-324. Inserting a revision that has a design file reads the file again, so file parts removed earlier come back E-MFG-BOM-PLAN-663.

### Updating BOMs in bulk

1. Replacement: the tool creates a BOM Update Log of type Replace BOM E-MFG-BOM-PLAN-408, E-MFG-BOM-PLAN-412. It checks that both BOMs exist, differ, make the same item, the new one is submitted and active, and the current one is not an operation BOM of a semi-finished goods BOM E-MFG-BOM-PLAN-382, E-MFG-BOM-PLAN-384, E-MFG-BOM-PLAN-385, E-MFG-BOM-PLAN-386, E-MFG-BOM-PLAN-387. The request also needs write permission on the current BOM and on every ancestor of both BOMs, and read permission on the new one; only the two names are recorded E-MFG-BOM-PLAN-408, E-MFG-BOM-PLAN-666.
2. The job repoints component and operation references, then recosts all ancestors, children first, refusing recursion E-MFG-BOM-PLAN-390, E-MFG-BOM-PLAN-396, E-MFG-BOM-PLAN-398, E-MFG-BOM-PLAN-399, E-MFG-BOM-PLAN-400, E-MFG-BOM-PLAN-401. Recursion created by the repointing is only detected inside the job. A failed batch stops later batches but keeps the costs already committed E-MFG-BOM-PLAN-396, E-MFG-BOM-PLAN-397, E-MFG-BOM-PLAN-402.
3. Cost update: by button or daily E-MFG-BOM-PLAN-409, E-MFG-BOM-PLAN-410, E-MFG-BOM-PLAN-411. A new cost update is refused while the newest unfinished cost update log was modified within the last day (in practice today); older unfinished logs do not block, and a draft log counts too. A request made by hand goes through the same test E-MFG-BOM-PLAN-388, E-MFG-BOM-PLAN-667. Leaf BOMs form level 0; each level is split into batches of at most 7000 E-MFG-BOM-PLAN-391, E-MFG-BOM-PLAN-392, E-MFG-BOM-PLAN-404.
4. Each batch recosts its BOMs under row locks with periodic commits E-MFG-BOM-PLAN-397, E-MFG-BOM-PLAN-402; a scheduled resume job advances to parents whose children are all done E-MFG-BOM-PLAN-393, E-MFG-BOM-PLAN-394, E-MFG-BOM-PLAN-395, E-MFG-BOM-PLAN-403, E-MFG-BOM-PLAN-405, E-MFG-BOM-PLAN-406.

### From forecast to schedule

1. Enter items and periods on a Sales Forecast and generate demand rows: one per item and period; the action replaces existing rows E-MFG-BOM-PLAN-647, E-MFG-BOM-PLAN-648, E-MFG-BOM-PLAN-649, E-MFG-BOM-PLAN-650.
2. Submit; from a Planned forecast create a Master Production Schedule E-MFG-BOM-PLAN-135, E-MFG-BOM-PLAN-651, E-MFG-BOM-PLAN-652. The new schedule takes the forecast's items, derives its end date from the forecast periods and fetches actual demand E-MFG-BOM-PLAN-652.
3. Optionally fetch Sales Orders and Material Requests E-MFG-BOM-PLAN-435, E-MFG-BOM-PLAN-436, E-MFG-BOM-PLAN-437, E-MFG-BOM-PLAN-438, E-MFG-BOM-PLAN-439. The two empty lists mean opposite things: an empty Sales Order list reads every open order of the company, while an empty Material Request list takes no request demand E-MFG-BOM-PLAN-669, E-MFG-BOM-PLAN-670.
4. Get actual demand: the items table is emptied, then filled from Sales Order lines (delivery schedule entries take precedence, less delivered quantity) and listed Material Requests, inside the date window, grouped by item, date and warehouse E-MFG-BOM-PLAN-413, E-MFG-BOM-PLAN-425, E-MFG-BOM-PLAN-426, E-MFG-BOM-PLAN-427, E-MFG-BOM-PLAN-428, E-MFG-BOM-PLAN-429, E-MFG-BOM-PLAN-430, E-MFG-BOM-PLAN-431, E-MFG-BOM-PLAN-432, E-MFG-BOM-PLAN-434, E-MFG-BOM-PLAN-447. A fetch discards earlier rows and user edits, adds no forecast quantity, and re-saves a saved schedule; the two demand sources are not netted against each other E-MFG-BOM-PLAN-413, E-MFG-BOM-PLAN-425.
5. Release date is delivery date minus the cumulative lead time along the longest BOM path E-MFG-BOM-PLAN-420, E-MFG-BOM-PLAN-421, E-MFG-BOM-PLAN-422, E-MFG-BOM-PLAN-423, E-MFG-BOM-PLAN-424, E-MFG-BOM-PLAN-433, E-MFG-BOM-PLAN-442, E-MFG-BOM-PLAN-443, E-MFG-BOM-PLAN-444, E-MFG-BOM-PLAN-445.
6. The planning report can be opened from the schedule E-MFG-BOM-PLAN-132, E-MFG-BOM-PLAN-446.

### Production Plan

1. Choose Sales Order or Material Request as the source and fetch documents with filters E-MFG-BOM-PLAN-465, E-MFG-BOM-PLAN-581, E-MFG-BOM-PLAN-467, E-MFG-BOM-PLAN-468, E-MFG-BOM-PLAN-469, E-MFG-BOM-PLAN-472, E-MFG-BOM-PLAN-581, E-MFG-BOM-PLAN-582, E-MFG-BOM-PLAN-583, E-MFG-BOM-PLAN-619, E-MFG-BOM-PLAN-620, E-MFG-BOM-PLAN-588.
2. Get items: pending quantity per order line or request line, with the item's BOM; bundle components are handled separately; optionally lines sharing a BOM are combined, with reference rows back to the order lines E-MFG-BOM-PLAN-470, E-MFG-BOM-PLAN-471, E-MFG-BOM-PLAN-473, E-MFG-BOM-PLAN-474, E-MFG-BOM-PLAN-475, E-MFG-BOM-PLAN-476, E-MFG-BOM-PLAN-477, E-MFG-BOM-PLAN-478, E-MFG-BOM-PLAN-479, E-MFG-BOM-PLAN-480, E-MFG-BOM-PLAN-481, E-MFG-BOM-PLAN-458, E-MFG-BOM-PLAN-596, E-MFG-BOM-PLAN-609.
3. Get sub-assemblies: explode each BOM level by level, net projected stock, produce one row per sub-assembly with manufacturing type and supplier, optionally combine identical rows E-MFG-BOM-PLAN-529, E-MFG-BOM-PLAN-530, E-MFG-BOM-PLAN-531, E-MFG-BOM-PLAN-532, E-MFG-BOM-PLAN-533, E-MFG-BOM-PLAN-534, E-MFG-BOM-PLAN-535, E-MFG-BOM-PLAN-536, E-MFG-BOM-PLAN-537.
4. Get raw materials: collect from flattened BOMs or through planned sub-assemblies, compute shortages, apply units and minimum order quantities, optionally propose transfers E-MFG-BOM-PLAN-589, E-MFG-BOM-PLAN-590, E-MFG-BOM-PLAN-591, E-MFG-BOM-PLAN-592, E-MFG-BOM-PLAN-593, E-MFG-BOM-PLAN-594, E-MFG-BOM-PLAN-595, E-MFG-BOM-PLAN-597, E-MFG-BOM-PLAN-598, E-MFG-BOM-PLAN-599, E-MFG-BOM-PLAN-600, E-MFG-BOM-PLAN-601, E-MFG-BOM-PLAN-602, E-MFG-BOM-PLAN-603, E-MFG-BOM-PLAN-604.
5. Submit: check Sales Order limits, then update bins, order lines, row links and reservations E-MFG-BOM-PLAN-485, E-MFG-BOM-PLAN-492.
6. Create Work Orders and subcontract Purchase Orders E-MFG-BOM-PLAN-510, E-MFG-BOM-PLAN-520, E-MFG-BOM-PLAN-513, E-MFG-BOM-PLAN-514, E-MFG-BOM-PLAN-520, E-MFG-BOM-PLAN-521, E-MFG-BOM-PLAN-517, E-MFG-BOM-PLAN-519, and Material Requests E-MFG-BOM-PLAN-522, E-MFG-BOM-PLAN-523, E-MFG-BOM-PLAN-524, E-MFG-BOM-PLAN-525, E-MFG-BOM-PLAN-526, E-MFG-BOM-PLAN-527, E-MFG-BOM-PLAN-528.
7. Work Orders report production back; cancel deletes draft Work Orders, restores order line quantities and releases reservations E-MFG-BOM-PLAN-483, E-MFG-BOM-PLAN-493, E-MFG-BOM-PLAN-496, E-MFG-BOM-PLAN-500.

## Further details by topic

- BOM fields: component and secondary tables, read only totals, process loss, operating cost basis, project and description E-MFG-BOM-PLAN-008, E-MFG-BOM-PLAN-009, E-MFG-BOM-PLAN-010, E-MFG-BOM-PLAN-011, E-MFG-BOM-PLAN-012. Secondary item details are filled on save without a rate E-MFG-BOM-PLAN-176.
- Design files: accepted formats, mapped fields and CSV headings; header values copied to generated BOMs E-MFG-BOM-PLAN-137, E-MFG-BOM-PLAN-138, E-MFG-BOM-PLAN-139.
- Plan documents: Work Order data for finished goods E-MFG-BOM-PLAN-507; subcontract quantity already ordered and the net still to order E-MFG-BOM-PLAN-515, E-MFG-BOM-PLAN-516.

## Calculations

### BOM structure and quantities

- Stock quantity is quantity times conversion factor E-MFG-BOM-PLAN-091, E-MFG-BOM-PLAN-193. Whole-number units must have whole quantities E-MFG-BOM-PLAN-195.
- A BOM's good quantity is quantity minus process loss quantity, or the quantity (or 1) when that is not positive E-MFG-BOM-PLAN-286. Tree quantities multiply per-unit quantities down the levels E-MFG-BOM-PLAN-144, E-MFG-BOM-PLAN-145, E-MFG-BOM-PLAN-146, E-MFG-BOM-PLAN-147.
- Process loss quantity is quantity times percentage over 100, rounded; secondary rows are capped at their stock quantity E-MFG-BOM-PLAN-233, E-MFG-BOM-PLAN-234, E-MFG-BOM-PLAN-285.
- The exploded table takes direct components or the sub BOM's exploded rows scaled per good unit, merged by item (and operation) with quantity-weighted rates; consumption per unit divides by the BOM quantity, not the good quantity, and rows without an operation are ordered by the first character of the item code only E-MFG-BOM-PLAN-208, E-MFG-BOM-PLAN-220, E-MFG-BOM-PLAN-221, E-MFG-BOM-PLAN-222, E-MFG-BOM-PLAN-223, E-MFG-BOM-PLAN-224, E-MFG-BOM-PLAN-225.
- Requested quantities of BOM items are summed per unit of output and scaled; phantom rows are expanded E-MFG-BOM-PLAN-242, E-MFG-BOM-PLAN-243, E-MFG-BOM-PLAN-244, E-MFG-BOM-PLAN-245, E-MFG-BOM-PLAN-246, E-MFG-BOM-PLAN-247. By default only stock items are returned, the exploded list is read (semi-finished goods BOMs always read direct rows), quantities are in the stock unit and nothing is rounded E-MFG-BOM-PLAN-242, E-MFG-BOM-PLAN-243.

### BOM costs

- Rate source: customer-provided and supplier-sourced items cost zero; a sub BOM's unit cost may be used; otherwise Valuation Rate, Last Purchase Rate or Price List, divided into BOM currency E-MFG-BOM-PLAN-180, E-MFG-BOM-PLAN-181, E-MFG-BOM-PLAN-219, E-MFG-BOM-PLAN-236, E-MFG-BOM-PLAN-237, E-MFG-BOM-PLAN-238, E-MFG-BOM-PLAN-239, E-MFG-BOM-PLAN-240. Exchange rates E-MFG-BOM-PLAN-196, E-MFG-BOM-PLAN-197, E-MFG-BOM-PLAN-192. A missing costing basis means Valuation Rate. Price list rates fall back to the template item and then, for a zero price, to the last purchase price; valuation comes from stock balances, then the latest stock ledger entry, then the Item E-MFG-BOM-PLAN-180, E-MFG-BOM-PLAN-237, E-MFG-BOM-PLAN-239, E-MFG-BOM-PLAN-240.
- Row amounts and consumption per unit E-MFG-BOM-PLAN-095, E-MFG-BOM-PLAN-216. Sub assembly unit cost is company total cost over good quantity and is written to parent rows E-MFG-BOM-PLAN-182, E-MFG-BOM-PLAN-183, E-MFG-BOM-PLAN-184, E-MFG-BOM-PLAN-185, E-MFG-BOM-PLAN-186.
- Operations: hour rate from workstation or type divided by the conversion rate; cost is rate times minutes over 60; batch or BOM-quantity costing divides by batch size E-MFG-BOM-PLAN-093, E-MFG-BOM-PLAN-094, E-MFG-BOM-PLAN-210, E-MFG-BOM-PLAN-212, E-MFG-BOM-PLAN-213, E-MFG-BOM-PLAN-214, E-MFG-BOM-PLAN-215. Without operations, a cost per finished quantity can be used E-MFG-BOM-PLAN-211. Tree-wide per-unit operating cost E-MFG-BOM-PLAN-284.
- Secondary items: Valuation Rate and Manual rows keep their own cost; percentage rows share raw material cost less those own costs; the finished good keeps the rest. Percentages must total 100 and secondary cost may not exceed raw material cost E-MFG-BOM-PLAN-096, E-MFG-BOM-PLAN-098, E-MFG-BOM-PLAN-099, E-MFG-BOM-PLAN-168, E-MFG-BOM-PLAN-169, E-MFG-BOM-PLAN-170, E-MFG-BOM-PLAN-217, E-MFG-BOM-PLAN-218, E-MFG-BOM-PLAN-235, E-MFG-BOM-PLAN-287. Rows that together exceed 100 percent are not caught by the total check E-MFG-BOM-PLAN-170. Without a default target warehouse, valuation-rate secondary items are valued over all warehouses of the company E-MFG-BOM-PLAN-219, E-MFG-BOM-PLAN-661.
- Total cost is operating plus raw material less secondary item cost E-MFG-BOM-PLAN-097, E-MFG-BOM-PLAN-209.
- Template and variant BOMs: variant rows replace template rows scaled by the BOM quantity E-MFG-BOM-PLAN-083, E-MFG-BOM-PLAN-084, E-MFG-BOM-PLAN-280, E-MFG-BOM-PLAN-281, E-MFG-BOM-PLAN-282, E-MFG-BOM-PLAN-083. The amount of an appended variant row is not recalculated when its quantity is later multiplied by the BOM quantity E-MFG-BOM-PLAN-282.

### Design costing

The design takes currency and price list exchange rates E-MFG-BOM-PLAN-369, E-MFG-BOM-PLAN-370, E-MFG-BOM-PLAN-371, converts units E-MFG-BOM-PLAN-372, and rolls cost up the part tree (child costs, else sub BOM cost per good unit, else looked-up rate) E-MFG-BOM-PLAN-373, E-MFG-BOM-PLAN-374, E-MFG-BOM-PLAN-375, E-MFG-BOM-PLAN-376, E-MFG-BOM-PLAN-376, or over the operation material lists, without operation costs E-MFG-BOM-PLAN-378, E-MFG-BOM-PLAN-379. A part with costed children takes the sum of its children even when it is marked do-not-explode or supplier sourced E-MFG-BOM-PLAN-374.

### Lead time and schedule

Working minutes per day are shifts times hours per shift (8 when unset) times 60; manufacture days come from daily capacity or time per unit; purchased items use purchase time E-MFG-BOM-PLAN-442, E-MFG-BOM-PLAN-443, E-MFG-BOM-PLAN-444, E-MFG-BOM-PLAN-445. The lead time is timed on each demand line's own quantity, components run in parallel so only the longest counts, and the shift rescaling of daily capacity has no effect for the schedule E-MFG-BOM-PLAN-420, E-MFG-BOM-PLAN-424, E-MFG-BOM-PLAN-445. Cumulative lead time is rounded up to whole days E-MFG-BOM-PLAN-433.

### Plan quantities

| Quantity | How it is obtained | Rules |
|---|---|---|
| Pending on a Sales Order line | line quantity less reservations, less the larger of work-ordered and delivered-or-own-reserved, capped by what is not yet planned, not below 0 | E-MFG-BOM-PLAN-475, E-MFG-BOM-PLAN-476, E-MFG-BOM-PLAN-539, E-MFG-BOM-PLAN-540 |
| Total planned and produced | plain sums over assembly rows | E-MFG-BOM-PLAN-461, E-MFG-BOM-PLAN-482 |
| Process loss percentage | BOM percentage when considered; 100 or more counts as 0 | E-MFG-BOM-PLAN-557, E-MFG-BOM-PLAN-557 |
| Gross-up for loss | good quantity divided by (1 - loss/100), whole units rounded up | E-MFG-BOM-PLAN-558, E-MFG-BOM-PLAN-559, E-MFG-BOM-PLAN-623 |
| Sales Order ceiling | line stock quantity times (1 + over-production percentage/100), less foreign reservations and quantities on submitted plans | E-MFG-BOM-PLAN-486, E-MFG-BOM-PLAN-487, E-MFG-BOM-PLAN-488, E-MFG-BOM-PLAN-489, E-MFG-BOM-PLAN-490, E-MFG-BOM-PLAN-491, E-MFG-BOM-PLAN-497, E-MFG-BOM-PLAN-545 |
| Combined rows per order line | handed out to references in order, each up to its own quantity | E-MFG-BOM-PLAN-548, E-MFG-BOM-PLAN-549, E-MFG-BOM-PLAN-550, E-MFG-BOM-PLAN-551 |
| Bundle components | scaled shares; bundles planned follow the least planned component | E-MFG-BOM-PLAN-477, E-MFG-BOM-PLAN-545, E-MFG-BOM-PLAN-541, E-MFG-BOM-PLAN-477, E-MFG-BOM-PLAN-543, E-MFG-BOM-PLAN-544, E-MFG-BOM-PLAN-545, E-MFG-BOM-PLAN-546 |

### Raw material requirement

- Shortage is required quantity less (available projected stock not already consumed, less safety stock), not below 0; projected stock counts only when the plan considers existing quantities E-MFG-BOM-PLAN-569, E-MFG-BOM-PLAN-584, E-MFG-BOM-PLAN-585, E-MFG-BOM-PLAN-114, E-MFG-BOM-PLAN-587.
- The request quantity is converted to the purchase unit (only for Purchase types), kept at or above the minimum order quantity where applicable, rounded up for whole-number units, and switched back to stock units if that would break a whole-number stock unit E-MFG-BOM-PLAN-560, E-MFG-BOM-PLAN-566, E-MFG-BOM-PLAN-567, E-MFG-BOM-PLAN-570, E-MFG-BOM-PLAN-571, E-MFG-BOM-PLAN-572, E-MFG-BOM-PLAN-579, E-MFG-BOM-PLAN-580.
- Minimum order quantities are then applied per item, warehouse, request type and supplier, with surplus carried across Sales Orders processed in name order E-MFG-BOM-PLAN-573, E-MFG-BOM-PLAN-574, E-MFG-BOM-PLAN-575, E-MFG-BOM-PLAN-576, E-MFG-BOM-PLAN-577, E-MFG-BOM-PLAN-578.
- Collection from BOMs: E-MFG-BOM-PLAN-555, E-MFG-BOM-PLAN-556, E-MFG-BOM-PLAN-561, E-MFG-BOM-PLAN-562, E-MFG-BOM-PLAN-563, E-MFG-BOM-PLAN-564, E-MFG-BOM-PLAN-565, E-MFG-BOM-PLAN-617, E-MFG-BOM-PLAN-618, E-MFG-BOM-PLAN-568, E-MFG-BOM-PLAN-599. Through planned sub-assemblies, each non-phantom sub-assembly is exploded once, a sub-assembly that is not planned is skipped, and a line without a BOM requests the item itself (quantity 1 when empty or zero, even for a non-stock item) E-MFG-BOM-PLAN-599, E-MFG-BOM-PLAN-617, E-MFG-BOM-PLAN-618, E-MFG-BOM-PLAN-677. A missing purchase unit factor refuses the calculation except for the download E-MFG-BOM-PLAN-570.
- Transfers take stock from selected warehouses in order, never from the receiving one; the remainder is bought; the gross BOM quantity is shared over the split rows E-MFG-BOM-PLAN-605, E-MFG-BOM-PLAN-606, E-MFG-BOM-PLAN-607, E-MFG-BOM-PLAN-608.
- The CSV download merges rows and lists other warehouses E-MFG-BOM-PLAN-112, E-MFG-BOM-PLAN-552, E-MFG-BOM-PLAN-553, E-MFG-BOM-PLAN-554.

### Work Order against a plan row

- The plan row is locked and there must be exactly one referenced row E-MFG-BOM-PLAN-622, E-MFG-BOM-PLAN-629.
- Order quantity is row quantity grossed up for planned loss E-MFG-BOM-PLAN-623. A Work Order takes up max(0, produced, (quantity - max(actual loss, planned loss)) / (1 - L/100)); actual loss is ignored when completion is by manufactured quantity; a Closed order counts only for what it made E-MFG-BOM-PLAN-624, E-MFG-BOM-PLAN-624, E-MFG-BOM-PLAN-625, E-MFG-BOM-PLAN-626.
- Ceiling: order quantity with the Work Order over-production allowance, less other committed quantity; equality is allowed E-MFG-BOM-PLAN-627, E-MFG-BOM-PLAN-628. The row fields measured are listed in E-MFG-BOM-PLAN-142.
- Pending quantity for new orders adds no allowance and is never below 0 E-MFG-BOM-PLAN-630, E-MFG-BOM-PLAN-630, E-MFG-BOM-PLAN-107.

### Operating cost on stock entries

1. Gate: order level operating cost rows are added only when remaining operating cost is non-zero; component split by workstation cost component first, else per operation or a single row E-MFG-BOM-PLAN-252, E-MFG-BOM-PLAN-253, E-MFG-BOM-PLAN-254, E-MFG-BOM-PLAN-255, E-MFG-BOM-PLAN-256, E-MFG-BOM-PLAN-257, E-MFG-BOM-PLAN-258, E-MFG-BOM-PLAN-259, E-MFG-BOM-PLAN-261, E-MFG-BOM-PLAN-265, E-MFG-BOM-PLAN-266.
2. Remaining cost is unconsumed actual cost over unconsumed completed quantity, capped; planned cost is used when nothing is completed E-MFG-BOM-PLAN-260.
3. Sub-assembly finished-goods based cost, the order's additional operating cost and corrective operation cost are added under their own conditions E-MFG-BOM-PLAN-262, E-MFG-BOM-PLAN-263, E-MFG-BOM-PLAN-267, E-MFG-BOM-PLAN-267, E-MFG-BOM-PLAN-268, E-MFG-BOM-PLAN-269, E-MFG-BOM-PLAN-270.
4. Non-stock item cost scales by entry quantity over BOM quantity E-MFG-BOM-PLAN-253, E-MFG-BOM-PLAN-254.
5. On subcontracting receipts the same Work Order costs are rebuilt per receipt row, with cumulative rounding and a preserved user-picked account E-MFG-BOM-PLAN-271, E-MFG-BOM-PLAN-272, E-MFG-BOM-PLAN-273, E-MFG-BOM-PLAN-274, E-MFG-BOM-PLAN-275.
6. Sub-assembly secondary items replace the BOM's own on Manufacture entries under the setting E-MFG-BOM-PLAN-287, E-MFG-BOM-PLAN-288. This also needs a Work Order that uses the multi-level BOM; the top BOM's own secondary rows are then not fetched E-MFG-BOM-PLAN-288. A semi-finished good entry from a Job Card takes no order-level additional or corrective cost E-MFG-BOM-PLAN-263. The backflush basis comes from the BOM, else the settings E-MFG-BOM-PLAN-289.

## Ledger postings

This package writes no general ledger or stock ledger entries itself. It supplies values that other packages post, and it changes stock planning figures.

| Effect | What happens | Rules |
|---|---|---|
| Additional cost rows on Manufacture Stock Entry | Operating, component, corrective and non-stock item costs are added against expense accounts (company default operating cost account or component account); they later raise finished-goods value | E-MFG-BOM-PLAN-252, E-MFG-BOM-PLAN-257, E-MFG-BOM-PLAN-261, E-MFG-BOM-PLAN-267, E-MFG-BOM-PLAN-268 |
| Additional cost rows on Subcontracting Receipt | Work Order operating and corrective cost per receipt row | E-MFG-BOM-PLAN-271, E-MFG-BOM-PLAN-272 |
| Bin reserved quantity for production plan | Recalculated from open plans less Work Order requirements; lowers projected quantity | E-MFG-BOM-PLAN-499, E-MFG-BOM-PLAN-611, E-MFG-BOM-PLAN-612, E-MFG-BOM-PLAN-613, E-MFG-BOM-PLAN-614, E-MFG-BOM-PLAN-615, E-MFG-BOM-PLAN-616 |
| Sales Order line planned quantity | Recomputed from all submitted plans | E-MFG-BOM-PLAN-496, E-MFG-BOM-PLAN-497 |
| Stock Reservation Entry | Created, cancelled and written back to plan rows | E-MFG-BOM-PLAN-631, E-MFG-BOM-PLAN-634, E-MFG-BOM-PLAN-635, E-MFG-BOM-PLAN-636 |
| Production Plan sub-assembly received quantity | Recomputed from submitted subcontracting receipts | E-MFG-BOM-PLAN-639, E-MFG-BOM-PLAN-640 |

Plan submission also links material rows to their sub-assembly rows E-MFG-BOM-PLAN-495 and reserves or releases stock E-MFG-BOM-PLAN-494.

## Validations by document

| Document | Refusals and checks | Rules |
|---|---|---|
| BOM | company, operations setting, finished item and quantity, currencies, price list currency, sub BOM currency, at least one component, sub BOM item match, positive quantities, fixed assets and disabled items, recursion, whole-number and enabled units, transfer basis on a previously saved BOM; a submitted BOM can be reactivated, deactivated or cancelled only when its links allow it | E-MFG-BOM-PLAN-153, E-MFG-BOM-PLAN-189, E-MFG-BOM-PLAN-190, E-MFG-BOM-PLAN-191, E-MFG-BOM-PLAN-192, E-MFG-BOM-PLAN-195, E-MFG-BOM-PLAN-179, E-MFG-BOM-PLAN-198, E-MFG-BOM-PLAN-199, E-MFG-BOM-PLAN-200, E-MFG-BOM-PLAN-172, E-MFG-BOM-PLAN-657, E-MFG-BOM-PLAN-228, E-MFG-BOM-PLAN-226, E-MFG-BOM-PLAN-227 |
| BOM with operations | operation present on submit, workstation or type, time above 0, loss limits | E-MFG-BOM-PLAN-232, E-MFG-BOM-PLAN-233, E-MFG-BOM-PLAN-234, E-MFG-BOM-PLAN-228, E-MFG-BOM-PLAN-073, E-MFG-BOM-PLAN-077 |
| Semi-finished goods BOM | output item, one final step producing the BOM item, materials on submit | E-MFG-BOM-PLAN-156, E-MFG-BOM-PLAN-157, E-MFG-BOM-PLAN-158, E-MFG-BOM-PLAN-159 |
| BOM secondary items | unique per type, finished item only as Valuation Rate, loss below 100, cost and percentage limits | E-MFG-BOM-PLAN-160, E-MFG-BOM-PLAN-169, E-MFG-BOM-PLAN-170 |
| BOM used elsewhere | usable, produces the item or template, active and submitted | E-MFG-BOM-PLAN-248, E-MFG-BOM-PLAN-249, E-MFG-BOM-PLAN-250 |
| BOM Creator | name, phantom versus item type, routing for operations, operations setting, model files and placements, sub BOMs, edit and removal limits, plan problems | E-MFG-BOM-PLAN-295, E-MFG-BOM-PLAN-296, E-MFG-BOM-PLAN-297, E-MFG-BOM-PLAN-298, E-MFG-BOM-PLAN-306, E-MFG-BOM-PLAN-308, E-MFG-BOM-PLAN-309, E-MFG-BOM-PLAN-310, E-MFG-BOM-PLAN-335, E-MFG-BOM-PLAN-346, E-MFG-BOM-PLAN-347, E-MFG-BOM-PLAN-348, E-MFG-BOM-PLAN-355, E-MFG-BOM-PLAN-356, E-MFG-BOM-PLAN-357, E-MFG-BOM-PLAN-358 |
| BOM Update Log | see the replacement checks and single-run block | E-MFG-BOM-PLAN-382, E-MFG-BOM-PLAN-384, E-MFG-BOM-PLAN-385, E-MFG-BOM-PLAN-386, E-MFG-BOM-PLAN-387, E-MFG-BOM-PLAN-388, E-MFG-BOM-PLAN-408, E-MFG-BOM-PLAN-666 |
| Master Production Schedule | unit and BOM per row, forecast used once, company match | E-MFG-BOM-PLAN-414, E-MFG-BOM-PLAN-415, E-MFG-BOM-PLAN-416, E-MFG-BOM-PLAN-417, E-MFG-BOM-PLAN-418, E-MFG-BOM-PLAN-419 |
| Sales Forecast | demand quantity on each row, group warehouse of the company, positive periods, no delivery before start, stock items only | E-MFG-BOM-PLAN-642, E-MFG-BOM-PLAN-643, E-MFG-BOM-PLAN-644, E-MFG-BOM-PLAN-645 |
| Production Plan save | unit enabled and whole, warehouses of the company, group hierarchy, row item, BOM and quantity, BOM produces the item | E-MFG-BOM-PLAN-450, E-MFG-BOM-PLAN-451, E-MFG-BOM-PLAN-453, E-MFG-BOM-PLAN-454, E-MFG-BOM-PLAN-456, E-MFG-BOM-PLAN-457, E-MFG-BOM-PLAN-459, E-MFG-BOM-PLAN-462, E-MFG-BOM-PLAN-463, E-MFG-BOM-PLAN-464 |
| Production Plan submit | Sales Order ceilings | E-MFG-BOM-PLAN-485, E-MFG-BOM-PLAN-486, E-MFG-BOM-PLAN-487, E-MFG-BOM-PLAN-547 |
| Production Plan actions | closed or completed plan, subcontracted item flag for subcontracting requests, fetch preconditions | E-MFG-BOM-PLAN-511, E-MFG-BOM-PLAN-522, E-MFG-BOM-PLAN-523, E-MFG-BOM-PLAN-529, E-MFG-BOM-PLAN-591, E-MFG-BOM-PLAN-592 |
| Work Order linked to a plan | one plan row, quantity limit | E-MFG-BOM-PLAN-622, E-MFG-BOM-PLAN-627 |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Manufacturing Settings: enable_operations_and_job_cards | BOM and BOM Creator may not newly use operations; form locks | E-MFG-BOM-PLAN-077, E-MFG-BOM-PLAN-189, E-MFG-BOM-PLAN-298, E-MFG-BOM-PLAN-077 |
| Manufacturing Settings: update_bom_costs_automatically | Daily cost update (not consulted by a manual request) | E-MFG-BOM-PLAN-410 |
| Manufacturing Settings: backflush_raw_materials_based_on | Used when the BOM has no value | E-MFG-BOM-PLAN-289 |
| Manufacturing Settings: overproduction_percentage_for_sales_order | Raises the Sales Order planning ceiling | E-MFG-BOM-PLAN-486, E-MFG-BOM-PLAN-487 |
| Manufacturing Settings: overproduction_percentage_for_work_order | Raises the plan row ceiling | E-MFG-BOM-PLAN-627 |
| Manufacturing Settings: add_corrective_operation_cost_in_finished_good_valuation, set_op_cost_and_secondary_items_from_sub_assemblies | Whether corrective cost and sub-assembly secondary items reach stock entries | E-MFG-BOM-PLAN-268, E-MFG-BOM-PLAN-288 |
| Stock Settings: enable_stock_reservation, auto_reserve_stock | Clear or preset reserve_stock on plans | E-MFG-BOM-PLAN-637, E-MFG-BOM-PLAN-448 |
| Stock Settings: auto_reserve_serial_and_batch, pick_serial_and_batch_based_on | Automatic serial and batch picking on plan reservations | E-MFG-BOM-PLAN-636 |
| Buying Settings: disable_last_purchase_rate | Keeps a zero price list rate at zero | E-MFG-BOM-PLAN-237 |
| Price List: price_not_uom_dependent | Stock-unit price is not multiplied by the conversion factor | E-MFG-BOM-PLAN-237 |
| Accounts Settings: allow_stale, stale_days | How old a stored exchange rate may be | E-MFG-BOM-PLAN-196 |
| Currency Exchange Settings: disabled | No external exchange rate is fetched; a missing rate becomes 0 | E-MFG-BOM-PLAN-196, E-MFG-BOM-PLAN-370 |
| Stock Settings: allow_partial_reservation | Whether a short row is reserved partly | E-MFG-BOM-PLAN-634 |
| BOM: rm_cost_as_per, set_rate_of_sub_assembly_item_based_on_bom | Rate source for components | E-MFG-BOM-PLAN-006, E-MFG-BOM-PLAN-180 |
| BOM: with_operations, track_semi_finished_goods, phantom flag | Operation handling, step outputs, phantom expansion | E-MFG-BOM-PLAN-005, E-MFG-BOM-PLAN-007, E-MFG-BOM-PLAN-013, E-MFG-BOM-PLAN-205, E-MFG-BOM-PLAN-245 |
| Production Plan: combine_items, combine_sub_items | Consolidation of assembly and sub-assembly rows | E-MFG-BOM-PLAN-480, E-MFG-BOM-PLAN-537 |
| Production Plan: skip_available_sub_assembly_item, ignore_existing_ordered_qty | Netting of stock for sub-assemblies and materials | E-MFG-BOM-PLAN-533, E-MFG-BOM-PLAN-569, E-MFG-BOM-PLAN-594 |
| Production Plan: include_non_stock_items, include_subcontracted_items, include_safety_stock, consider_minimum_order_qty, consider_process_loss | Content and quantities of material rows | E-MFG-BOM-PLAN-062, E-MFG-BOM-PLAN-557, E-MFG-BOM-PLAN-565, E-MFG-BOM-PLAN-567, E-MFG-BOM-PLAN-569, E-MFG-BOM-PLAN-574 |
| Company: default operating cost account and default warehouses | Cost rows; Work Order warehouses | E-MFG-BOM-PLAN-165, E-MFG-BOM-PLAN-252, E-MFG-BOM-PLAN-610 |
| Item: default BOM, default material request type, minimum order, purchase unit, subcontracted flag | Plan and schedule behaviour | E-MFG-BOM-PLAN-187, E-MFG-BOM-PLAN-421, E-MFG-BOM-PLAN-526, E-MFG-BOM-PLAN-566 |

## Scheduled and background work

| Work | When | Rules |
|---|---|---|
| Daily BOM cost update | daily, if switched on | E-MFG-BOM-PLAN-410, E-MFG-BOM-PLAN-411 |
| Resume of cost updates | every 15 minutes | E-MFG-BOM-PLAN-393, E-MFG-BOM-PLAN-394 |
| BOM replacement job | queued after the log is submitted | E-MFG-BOM-PLAN-389, E-MFG-BOM-PLAN-390 |
| Cost update batch jobs | long queue per level batch | E-MFG-BOM-PLAN-392, E-MFG-BOM-PLAN-397 |
| BOM creation from a design | short queue | E-MFG-BOM-PLAN-319, E-MFG-BOM-PLAN-323 |
| Log cleanup | when the site configures log clearing; cost-update logs older than 90 days by default | E-MFG-BOM-PLAN-380, E-MFG-BOM-PLAN-129 |

## Callable methods

| Method or action | Purpose | Rules |
|---|---|---|
| Update BOM cost, load routing | Recost a saved BOM; copy routing operations | E-MFG-BOM-PLAN-085, E-MFG-BOM-PLAN-173, E-MFG-BOM-PLAN-182 |
| BOM items, materials and scrap services, secondary valuation rate, item search | Read BOM content and rates | E-MFG-BOM-PLAN-238, E-MFG-BOM-PLAN-247, E-MFG-BOM-PLAN-278 |
| BOM tree view data, BOM comparison (BOM Diff) | Tree and difference views | E-MFG-BOM-PLAN-102, E-MFG-BOM-PLAN-251, E-MFG-BOM-PLAN-276, E-MFG-BOM-PLAN-277 |
| Make variant BOM, step material add and import | Derive and fill BOMs | E-MFG-BOM-PLAN-204, E-MFG-BOM-PLAN-206, E-MFG-BOM-PLAN-280 |
| BOM Creator: suggest items, create items, list differences, new revision, create BOMs, copy BOM items | Design workflow | E-MFG-BOM-PLAN-312, E-MFG-BOM-PLAN-313, E-MFG-BOM-PLAN-315, E-MFG-BOM-PLAN-317, E-MFG-BOM-PLAN-319, E-MFG-BOM-PLAN-324 |
| Replace BOM, update cost of all BOMs | Bulk maintenance | E-MFG-BOM-PLAN-408, E-MFG-BOM-PLAN-666, E-MFG-BOM-PLAN-409, E-MFG-BOM-PLAN-667 |
| Sales Forecast: generate demand, create MPS | Forecast workflow | E-MFG-BOM-PLAN-649, E-MFG-BOM-PLAN-651, E-MFG-BOM-PLAN-652 |
| Master Production Schedule: get actual demand, fetch orders and requests, header details | Demand collection | E-MFG-BOM-PLAN-413, E-MFG-BOM-PLAN-435, E-MFG-BOM-PLAN-437, E-MFG-BOM-PLAN-446 |
| Production Plan: get orders, requests, items, pending quantities | Demand collection | E-MFG-BOM-PLAN-457, E-MFG-BOM-PLAN-465, E-MFG-BOM-PLAN-468, E-MFG-BOM-PLAN-471 |
| Production Plan: sub-assembly items, raw material list, download, stock lookups, sales order details and picker, item defaults | Planning calculations | E-MFG-BOM-PLAN-529, E-MFG-BOM-PLAN-552, E-MFG-BOM-PLAN-585, E-MFG-BOM-PLAN-588, E-MFG-BOM-PLAN-591, E-MFG-BOM-PLAN-609, E-MFG-BOM-PLAN-619 |
| Production Plan: set status, make Work Orders, make Material Requests | Documents and state | E-MFG-BOM-PLAN-502, E-MFG-BOM-PLAN-510, E-MFG-BOM-PLAN-523 |
| Production Plan: reserve and unreserve stock | Reservations; write permission required | E-MFG-BOM-PLAN-631, E-MFG-BOM-PLAN-632, E-MFG-BOM-PLAN-633, E-MFG-BOM-PLAN-638 |

## Permissions

| Document | Access | Rules |
|---|---|---|
| BOM | Manufacturing Manager and User full; purchase and stock roles read; sales and maintenance roles select | E-MFG-BOM-PLAN-002 |
| BOM Creator | Manufacturing Manager and User | E-MFG-BOM-PLAN-030 |
| BOM Update Log, BOM Update Tool | System Manager and Manufacturing Manager for the log; Manufacturing Manager only for the tool | E-MFG-BOM-PLAN-043, E-MFG-BOM-PLAN-047 |
| Master Production Schedule | System, manufacturing and stock roles | E-MFG-BOM-PLAN-054 |
| Production Plan | Manufacturing User only | E-MFG-BOM-PLAN-057 |
| Sales Forecast | System, sales and manufacturing roles; Stock Manager select | E-MFG-BOM-PLAN-068 |

## India-specific behaviour

No rule in this package is specific to India. No tax, statutory or localisation logic was found in the package code.

## Reports and views

This package contains no report scripts. The read views are:

| View | Answers | Inputs and columns | How figures are computed |
|---|---|---|---|
| BOM tree and tree browser | What a product consists of | A BOM; item, quantity, unit, expandable flag | E-MFG-BOM-PLAN-102, E-MFG-BOM-PLAN-144, E-MFG-BOM-PLAN-145, E-MFG-BOM-PLAN-146, E-MFG-BOM-PLAN-251 |
| BOM comparison | What differs between two BOMs | Two BOMs; changed header values and added, removed and changed rows of four child tables | E-MFG-BOM-PLAN-276, E-MFG-BOM-PLAN-277 |
| Stage summary | What each operation makes and consumes | Operations of a semi-finished goods BOM | E-MFG-BOM-PLAN-078 |
| Production Plan progress and pending rows | How far a plan is | Produced over planned; pending rows | E-MFG-BOM-PLAN-106, E-MFG-BOM-PLAN-107, E-MFG-BOM-PLAN-113 |
| Raw material download | Materials needed and stock by warehouse | Plan and warehouses; item, stock and request columns | E-MFG-BOM-PLAN-552, E-MFG-BOM-PLAN-553, E-MFG-BOM-PLAN-554 |
| Dashboards of Production Plan and Sales Forecast | Which documents were made from them | Plan: Work Orders, Material Requests, Purchase Orders, Stock Reservation Entries; forecast: Master Production Schedules | E-MFG-BOM-PLAN-679, E-MFG-BOM-PLAN-680 |
| Design revision comparison | What changed between revisions | Design and its previous revision | E-MFG-BOM-PLAN-125, E-MFG-BOM-PLAN-312 |
| Connections and lists | Linked documents and status colours | BOM, plan, forecast, log | E-MFG-BOM-PLAN-101, E-MFG-BOM-PLAN-117, E-MFG-BOM-PLAN-126, E-MFG-BOM-PLAN-129, E-MFG-BOM-PLAN-136, E-MFG-BOM-PLAN-381, E-MFG-BOM-PLAN-131 |

The BOM website page lists items, operations and a breadcrumb E-MFG-BOM-PLAN-162, E-MFG-BOM-PLAN-241, E-MFG-BOM-PLAN-014.

## Other form behaviour

Client-only conveniences that a new interface must reproduce: BOM pickers, buttons and prompts (including the company-driven currency, exchange rate fetching and multi-item entry E-MFG-BOM-PLAN-654, E-MFG-BOM-PLAN-655, E-MFG-BOM-PLAN-656) E-MFG-BOM-PLAN-070, E-MFG-BOM-PLAN-071, E-MFG-BOM-PLAN-072, E-MFG-BOM-PLAN-075, E-MFG-BOM-PLAN-076, E-MFG-BOM-PLAN-079, E-MFG-BOM-PLAN-080, E-MFG-BOM-PLAN-081, E-MFG-BOM-PLAN-082, E-MFG-BOM-PLAN-086, E-MFG-BOM-PLAN-090, E-MFG-BOM-PLAN-151; BOM Creator forms E-MFG-BOM-PLAN-120, E-MFG-BOM-PLAN-121, E-MFG-BOM-PLAN-122, E-MFG-BOM-PLAN-126, E-MFG-BOM-PLAN-122, E-MFG-BOM-PLAN-119; BOM Update Tool E-MFG-BOM-PLAN-127, E-MFG-BOM-PLAN-128; schedule form E-MFG-BOM-PLAN-130, E-MFG-BOM-PLAN-133; forecast form E-MFG-BOM-PLAN-134; plan form E-MFG-BOM-PLAN-103, E-MFG-BOM-PLAN-104, E-MFG-BOM-PLAN-105, E-MFG-BOM-PLAN-108, E-MFG-BOM-PLAN-109, E-MFG-BOM-PLAN-110, E-MFG-BOM-PLAN-111, E-MFG-BOM-PLAN-114, E-MFG-BOM-PLAN-115, E-MFG-BOM-PLAN-116. The grid template declaration is E-MFG-BOM-PLAN-143; further view helpers are E-MFG-BOM-PLAN-151, E-MFG-BOM-PLAN-162, E-MFG-BOM-PLAN-275.

## Porting notes

- Framework assumptions: a draft, submitted, cancelled document lifecycle with named hooks; child rows stored as separate records; precision-based rounding taken from field definitions; unit and company permission checks at method level.
- Concurrency: the plan row lock is the serialisation point for Work Orders and must be taken before the Work Order E-MFG-BOM-PLAN-622, E-MFG-BOM-PLAN-626, E-MFG-BOM-PLAN-629. A forecast is locked so only one schedule can claim it E-MFG-BOM-PLAN-416. Cost-update resume takes no lock on the log E-MFG-BOM-PLAN-393. A batch job is queued before the batch row is committed E-MFG-BOM-PLAN-392. The receipt-based received quantity write bumps the modification time as a guard E-MFG-BOM-PLAN-640.
- Transactions: a design's BOMs are created in one transaction and the failure status is written after rollback E-MFG-BOM-PLAN-323. Replacement and cost updates commit in the middle, so a failure can leave some BOMs rewritten E-MFG-BOM-PLAN-390, E-MFG-BOM-PLAN-402. Material Requests rely on request-level rollback E-MFG-BOM-PLAN-528. Some updates bypass document events and permissions E-MFG-BOM-PLAN-406, E-MFG-BOM-PLAN-640.
- Performance: recursive BOM walks and per-BOM loads dominate costing, lead-time and sub-assembly explosion; several caches live only for one call E-MFG-BOM-PLAN-208, E-MFG-BOM-PLAN-422, E-MFG-BOM-PLAN-533, E-MFG-BOM-PLAN-618. The lead-time recursion has no cycle guard of its own E-MFG-BOM-PLAN-424.
- Failures that surface as programming errors rather than messages: the tree view and sub-assembly explosion when the user may not list a component item E-MFG-BOM-PLAN-251, E-MFG-BOM-PLAN-532; a disabled item fetched into a plan with an empty source description E-MFG-BOM-PLAN-479; a raw material call with neither demand list while requested sub-assemblies exist E-MFG-BOM-PLAN-591; a zero-cost BOM in the parent cost helper E-MFG-BOM-PLAN-185.
- Reservations made for sub-assemblies may not update the reserved quantity of their rows E-MFG-BOM-PLAN-636. Re-importing or revising a design can drop or restore data the user changed E-MFG-BOM-PLAN-302, E-MFG-BOM-PLAN-663. The operation comparison that decides whether a routing is reapplied treats reordering as a user edit E-MFG-BOM-PLAN-660, E-MFG-BOM-PLAN-229.
- Fragile areas seen in the code (not tested): divisions without guards in corrective and subcontract cost spreading E-MFG-BOM-PLAN-268, E-MFG-BOM-PLAN-271; the draft pending quantity condition applies to nearly every row E-MFG-BOM-PLAN-459; combining plan rows twice can lose order references E-MFG-BOM-PLAN-470, E-MFG-BOM-PLAN-471; consolidation references are cleared only by the form E-MFG-BOM-PLAN-471; sub-assembly reservations appear keyed to the finished-good row E-MFG-BOM-PLAN-635; the reserve dialog and submit-time reservation can pick different warehouses E-MFG-BOM-PLAN-634, E-MFG-BOM-PLAN-638; plan and Work Order actions that rely on the form to limit them to submitted plans E-MFG-BOM-PLAN-510, E-MFG-BOM-PLAN-523.

## Open questions

- Whether the framework can pass the plan argument of the reservation methods as an object E-MFG-BOM-PLAN-632.
- Whether keying sub-assembly reservations to the finished-good row is intended E-MFG-BOM-PLAN-635.
- Which step could still raise an over-production error when a plan creates a Work Order with validation off E-MFG-BOM-PLAN-520.
- Cancelling a plan with submitted Work Orders, Material Requests or Purchase Orders depends on framework link checks E-MFG-BOM-PLAN-493.
- Whether log clearing of BOM Update Log is configured, since the hooks do not register it E-MFG-BOM-PLAN-380.
- No caller was found for the parent cost helper and one demand helper E-MFG-BOM-PLAN-185, E-MFG-BOM-PLAN-434.
- Whether appended variant and copied rows carry an empty sub BOM when a variant BOM is created E-MFG-BOM-PLAN-280.
- How the query builder treats a filter on an empty order list E-MFG-BOM-PLAN-430, and how an empty sum of produced quantity becomes a number E-MFG-BOM-PLAN-483.
- Which date the exchange rate service uses for a BOM currency change on the form E-MFG-BOM-PLAN-655.
- Whether the first BOM name lookup really matches by equality E-MFG-BOM-PLAN-148.
- Whether the top BOM's own secondary rows are added elsewhere when sub-assembly secondary items are used E-MFG-BOM-PLAN-288.
- Rounding of workstation hour rates on the form is left to the field E-MFG-BOM-PLAN-093.
- The reserve flag preset runs after the disabled-reservation clearing and does not test that switch E-MFG-BOM-PLAN-637, E-MFG-BOM-PLAN-637.
- A purchase-unit row quantity is compared with a stock-unit BOM quantity when shares are split E-MFG-BOM-PLAN-606.
- Buying defaults and Work Order timing applied to created documents belong to other packages E-MFG-BOM-PLAN-518, E-MFG-BOM-PLAN-521.
