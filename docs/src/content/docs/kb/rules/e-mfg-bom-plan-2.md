---
title: "E-MFG-BOM-PLAN: rules 121 to 240"
description: "Rule catalogue for Bills of material, production planning and scheduling, part 2 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 6 for [Bills of material, production planning and scheduling](/kb/manufacturing/e-mfg-bom-plan/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-mfg-bom-plan-121"></a>

### E-MFG-BOM-PLAN-121 · BOM Creator editability and failure notice

`permission` · trigger `client` · applies to BOM Creator · confidence high

Fields allowed after submission are editable unless the record is submitted with a status other than Submitted or Failed. A Failed record shows a headline pointing to the error log.

**Evidence** [bom_creator.js L26–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L26-L42) `<module>`

---

<a id="e-mfg-bom-plan-122"></a>

### E-MFG-BOM-PLAN-122 · BOM Creator actions by status

`automation` · trigger `client` · applies to BOM Creator · confidence high

Drafts and submitted records with a previous revision can compare changes. Submitted records that are not Superseded offer New Revision; Submitted or Failed ones offer item suggestion and creation; Submitted, Failed or In Progress ones offer Create BOMs, which needs the form saved.

**Refused when**

- Creating BOMs with unsaved changes

**Evidence** [bom_creator.js L118–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L118-L148) `<module>`; [bom_creator.js L326–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L326-L333) `<module>`; [bom_creator.js L118–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L118-L121) `<module>`

---

<a id="e-mfg-bom-plan-123"></a>

### E-MFG-BOM-PLAN-123 · Mapping unmapped design parts to items

`automation` · trigger `client` · applies to BOM Creator, Item · confidence high

The form first asks the server for suggestions, then groups parts that have no item and are not excluded by part number, or else part name; if none remain it reports that all parts are mapped. The dialog shows each group with the suggestion and score of its first row, pre-ticked only when the server marked it selected. Changing the item from the suggested one labels it Manual and removes the score, and setting an item ticks the row. On confirmation the chosen item is written to every part of each ticked group that has an item and the design is saved as an update. Only enabled items without variants can be chosen.

**Refused when**

- No ticked row has an item: the user is asked to select the parts and set their items.

**Evidence** [bom_creator.js L150–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L150-L166) `<module>`; [bom_creator.js L226–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L226-L233) `<module>`; [bom_creator.js L245–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L245-L282) `<module>`; [bom_creator.js L284–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L284-L292) `<module>`

---

<a id="e-mfg-bom-plan-124"></a>

### E-MFG-BOM-PLAN-124 · Creating items for unmapped parts

`automation` · trigger `client` · applies to BOM Creator, Item · confidence high

Creation asks for a non group item group (default from the record) and a default unit (default Nos), calls the server, reloads, reports the count and builds item images.

**Evidence** [bom_creator.js L294–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L294-L324) `<module>`

---

<a id="e-mfg-bom-plan-125"></a>

### E-MFG-BOM-PLAN-125 · Showing revision changes

`report` · trigger `client` · applies to BOM Creator · confidence high

The comparison lists added, removed and quantity changed parts with path and previous and new quantity, whole numbers without decimals and others with 3; if nothing differs it says so.

**Evidence** [bom_creator.js L335–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L335-L354) `<module>`; [bom_creator.js L357–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L357-L384) `<module>`

---

<a id="e-mfg-bom-plan-126"></a>

### E-MFG-BOM-PLAN-126 · BOM Creator list colours

`report` · trigger `client` · applies to BOM Creator · confidence high

The list colours status Draft, Failed and Cancelled red, Submitted blue, In Progress orange, Completed green and Superseded gray.

**Evidence** [bom_creator_list.js L1–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator_list.js#L1-L15) `<module>`

---

<a id="e-mfg-bom-plan-127"></a>

### E-MFG-BOM-PLAN-127 · BOM Update Tool choices and replace button

`validation` · trigger `client` · applies to BOM Update Tool · confidence high

Current and new BOM pickers exclude each other. Saving is disabled and Replace is enabled only once both are chosen. Both pickers offer only submitted, active BOMs. The Replace button starts disabled and is not disabled again if a choice is later cleared, but clicking it then does nothing.

**Evidence** [bom_update_tool.js L5–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.js#L5-L44) `<module>`; [queries.py L399–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L399-L406) `bom`; [bom_update_tool.js L46–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.js#L46-L48) `<module>`

---

<a id="e-mfg-bom-plan-128"></a>

### E-MFG-BOM-PLAN-128 · BOM Update Tool actions

`automation` · trigger `client` · applies to BOM Update Tool, BOM Update Log · confidence high

Replace queues replacement of the current BOM by the new one, and the cost button queues a cost update of all BOMs. A queued job is announced with a link to its log. The form also has a button that opens the list of BOM Update Logs.

**Evidence** [bom_update_tool.js L46–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.js#L46-L87) `<module>`; [bom_update_tool.js L25–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.js#L25-L27) `<module>`

---

<a id="e-mfg-bom-plan-129"></a>

### E-MFG-BOM-PLAN-129 · BOM Update Log list

`report` · trigger `client` · applies to BOM Update Log · confidence high

The list colours Queued, In Progress, Completed and Failed. Users who may write Log Settings are told automatic deletion applies only to Update Cost logs. The Cancelled status has no colour of its own.

**Evidence** [bom_update_log_list.js L1–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log_list.js#L1-L27) `<module>`

---

<a id="e-mfg-bom-plan-130"></a>

### E-MFG-BOM-PLAN-130 · MPS form pickers and locked tables

`defaulting` · trigger `client` · applies to Master Production Schedule · confidence high

On the Master Production Schedule form, rows cannot be added by hand to items, material requests or sales orders, and item rows cannot be duplicated. The parent warehouse must be a group warehouse of the company, the sales forecast must belong to the company, and a row BOM must be a submitted, active BOM of the row item.

**Evidence** [master_production_schedule.js L5–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.js#L5-L14) `<module>`; [master_production_schedule.js L32–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.js#L32-L57) `<module>`; [queries.py L399–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L399-L406) `bom`

---

<a id="e-mfg-bom-plan-131"></a>

### E-MFG-BOM-PLAN-131 · Order release indicator on schedule rows

`report` · trigger `client` · applies to Master Production Schedule · confidence high

A row is orange when its release date is before today, blue when after today and green otherwise. A row with no release date is shown green.

**Evidence** [master_production_schedule.js L20–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.js#L20-L30) `<module>`

---

<a id="e-mfg-bom-plan-132"></a>

### E-MFG-BOM-PLAN-132 · Opening material requirements from a schedule

`validation` · trigger `client` · applies to Master Production Schedule · confidence high

A saved schedule can open the material requirements planning report with its company, dates, name, parent warehouse and forecast, only if it has item rows or a sales forecast.

**Refused when**

- Neither demand rows nor a sales forecast exists

**Evidence** [master_production_schedule.js L71–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.js#L71-L93) `<module>`

---

<a id="e-mfg-bom-plan-133"></a>

### E-MFG-BOM-PLAN-133 · Fetching demand into a schedule

`automation` · trigger `client` · applies to Master Production Schedule · confidence high

Actual demand is generated by a server call. Sales orders are filtered by customer, order dates and delivery dates, the delivery start preset to the schedule from date. Material requests are filtered by purpose (blank, Purchase or Manufacture, default Manufacture) and dates.

**Evidence** [master_production_schedule.js L59–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.js#L59-L69) `<module>`; [master_production_schedule.js L95–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.js#L95-L159) `<module>`; [master_production_schedule.js L161–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.js#L161-L212) `<module>`

---

<a id="e-mfg-bom-plan-134"></a>

### E-MFG-BOM-PLAN-134 · Sales forecast form rules

`validation` · trigger `client` · applies to Sales Forecast · confidence high

Demand quantity is mandatory on rows and rows cannot be added by hand. The parent warehouse must be a group of the company and items enabled stock items. Generating demand calls the server and marks the form changed.

**Evidence** [sales_forecast.js L2–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.js#L2-L38) `<module>`

---

<a id="e-mfg-bom-plan-135"></a>

### E-MFG-BOM-PLAN-135 · Creating a schedule from a forecast

`automation` · trigger `client` · applies to Sales Forecast, Master Production Schedule · confidence high

A submitted forecast in status Planned offers to create a Master Production Schedule.

**Evidence** [sales_forecast.js L40–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.js#L40-L54) `<module>`

---

<a id="e-mfg-bom-plan-136"></a>

### E-MFG-BOM-PLAN-136 · Sales forecast list colours

`report` · trigger `client` · applies to Sales Forecast · confidence high

Planned forecasts are orange and MPS Generated ones green; other statuses get no custom indicator.

**Evidence** [sales_forecast_list.js L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast_list.js#L1-L11) `<module>`

---

<a id="e-mfg-bom-plan-137"></a>

### E-MFG-BOM-PLAN-137 · Design file readers, model formats and mapped fields

`data-model` · trigger `called-by:BOMCreator` · applies to BOM Creator · confidence high

Design files are read as STEP for extensions step and stp and as CSV for csv. Part model files may be step, stp, stl or glb. The fields carried when a part is mapped are item, name, unit, exclusion, do not explode, BOM, phantom flag, supplier sourced, operation and instruction.

**Evidence** [bom_creator.py L20–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L20-L33) `<module>`

---

<a id="e-mfg-bom-plan-138"></a>

### E-MFG-BOM-PLAN-138 · Accepted CSV bill of materials columns

`data-model` · trigger `called-by:read_bom_csv_file` · applies to BOM Creator · confidence high

CSV headings recognised are level, item number, part number, part name, description, and quantity or qty. Headings are matched after trimming spaces and ignoring letter case.

**Evidence** [bom_csv_file.py L9–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_csv_file.py#L9-L17) `<module>`; [bom_csv_file.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_csv_file.py#L25-L25) `read_bom_csv_file`

---

<a id="e-mfg-bom-plan-139"></a>

### E-MFG-BOM-PLAN-139 · Header fields copied to generated BOMs

`data-model` · trigger `called-by:bom_plan` · applies to BOM Creator, BOM · confidence high

Generated BOMs take company, costing basis (`rm_cost_as_per`), project, currency, conversion rate (`conversion_rate`) and buying price list (`buying_price_list`) from the BOM Creator. Each of these fields is copied only when it has a non-empty value on the creator; otherwise the new BOM keeps its own default.

**Evidence** [bom_plan.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L8-L8) `<module>`; [bom_plan.py L85–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L85-L87) `BOMPlan.new_bom`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-mfg-bom-plan-140"></a>

### E-MFG-BOM-PLAN-140 · Item matching score thresholds

`data-model` · trigger `called-by:item_matcher` · applies to BOM Creator, Item · confidence high

Item matching uses a high score of 90, a minimum score of 70, a candidate score of 50 and at most 5 candidates.

**Evidence** [item_matcher.py L12–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L12-L15) `<module>`

---

<a id="e-mfg-bom-plan-141"></a>

### E-MFG-BOM-PLAN-141 · STEP file part limit constant

`validation` · trigger `called-by:read_step_file` · applies to BOM Creator · confidence high

The STEP reader sets its limit (`MAX_PARTS`) at 5000. The limit applies to the number of nodes counted while the part tree is expanded, so a shared part counts each time it appears; a design with more is refused as an invalid design file. The tree expansion itself is described in rule [E-MFG-BOM-PLAN-332](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-332).

**Refused when**

- More than 5000 part nodes are expanded from the file.

**Evidence** [step_file.py L10–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L10-L18) `<module>`; [step_file.py L154–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L154-L158) `StepProductStructure.get_node`

---

<a id="e-mfg-bom-plan-142"></a>

### E-MFG-BOM-PLAN-142 · Quantity fields of plan rows

`data-model` · trigger `called-by:work_order_quantities` · applies to Production Plan, Work Order · confidence high

Work order quantities are measured against the planned quantity for finished goods rows and the quantity for sub assembly rows.

**Evidence** [work_order_quantities.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L10-L10) `<module>`

---

<a id="e-mfg-bom-plan-143"></a>

### E-MFG-BOM-PLAN-143 · BOM component grid template

`report` · trigger `client` · applies to BOM · confidence high

The component table of a BOM (`items`) is rendered with the item grid template, declared at module level through `form_grid_templates`.

**Evidence** [bom.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L24-L24) `<module>`

---

<a id="e-mfg-bom-plan-144"></a>

### E-MFG-BOM-PLAN-144 · BOM tree node construction

`data-model` · trigger `called-by:BOM.get_tree_representation` · applies to BOM · confidence high

A tree node is either a BOM or a leaf item. A node holds its name, per parent unit quantity and total exploded quantity, both 1 for the root by default. A leaf takes its item code from its name; a BOM node loads its children immediately.

**Edge cases**

- Each BOM node reads the cached BOM document without checking whether it is active or submitted.

**Evidence** [bom.py L38–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L38-L50) `BOMTree.__init__`

---

<a id="e-mfg-bom-plan-145"></a>

### E-MFG-BOM-PLAN-145 · Quantities through the BOM tree

`calculation` · trigger `called-by:BOMTree.__init__` · applies to BOM · confidence high

When a BOM tree is expanded, each component per unit quantity is its stock quantity (`stock_qty`) divided by the good quantity of the BOM that holds it, and its exploded quantity is that figure times the exploded quantity of the parent. The root divides by its own BOM quantity. A sub assembly divides by its exploded good quantity: a phantom BOM uses its quantity (or 1 when empty), any other BOM uses quantity less process loss quantity, falling back to the quantity (or 1) when that is not positive. Components with a sub BOM (`bom_no`) are expanded recursively; other components become leaf nodes. No rounding is applied.

**Edge cases**

- A root BOM with quantity zero and at least one component would divide by zero.

**Formula**

qty = stock_qty / good_qty; exploded_qty = parent exploded_qty * qty

**Evidence** [bom.py L52–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L52-L68) `BOMTree.__create_tree`; [bom.py L2683–2685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2683-L2685) `get_good_qty`; [bom.py L2688–2690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2688-L2690) `get_exploded_good_qty`

**Tests cited** `TestBOM.test_bom_tree_representation`

---

<a id="e-mfg-bom-plan-146"></a>

### E-MFG-BOM-PLAN-146 · Level order listing of a BOM tree

`data-model` · trigger `called-by:WorkOrder.set_work_order_operations` · applies to BOM · confidence high

All descendants, excluding the root, are returned breadth first, keeping the row order of each node. The Work Order uses this listing, in reverse order, to collect sub assembly operations when multi level BOMs are used.

**Evidence** [bom.py L83–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L83-L94) `BOMTree.level_order_traversal`; [bom.py L1618–1620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1618-L1620) `BOM.get_tree_representation`; [work_order.py L1934–1940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1934-L1940) `WorkOrder.set_work_order_operations`

**Tests cited** `TestBOM.test_bom_tree_representation`

---

<a id="e-mfg-bom-plan-147"></a>

### E-MFG-BOM-PLAN-147 · Text rendering of a BOM tree

`report` · trigger `called-by:BOMTree.__repr__` · applies to BOM · confidence high

The debugging representation prints each node on its own line, indented by depth, with item code, BOM name for BOM nodes, per unit quantity and exploded quantity.

**Evidence** [bom.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L96-L100) `BOMTree.__str__`; [bom.py L102–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L102-L106) `BOMTree.__repr__`

---

<a id="e-mfg-bom-plan-148"></a>

### E-MFG-BOM-PLAN-148 · BOM name pattern

`naming` · trigger `api:BOM.autoname` · applies to BOM · confidence high

A new BOM is named from the document type, the item code and a three digit index (`BOM-<item>-001`). The first lookup of existing BOMs that are not amendments filters the name for equality with a pattern ending in a wildcard character, so in practice it finds nothing and the index starts at 1; a later index is only computed by the collision retry (rule [E-MFG-BOM-PLAN-149](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-149)). A name longer than 140 characters has the item code cut to fit, and everything after the last space of the cut code is then dropped.

**Edge cases**

- Because the first index is 1 whenever that name is free, a deleted index 001 is reused even if higher indexes exist.
- Amended BOMs are normally named by the framework from the amended document name with a counter suffix, unless the amendment naming setting asks for default naming; a site document naming rule also takes precedence over this method.

**Open questions**

- The equality reading of the first name filter follows the framework convention that a plain value in a filter mapping means equality; it was not traced through the query builder.

**Evidence** [bom.py L188–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L188-L211) `BOM.autoname`; [bom.py L224–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L224-L229) `BOM.get_index_for_bom`; [naming.py L178–196](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L196) `set_new_name`; [naming.py L564–580](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L564-L580) `_set_amended_name`

**Tests cited** `TestBOM.test_bom_name_length`, `TestBOM.test_version_index`, `TestBOM.test_bom_versioning`

---

<a id="e-mfg-bom-plan-149"></a>

### E-MFG-BOM-PLAN-149 · BOM name collision retry

`naming` · trigger `api:BOM.autoname` · applies to BOM · confidence high

If the built name already exists, the index is recomputed from all non amendment BOMs whose name begins with the document type and item, and the name is rebuilt with it, without repeating the length truncation. The name prefix match can also pick up BOMs of other items whose code begins with this item code, so their index numbers raise the next index.

**Edge cases**

- A truncated long name that collides is replaced by the untruncated form.

**Evidence** [bom.py L213–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L213-L222) `BOM.autoname`

---

<a id="e-mfg-bom-plan-150"></a>

### E-MFG-BOM-PLAN-150 · Next version index from existing names

`calculation` · trigger `called-by:BOM.get_index_for_bom` · applies to BOM · confidence high

Names are split at slashes and hyphens; only those with more than one part and a non empty last part count. The next index is the highest numeric last part plus 1, and names that do not fit are ignored. A last part that is not a number counts as 0.

**Evidence** [bom.py L260–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L260-L277) `BOM.get_next_version_index`

**Tests cited** `TestBOM.test_version_index`, `TestBOM.test_bom_versioning`, `TestBOM.test_version_index`

---

<a id="e-mfg-bom-plan-151"></a>

### E-MFG-BOM-PLAN-151 · Data sent to the BOM form

`data-model` · trigger `api:BOM.onload` · applies to BOM · confidence high

When a BOM is opened, the form receives the Work Order multi level default (from a property override, else 1) and the list of its operations that create job cards by batch size. The list is empty when the BOM has no operations; the batch flag read is `create_job_card_based_on_batch_size` on the Operation.

**Evidence** [bom.py L231–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L231-L245) `BOM.onload`; [bom.py L247–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L247-L257) `BOM.set_onload_for_multi_level_bom`

---

<a id="e-mfg-bom-plan-152"></a>

### E-MFG-BOM-PLAN-152 · Missing conversion factors before validation

`defaulting` · trigger `before_validate` · applies to BOM · confidence high

Before validation, each component row (`items`) with a unit (`uom`) but no conversion factor gets one. The factor is 1 when the unit is the item stock unit or the item is not found; otherwise it is the factor in the unit conversion table of the item or its template, else the global unit conversion factor, else 1. Secondary item rows are not handled here.

**Evidence** [bom.py L279–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L279-L282) `BOM.before_validate`; [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`

---

<a id="e-mfg-bom-plan-153"></a>

### E-MFG-BOM-PLAN-153 · BOM validation order

`automation` · trigger `validate` · applies to BOM · confidence high

Validation first sets the web route from the name and refuses a missing company. It then checks operations setting, clears operations and inspection data, validates item and currencies, fills operation outputs and materials, sets exchange rates and row details, validates materials, routing and operations, computes quantities and costs, and finally checks semi finished goods, secondary items and cost allocation. The total costs are calculated twice during one validation: once directly and once again through the cost refresh, which does nothing for a cancelled document.

**Conditions**

- The cost refresh during validation does not save, update parents or refetch hour rates

**Steps**

1. Set route and require company.
2. Operations setting, cleanup, item and currency checks.
3. Operation outputs, materials, rates, row details.
4. Material, routing and operation checks.
5. Stock quantities, costs, exploded items, loss and unit checks.
6. Semi finished goods, secondary item and allocation checks.

**Refused when**

- No company is selected

**Evidence** [bom.py L284–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L284-L316) `BOM.validate`; [bom.py L747–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L747-L758) `BOM._update_cost`

---

<a id="e-mfg-bom-plan-154"></a>

### E-MFG-BOM-PLAN-154 · Output items of semi finished goods operations

`defaulting` · trigger `validate` · applies to BOM · confidence high

When semi finished goods are tracked, an operation with a sub BOM and no output takes that BOM's item, a final step is chosen if none is ticked, and a final step without output takes the BOM item.

**Evidence** [bom.py L318–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L318-L333) `BOM.set_operation_finished_goods`

---

<a id="e-mfg-bom-plan-155"></a>

### E-MFG-BOM-PLAN-155 · Choosing the final step

`defaulting` · trigger `called-by:BOM.set_operation_finished_goods` · applies to BOM · confidence high

If no operation is ticked as final, the only operation producing the BOM item is ticked; if none produces it and the last operation has no output, the last is ticked. With several producers nothing is ticked. If none produces the BOM item and the last operation already has a different output item, nothing is ticked either.

**Evidence** [bom.py L335–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L335-L343) `BOM.set_default_last_step`

**Tests cited** `TestBOM.test_make_in_stages_ticks_the_last_step_by_default`

---

<a id="e-mfg-bom-plan-156"></a>

### E-MFG-BOM-PLAN-156 · Semi finished goods steps must be complete

`validation` · trigger `validate` · applies to BOM · confidence high

With tracking and operations, all output and final step problems are collected and reported together as one refusal. On submitted documents, missing raw material problems are included too.

**Refused when**

- Any step problem exists; all are listed

**Evidence** [bom.py L345–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L345-L354) `BOM.validate_semi_finished_goods`

**Tests cited** `TestBOM.test_make_in_stages_lists_every_step_problem_together`, `TestBOM.test_make_in_stages_lists_every_step_problem_together`, `TestBOM.test_make_in_stages_submit_lists_steps_without_raw_materials`

---

<a id="e-mfg-bom-plan-157"></a>

### E-MFG-BOM-PLAN-157 · Step output item problems

`validation` · trigger `called-by:BOM.validate_semi_finished_goods` · applies to BOM · confidence high

Each step must name an output item, and the final step's output must be the BOM item. Each problem names the step position and operation.

**Evidence** [bom.py L359–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L359-L375) `BOM.get_output_item_problems`; [bom.py L356–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L356-L357) `BOM.get_step_label`

**Tests cited** `TestBOM.test_final_operation_must_produce_the_bom_item`

---

<a id="e-mfg-bom-plan-158"></a>

### E-MFG-BOM-PLAN-158 · Exactly one final step

`validation` · trigger `called-by:BOM.validate_semi_finished_goods` · applies to BOM · confidence high

Exactly one step must be ticked as final; none, or more than one (listing their positions), is a problem.

**Evidence** [bom.py L377–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L377-L393) `BOM.get_last_step_problems`

---

<a id="e-mfg-bom-plan-159"></a>

### E-MFG-BOM-PLAN-159 · Steps need raw materials on submission

`validation` · trigger `called-by:BOM.validate_semi_finished_goods` · applies to BOM · confidence high

A step with an output item and no sub BOM must have at least one component row linked to its position.

**Evidence** [bom.py L395–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L395-L404) `BOM.get_raw_material_problems`

**Tests cited** `TestBOM.test_make_in_stages_submit_lists_steps_without_raw_materials`

---

<a id="e-mfg-bom-plan-160"></a>

### E-MFG-BOM-PLAN-160 · Secondary item row checks

`validation` · trigger `validate` · applies to BOM · confidence high

An item may appear only once per secondary type. Only Valuation Rate rows may use the BOM's own finished item. A row's process loss percentage must be below 100.

**Refused when**

- Duplicate item and type
- The finished item is listed with a non Valuation Rate type
- Process loss percentage is 100 or more

**Evidence** [bom.py L406–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L406-L432) `BOM.validate_secondary_items`

**Tests cited** `TestBOM.test_duplicate_secondary_item_not_allowed`, `TestBOM.test_fg_item_not_allowed_in_secondary_items`, `TestBOM.test_duplicate_secondary_item_not_allowed`, `TestBOM.test_fg_item_not_allowed_in_secondary_items`

---

<a id="e-mfg-bom-plan-161"></a>

### E-MFG-BOM-PLAN-161 · Component stock unit follows the item

`defaulting` · trigger `validate` · applies to BOM · confidence high

Each component row whose stock unit differs from its item's current stock unit is corrected. Only the stock unit (`stock_uom`) is changed. This runs after stock quantities and costs have been computed, and they are not recomputed here.

**Evidence** [bom.py L434–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L434-L449) `BOM.set_default_uom`

**Tests cited** `TestBOM.test_bom_raw_materials_stock_uom`

---

<a id="e-mfg-bom-plan-162"></a>

### E-MFG-BOM-PLAN-162 · Website listing context

`report` · trigger `api:BOM.get_context` · applies to BOM · confidence high

BOM is published as a website page type: the page is shown when `show_in_website` is on, using the BOM page template, and its context gets a single breadcrumb parent pointing to the list of all BOMs (route name `boms`).

**Evidence** [bom.py L451–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L451-L452) `BOM.get_context`; [bom.py L182–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L182-L185) `<module>`; [hooks.py L155–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L155-L155) `<module>`

---

<a id="e-mfg-bom-plan-163"></a>

### E-MFG-BOM-PLAN-163 · Recursion check after saving

`validation` · trigger `on_update` · applies to BOM · confidence high

Saving clears the cached child list of the BOM and then checks for recursion.

**Evidence** [bom.py L454–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L454-L456) `BOM.on_update`

---

<a id="e-mfg-bom-plan-164"></a>

### E-MFG-BOM-PLAN-164 · Submitting a BOM

`state` · trigger `on_submit` · applies to BOM · confidence high

Submission updates the default BOM, the originating BOM Creator, and warns about a missing operating cost account.

**Evidence** [bom.py L458–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L458-L461) `BOM.on_submit`

---

<a id="e-mfg-bom-plan-165"></a>

### E-MFG-BOM-PLAN-165 · Missing operating cost account warning

`validation` · trigger `on_submit` · applies to BOM · confidence high

If the BOM has an operating cost and the company uses perpetual inventory but has no default operating cost account, a warning is shown without blocking.

**Evidence** [bom.py L463–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L463-L477) `BOM.warn_missing_operating_cost_account`

---

<a id="e-mfg-bom-plan-166"></a>

### E-MFG-BOM-PLAN-166 · Cancelling a BOM

`state` · trigger `on_cancel` · applies to BOM · confidence high

Cancelling a BOM sets `is_active` and `is_default` to 0 directly in the database, then validates BOM links, manages the default BOM of the item and updates the originating BOM Creator. The link check refuses the cancellation when the BOM is still used by an active submitted BOM or by an active Subcontracting BOM (rule [E-MFG-BOM-PLAN-227](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-227)). Because the BOM is now inactive, default management unsets it and, if the item named it as default, promotes another BOM (rule [E-MFG-BOM-PLAN-188](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-188)).

**Refused when**

- The BOM is used as a sub BOM by an active submitted BOM.
- The BOM is the finished good BOM of an active Subcontracting BOM.

**Evidence** [bom.py L479–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L479-L486) `BOM.on_cancel`; [bom.py L1515–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1515-L1544) `BOM.validate_bom_links`

**Tests cited** `TestBOM.test_cancelling_the_default_bom_promotes_another_active_bom`, `TestBOM.test_cancelling_the_default_bom_promotes_another_active_bom`, `TestBOM.test_bom_used_in_another_boms_operation_cannot_be_deactivated`

---

<a id="e-mfg-bom-plan-167"></a>

### E-MFG-BOM-PLAN-167 · Feeding BOM status back to the BOM Creator

`integration` · trigger `on_submit; on_cancel` · applies to BOM · confidence high

For a BOM made by a BOM Creator, its source row is marked created when submitted and not otherwise, without changing the modified time, and the creator recomputes and saves its status. The row is updated only when the BOM records it (`bom_creator_item`), and nothing happens for a BOM without `bom_creator`.

**Evidence** [bom.py L488–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L488-L502) `BOM.update_bom_creator_status`; [bom.py L458–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L458-L461) `BOM.on_submit`; [bom.py L479–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L479-L486) `BOM.on_cancel`; [bom_creator.py L147–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.py#L147-L150) `BOMCreator.set_status`

---

<a id="e-mfg-bom-plan-168"></a>

### E-MFG-BOM-PLAN-168 · Cost allocation between finished good and secondary items

`calculation` · trigger `called-by:BOM.calculate_cost` · applies to BOM · confidence high

Valuation Rate and Manual rows get a zero allocation and their cost counts as own cost. The finished good's percentage is 100 less the sum of row percentages, rounded, and its amount is that share of raw material cost less own costs. Own cost is summed from the row costs without further rounding.

**Formula**

finished good percent = round(100 - sum of row percentages); finished good amount = round((raw_material_cost - own_cost) * percent / 100)

**Evidence** [bom.py L504–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L504-L519) `BOM.set_fg_cost_allocation`

---

<a id="e-mfg-bom-plan-169"></a>

### E-MFG-BOM-PLAN-169 · Secondary item cost may not exceed raw material cost

`validation` · trigger `validate` · applies to BOM · confidence high

A total secondary item cost greater than the raw material cost is refused.

**Refused when**

- Secondary cost exceeds raw material cost

**Evidence** [bom.py L521–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L521-L527) `BOM.validate_secondary_items_cost`

---

<a id="e-mfg-bom-plan-170"></a>

### E-MFG-BOM-PLAN-170 · Allocation must total 100 percent

`validation` · trigger `validate` · applies to BOM · confidence high

The finished good percentage plus all secondary row percentages, rounded to the field precision, must equal 100. Because the finished good percentage is derived as 100 minus the row percentages, this check can fail only through rounding; rows that together exceed 100 percent give a negative finished good percentage, which this check does not catch.

**Refused when**

- The total is not 100

**Porting notes**

- The type definition declares `cost_allocation_per` non negative, and the framework checks non negative fields after the validate event, so a negative finished good share is expected to be refused there.

**Evidence** [bom.py L529–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L529-L535) `BOM.validate_total_cost_allocation`; [bom.py L514–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L514-L514) `BOM.set_fg_cost_allocation`; [document.py L1087–1104](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1087-L1104) `Document._validate`; [bom.json L723–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.json#L723-L729) `<module>`

---

<a id="e-mfg-bom-plan-171"></a>

### E-MFG-BOM-PLAN-171 · Changes allowed after submission are revalidated

`state` · trigger `on_update_after_submit` · applies to BOM · confidence high

Updating a submitted BOM rechecks links to other BOMs and reapplies default BOM management.

**Evidence** [bom.py L537–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L537-L539) `BOM.on_update_after_submit`

---

<a id="e-mfg-bom-plan-172"></a>

### E-MFG-BOM-PLAN-172 · Item lookup must succeed

`validation` · trigger `called-by:BOM.get_bom_material_detail` · applies to BOM · confidence high

The item data used by the BOM is the full cached Item record, read without a permission check; an empty result is refused as a missing item. Loading a non existent item fails inside the framework before this check.

**Refused when**

- The item does not exist

**Evidence** [bom.py L541–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L541-L547) `BOM.get_item_det`; [item.py L1756–1768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1756-L1768) `_get_item_details`

---

<a id="e-mfg-bom-plan-173"></a>

### E-MFG-BOM-PLAN-173 · Loading routing on request

`permission` · trigger `api:BOM.get_routing` · applies to BOM · confidence high

Fetching a routing requires read permission on it, then copies its operations.

**Evidence** [bom.py L549–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L549-L554) `BOM.get_routing`

**Tests cited** `TestBOM.test_get_routing_checks_routing_read_permission`

---

<a id="e-mfg-bom-plan-174"></a>

### E-MFG-BOM-PLAN-174 · Copying routing operations

`automation` · trigger `called-by:BOM.set_routing_operations; api:BOM.get_routing` · applies to BOM · confidence high

When a routing is set, operations are replaced by its rows ordered by sequence and position, carrying sequence, operation, workstation and type, description, time, batch size, operating cost, position, hour rate and costing flags. Each hour rate is divided by the BOM conversion rate and rounded. Nothing happens when no routing is set. The costing flags copied are `set_cost_based_on_bom_qty` and `fixed_time`; the routing hour rate is treated as a company currency figure.

**Formula**

hour_rate = round(routing rate / conversion_rate)

**Evidence** [bom.py L556–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L556-L566) `BOM.set_operations_from_routing`; [bom.py L569–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L569-L583) `BOM._get_routing_fields`; [bom.py L549–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L549-L554) `BOM.get_routing`; [bom.py L1557–1559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1557-L1559) `BOM.set_routing_operations`

**Tests cited** `TestBOM.test_routing_change_replaces_operations`, `TestBOM.test_routing_change_replaces_operations`

---

<a id="e-mfg-bom-plan-175"></a>

### E-MFG-BOM-PLAN-175 · Refreshing component details on save

`defaulting` · trigger `validate` · applies to BOM · confidence high

For each component the sub BOM currency is checked, the sub BOM cleared if the row is not to be exploded, and details fetched with rate. Only empty row fields are filled, the source warehouse defaulting to the BOM's. A row is "empty" when its value is missing, blank or zero, so a zero rate or a zero flag is filled again. A row with no sub BOM that is allowed to explode receives the item default BOM (`default_bom`), because the detail lookup falls back to it and the empty `bom_no` is then filled. A nonzero rate already on a row is kept here; for stock and phantom rows it is replaced later by the raw material costing (rule [E-MFG-BOM-PLAN-216](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-216)).

**Evidence** [bom.py L585–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L585-L613) `BOM.set_bom_material_details`; [bom.py L641–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L641-L641) `BOM.get_bom_material_detail`

---

<a id="e-mfg-bom-plan-176"></a>

### E-MFG-BOM-PLAN-176 · Secondary item details on save

`defaulting` · trigger `validate` · applies to BOM · confidence high

Secondary rows fetch item details without a rate and fill only fields that are empty (missing, not merely zero).

**Evidence** [bom.py L615–626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L615-L626) `BOM.set_secondary_items_details`

---

<a id="e-mfg-bom-plan-177"></a>

### E-MFG-BOM-PLAN-177 · Component detail lookup inputs

`defaulting` · trigger `api:BOM.get_bom_material_detail` · applies to BOM · confidence high

Arguments may arrive as text. The sub BOM defaults to the item's default BOM, include in manufacturing to the given or item value, and item fields are merged in. The price list rate factor is recomputed because the form may send a stale one.

**Evidence** [bom.py L628–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L628-L652) `BOM.get_bom_material_detail`

---

<a id="e-mfg-bom-plan-178"></a>

### E-MFG-BOM-PLAN-178 · Component detail values returned

`calculation` · trigger `api:BOM.get_bom_material_detail` · applies to BOM · confidence high

The result has name, description, image, units (factor 1 if missing), sub BOM, phantom flag from the sub BOM, rate (0 unless requested), base rate as rate times conversion rate, quantities defaulting to each other then 1, and supplier flag. Phantom rows are forced to explode, and rows marked not to explode drop the sub BOM. The base rate uses a conversion rate of 1 when the BOM has none. The phantom flag is read from the sub BOM before a do-not-explode row has its sub BOM cleared, and `include_item_in_manufacturing` is returned as a whole number.

**Evidence** [bom.py L653–678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L653-L678) `BOM.get_bom_material_detail`

---

<a id="e-mfg-bom-plan-179"></a>

### E-MFG-BOM-PLAN-179 · Sub BOM currency must match

`validation` · trigger `validate` · applies to BOM · confidence high

Before a component's details are filled, a sub BOM set on the row must have the same currency as the BOM being saved (`currency`); otherwise the save is refused with the row position and sub BOM name.

**Refused when**

- Sub BOM currency differs

**Evidence** [bom.py L680–686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L680-L686) `BOM.validate_bom_currency`

---

<a id="e-mfg-bom-plan-180"></a>

### E-MFG-BOM-PLAN-180 · Choosing the raw material rate source

`calculation` · trigger `called-by:BOM.calculate_rm_cost; BOM.get_bom_material_detail; BOM._set_own_cost_secondary_items; work_order.get_raw_material_rate` · applies to BOM · confidence high

A missing costing basis becomes Valuation Rate. A forced valuation request uses the bin average. Otherwise customer provided and supplier sourced items cost 0; a sub BOM's unit cost times conversion factor is used when the BOM takes sub assembly rates or the row is phantom; else the basis rate applies, times the price list exchange rate for price lists. The result is divided by the BOM conversion rate. The missing basis is written onto the document. A call with no arguments gives 0, and the source rate by basis is described in rules [E-MFG-BOM-PLAN-236](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-236) to [E-MFG-BOM-PLAN-240](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-240). The Work Order raw material lookup calls this with notices off and a conversion factor of 1 and multiplies the result back by the BOM conversion rate.

**Formula**

rate = source rate / (conversion_rate or 1)

**Evidence** [bom.py L688–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L688-L712) `BOM.get_rm_rate`; [bom.py L726–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L726-L726) `BOM.get_rm_rate`; [work_order.py L3686–3700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3686-L3700) `get_raw_material_rate`

**Tests cited** `TestBOM.test_subcontractor_sourced_item`, `TestBOM.test_rm_rate_scoped_to_source_warehouse`, `TestBOM.test_price_list_rate_conversion_applies_only_to_price_list_rates`

---

<a id="e-mfg-bom-plan-181"></a>

### E-MFG-BOM-PLAN-181 · Missing rate notices

`validation` · trigger `called-by:BOM.get_rm_rate` · applies to BOM · confidence high

A zero price list rate shows a price not found notice; other bases show a not found notice only when the caller asks for notices. The save is not blocked.

**Evidence** [bom.py L713–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L713-L725) `BOM.get_rm_rate`

---

<a id="e-mfg-bom-plan-182"></a>

### E-MFG-BOM-PLAN-182 · Updating the cost of a saved BOM

`automation` · trigger `api:BOM.update_cost` · applies to BOM · confidence high

Saving callers reload the stored BOM and need write permission. Parent updating happens only when saving.

**Evidence** [bom.py L728–745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L728-L745) `BOM.update_cost`

**Tests cited** `TestBOM.test_update_cost_saves_the_stored_bom_not_the_posted_one`, `TestBOM.test_update_cost_without_save_writes_nothing`

---

<a id="e-mfg-bom-plan-183"></a>

### E-MFG-BOM-PLAN-183 · Cost update and propagation

`calculation` · trigger `called-by:BOM.update_cost` · applies to BOM · confidence high

Cancelled BOMs are skipped. Submitted ones may change after submission. Exchange rates and costs are recalculated, saved when asked, and if either total changed parents are updated. A notice says whether costs changed unless called from a child. The update of parents also requires the caller to ask for it, and it compares both total cost and company currency total cost with their earlier values. The no-change message depends on whether the recalculation produced a different total cost. This routine runs none of the secondary cost or allocation checks of validation. The hour rate refresh is on unless the caller turns it off. `update_cost` reaches this routine with parent updating only when saving, and reloads the stored BOM first for saving callers on an existing record (rule [E-MFG-BOM-PLAN-182](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-182)).

**Evidence** [bom.py L747–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L747-L771) `BOM._update_cost`; [bom.py L728–745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L728-L745) `BOM.update_cost`

**Tests cited** `TestBOM.test_parent_bom_follows_child_base_total_cost`, `TestBOM.test_bom_cost_update_flag`

---

<a id="e-mfg-bom-plan-184"></a>

### E-MFG-BOM-PLAN-184 · Parent BOMs are recosted

`automation` · trigger `called-by:BOM._update_cost` · applies to BOM · confidence high

Every submitted BOM holding this one as a sub BOM is recosted as a child, which in turn can recost its own parents. The query does not require the parent to be active. Each parent is recosted with saving on, hour rates refreshed and its own parents updated if its totals changed.

**Evidence** [bom.py L773–785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L773-L785) `BOM.update_parent_boms`; [bom.py L747–747](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L747-L747) `BOM._update_cost`

---

<a id="e-mfg-bom-plan-185"></a>

### E-MFG-BOM-PLAN-185 · Writing sub assembly unit cost to parent rows

`posting` · trigger `called-by:none found` · applies to BOM · confidence medium

Only when the BOM total cost (`total_cost`) is non-zero, this method divides it by the good quantity of the BOM (`get_good_qty`: `quantity` less `process_loss_qty`, falling back to the `quantity`, or 1, when that is not positive). It writes the result as `rate`, and `stock_qty` times it as `amount`, on every BOM Item row of a BOM that names this BOM as its `bom_no` and is not cancelled. When the total cost is zero or empty, the whole body is skipped: nothing is written and no error is raised.

**Conditions**

- The BOM `total_cost` is non-zero.
- Only rows with parent type BOM and `docstatus` below 2 are updated.

**Edge cases**

- A BOM whose total cost is zero or empty leaves the rows of the parent BOMs with their previous `rate` and `amount`; they are not reset to zero.
- No rounding is applied to the written rate or amount.

**Open questions**

- No Python caller was found.

**Formula**

rate = total_cost / good qty; amount = stock_qty * rate

**Evidence** [bom.py L787–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L787-L799) `BOM.update_parent_cost`; [bom.py L2683–2685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2683-L2685) `get_good_qty`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-mfg-bom-plan-186"></a>

### E-MFG-BOM-PLAN-186 · Unit cost of a sub assembly BOM

`calculation` · trigger `called-by:BOM.get_rm_rate` · applies to BOM · confidence high

It is the active BOM's company currency total cost divided by its good quantity, 0 if no active BOM. The BOM document status is not checked, only `is_active`. The good quantity is the quantity less process loss quantity, falling back to the quantity (or 1) when that is not positive.

**Evidence** [bom.py L801–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L801-L808) `BOM.get_bom_unitcost`; [bom.py L2683–2685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2683-L2685) `get_good_qty`

**Tests cited** `TestBOM.test_sub_assembly_cost_is_per_good_unit_after_process_loss`, `TestBOM.test_sub_assembly_cost_is_per_good_unit_after_process_loss`

---

<a id="e-mfg-bom-plan-187"></a>

### E-MFG-BOM-PLAN-187 · Default BOM of an item

`state` · trigger `on_submit; on_cancel; on_update_after_submit` · applies to BOM · confidence high

A default active BOM unsets other defaults of the item and is written to the item. Otherwise, if the item has no submitted default and this one is active, it becomes default. Else it is unset as default. Setting the default unticks `is_default` on every other BOM of the item whatever its status. The check for an existing default counts any submitted default BOM of the item, active or not. Consequently, unticking `is_default` after submission on an active BOM, when the item has no other submitted default, ticks it again.

**Evidence** [bom.py L810–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L810-L829) `BOM.manage_default_bom`; [__init__.py L26–34](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L26-L34) `set_default`

**Tests cited** `TestBOM.test_default_bom`, `TestBOM.test_set_default_bom_for_item_having_single_bom`, `TestBOM.test_default_bom`, `TestBOM.test_set_default_bom_for_item_having_single_bom`

---

<a id="e-mfg-bom-plan-188"></a>

### E-MFG-BOM-PLAN-188 · Replacing a lost default BOM

`state` · trigger `called-by:BOM.manage_default_bom` · applies to BOM · confidence high

Unsetting a BOM that the item names as default promotes the newest other active submitted BOM, or leaves the item without one. When no candidate exists the item default BOM is emptied.

**Evidence** [bom.py L831–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L831-L845) `BOM._unset_default_bom`

**Tests cited** `TestBOM.test_cancelling_the_default_bom_promotes_another_active_bom`

---

<a id="e-mfg-bom-plan-189"></a>

### E-MFG-BOM-PLAN-189 · Operations need the manufacturing setting

`validation` · trigger `validate` · applies to BOM · confidence high

Turning on operations is refused when operations and job cards are disabled in Manufacturing Settings, unless the saved BOM already had them.

**Refused when**

- Operations are enabled while the setting is off

**Evidence** [bom.py L847–864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L847-L864) `BOM.validate_operations_enabled_in_manufacturing_settings`

**Tests cited** `TestBOM.test_new_bom_with_operations_needs_operations_enabled`, `TestBOM.test_existing_bom_with_operations_saves_after_operations_disabled`

---

<a id="e-mfg-bom-plan-190"></a>

### E-MFG-BOM-PLAN-190 · Clearing operations and inspection data

`defaulting` · trigger `validate` · applies to BOM · confidence high

Without operations, the operations table is emptied and semi finished goods tracking turned off. Without inspection, the quality template is cleared.

**Evidence** [bom.py L866–871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L866-L871) `BOM.clear_operations`; [bom.py L873–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L873-L875) `BOM.clear_inspection`

**Tests cited** `TestBOM.test_clear_inpection_quality`

---

<a id="e-mfg-bom-plan-191"></a>

### E-MFG-BOM-PLAN-191 · Finished item and quantity checks

`validation` · trigger `validate` · applies to BOM · confidence high

The finished item must exist, and its description, stock unit and name are copied to the BOM. The quantity must be non zero. The quantity test refuses only an empty or zero value; a negative value is left to the field non negative rule.

**Refused when**

- The item is missing
- The quantity is zero

**Evidence** [bom.py L877–889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L877-L889) `BOM.validate_main_item`

---

<a id="e-mfg-bom-plan-192"></a>

### E-MFG-BOM-PLAN-192 · Price list currency check

`validation` · trigger `validate` · applies to BOM · confidence high

With the Price List basis, the price list currency must be the BOM currency or the company currency. With no price list selected, the looked up currency is empty, so the same refusal fires.

**Refused when**

- Price list currency matches neither

**Evidence** [bom.py L891–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L891-L899) `BOM.validate_currency`; [bom.py L1405–1406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1405-L1406) `BOM.company_currency`

---

<a id="e-mfg-bom-plan-193"></a>

### E-MFG-BOM-PLAN-193 · Stock quantities of components and secondary items

`calculation` · trigger `validate` · applies to BOM · confidence high

A missing or stale conversion factor is refetched. With unit and quantity, stock quantity is factor times quantity; without unit, unit and quantity are taken from the stock values. Secondary item rows are included. When a row has a unit but its quantity is zero or empty, its stock quantity is left as it was. No rounding is applied to the product. The refetched factor follows the lookup described in rule [E-MFG-BOM-PLAN-152](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-152).

**Formula**

stock_qty = conversion_factor * qty

**Evidence** [bom.py L901–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L901-L909) `BOM.update_stock_qty`

**Tests cited** `TestBOM.test_conversion_factor_follows_changed_uom`, `TestBOM.test_conversion_factor_follows_changed_uom`, `TestBOM.test_conversion_factor_uses_global_uom_conversion`

---

<a id="e-mfg-bom-plan-194"></a>

### E-MFG-BOM-PLAN-194 · Detecting a stale conversion factor

`validation` · trigger `called-by:BOM.update_stock_qty` · applies to BOM · confidence high

A factor is stale when the item or unit of a saved row changed but the factor, at field precision, did not.

**Evidence** [bom.py L911–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L911-L919) `BOM.has_stale_conversion_factor`

---

<a id="e-mfg-bom-plan-195"></a>

### E-MFG-BOM-PLAN-195 · Whole number units on components

`validation` · trigger `validate` · applies to BOM · confidence high

On component rows (`BOM Item`), the quantity in the row unit (`qty` against `uom`) and the stock quantity (`stock_qty` against `stock_uom`) must be whole numbers, after rounding to field precision, when the unit is flagged must be whole number; empty or zero quantities are not checked. A fractional value refuses the save.

**Refused when**

- A quantity is fractional in a unit that requires whole numbers.

**Evidence** [bom.py L921–925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L921-L925) `BOM.validate_uom_is_interger`; [transaction_base.py L781–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L781-L795) `validate_uom_is_integer`; [transaction_base.py L825–831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L831) `validate_qty_is_integer`

---

<a id="e-mfg-bom-plan-196"></a>

### E-MFG-BOM-PLAN-196 · BOM exchange rate

`defaulting` · trigger `validate` · applies to BOM · confidence high

In company currency the rate is 1. Otherwise a rate of 1, zero or less, or stale after a currency change is replaced by the buying exchange rate. The rate is looked up for the current date with the buying side. The lookup takes the latest stored Currency Exchange record on or before that date (limited to the stale window when stale rates are not allowed), else the inverse of a record for the opposite direction, else 0 when the external exchange service is disabled, else a pegged or external provider rate, and 0 with a notice when the provider fails.

**Conditions**

- A rate change is treated as stale only when a saved version exists, the currency differs from it and the rate is unchanged at field precision.

**Settings**

- Accounts Settings `allow_stale` and `stale_days` limit how old a stored rate may be.
- Currency Exchange Settings `disabled` stops the external lookup.

**Evidence** [bom.py L927–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L927-L933) `BOM.set_conversion_rate`; [bom.py L935–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L935-L944) `BOM.has_stale_conversion_rate`; [utils.py L112–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L112-L137) `get_exchange_rate`; [utils.py L203–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L203-L210) `get_exchange_rate`; [utils.py L72–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L72-L87) `get_stored_exchange_rate`

**Tests cited** `TestBOM.test_currency_change_fetches_conversion_rate`, `TestBOM.test_currency_change_fetches_conversion_rate`

---

<a id="e-mfg-bom-plan-197"></a>

### E-MFG-BOM-PLAN-197 · Price list exchange rate

`defaulting` · trigger `validate; called-by:BOM.get_bom_material_detail; called-by:BOM._update_cost` · applies to BOM · confidence high

For valuation or last purchase bases it is 1. Otherwise the price list currency is read; a company currency list uses 1, a BOM currency list uses the BOM rate, and another currency uses the buying exchange rate, keeping the old value if none. Without a currency nothing changes.

**Evidence** [bom.py L946–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L946-L967) `BOM.set_plc_conversion_rate`

**Tests cited** `TestBOM.test_price_list_currency_and_rate_are_set_on_the_server`, `TestBOM.test_price_list_in_bom_currency_uses_bom_conversion_rate`, `TestBOM.test_price_list_in_bom_currency_uses_bom_conversion_rate`, `TestBOM.test_price_list_currency_and_rate_are_set_on_the_server`

---

<a id="e-mfg-bom-plan-198"></a>

### E-MFG-BOM-PLAN-198 · Component material checks

`validation` · trigger `validate` · applies to BOM · confidence high

A BOM needs at least one component row. For each row with a sub BOM, that BOM must be active, submitted (the submission test is skipped while the test suite runs) and must produce the row item or the template of the row item, compared without regard to letter case. Every component quantity (`qty`) must be greater than zero.

**Refused when**

- No components
- A quantity is zero or less
- A sub BOM is not active.
- A sub BOM is not submitted.
- A sub BOM does not produce the row item or its template.

**Evidence** [bom.py L969–983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L969-L983) `BOM.validate_materials`; [bom.py L1971–1975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1971-L1975) `validate_production_bom`; [bom.py L1978–1984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1978-L1984) `get_usable_bom`; [bom.py L1989–1991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1989-L1991) `_bom_produces_item`

**Tests cited** `TestBOM.test_bom_with_service_item_cost`

---

<a id="e-mfg-bom-plan-199"></a>

### E-MFG-BOM-PLAN-199 · Fixed assets and disabled items are refused

`validation` · trigger `validate` · applies to BOM · confidence high

Components may not be fixed assets. The finished item, components, secondary items and step outputs may not be disabled.

**Refused when**

- A component is a fixed asset
- A used item is disabled

**Evidence** [bom.py L985–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L985-L1005) `BOM.validate_materials`

**Tests cited** `TestBOM.test_do_not_include_manufacturing_and_fixed_items`

---

<a id="e-mfg-bom-plan-200"></a>

### E-MFG-BOM-PLAN-200 · BOM recursion is refused

`validation` · trigger `on_update` · applies to BOM · confidence high

Over this BOM and all sub BOMs reachable from it, no row may use this BOM as a sub BOM, or use this BOM's item with a sub BOM. The finished item may reappear as a plain raw material. The check runs when the document is saved, not on updates made after submission.

**Evidence** [bom.py L1023–1039](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1023-L1039) `BOM.check_recursion`

**Tests cited** `TestBOM.test_bom_recursion_1st_level`, `TestBOM.test_bom_recursion_transitive`, `TestBOM.test_bom_recursion_1st_level`, `TestBOM.test_bom_recursion_transitive`

---

<a id="e-mfg-bom-plan-201"></a>

### E-MFG-BOM-PLAN-201 · Recursion refusal message

`validation` · trigger `called-by:BOM.check_recursion` · applies to BOM · confidence high

The refusal uses a dedicated recursion error type and, when the conflicting BOM is another one of the same item, suggests ticking do not explode.

**Refused when**

- A recursion is found

**Evidence** [bom.py L1010–1021](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1010-L1021) `BOM.check_recursion._throw_error`

---

<a id="e-mfg-bom-plan-202"></a>

### E-MFG-BOM-PLAN-202 · Materials of operation BOMs

`automation` · trigger `validate` · applies to BOM · confidence high

With tracking, each operation with a sub BOM and output loads that BOM's materials for the output quantity, replacing existing step materials only when the sub BOM was changed. The quantity passed is `finished_good_qty`, and the import is refused when the sub BOM is not a submitted BOM of the output item (rule [E-MFG-BOM-PLAN-206](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-206)). That refusal stops the validation of the BOM being saved.

**Refused when**

- A step sub BOM is not a submitted BOM of the step output item.

**Evidence** [bom.py L1041–1053](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1041-L1053) `BOM.set_materials_based_on_operation_bom`; [bom.py L1118–1119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1118-L1119) `BOM.add_materials_from_bom`

**Tests cited** `TestBOM.test_operation_bom_materials_expand_on_single_pass_submit`, `TestBOM.test_changing_step_bom_replaces_its_raw_materials`

---

<a id="e-mfg-bom-plan-203"></a>

### E-MFG-BOM-PLAN-203 · When a changed step BOM replaces materials

`validation` · trigger `called-by:BOM.set_materials_based_on_operation_bom` · applies to BOM · confidence high

Replacement happens only for a saved operation whose sub BOM changed while its material rows are still the same rows as last saved.

**Evidence** [bom.py L1055–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1055-L1064) `BOM.operation_bom_changed`; [bom.py L1774–1775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1774-L1775) `get_step_material_names`; [bom.py L1066–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1066-L1067) `BOM.remove_operation_materials`

**Tests cited** `TestBOM.test_saving_keeps_edits_to_materials_imported_for_a_changed_step_bom`

---

<a id="e-mfg-bom-plan-204"></a>

### E-MFG-BOM-PLAN-204 · Adding raw materials to a step

`automation` · trigger `api:BOM.add_raw_materials` · applies to BOM · confidence high

Each given row is filled with item data and linked to the step. An existing row for the same item and step only gets the new quantity; otherwise a new row set not to explode is appended, flagged sub assembly if some operation produces it. The BOM is then saved. The method saves the BOM itself and makes no separate permission check before that save. A new row has its name and position cleared; conversion factor, unit and stock quantity are filled by the save.

**Evidence** [bom.py L1069–1092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1069-L1092) `BOM.add_raw_materials`; [bom.py L1104–1107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1104-L1107) `BOM.get_item_data`

**Tests cited** `TestBOM.test_add_raw_materials_when_item_is_used_by_another_operation`, `TestBOM.test_add_raw_materials_when_item_is_used_by_another_operation`

---

<a id="e-mfg-bom-plan-205"></a>

### E-MFG-BOM-PLAN-205 · Which items are sub assemblies of this BOM

`data-model` · trigger `called-by:BOM.add_raw_materials` · applies to BOM · confidence high

An item is a sub assembly when some operation of the BOM names it as output.

**Evidence** [bom.py L1094–1102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1094-L1102) `BOM.is_sub_assembly_item`

---

<a id="e-mfg-bom-plan-206"></a>

### E-MFG-BOM-PLAN-206 · Importing a sub BOM into a step

`automation` · trigger `api:BOM.add_materials_from_bom` · applies to BOM · confidence high

The sub BOM must be submitted and belong to the output item. With replace, the step's rows are removed first; a leading blank row empties the table. If the step already has rows nothing is added.

**Refused when**

- No submitted BOM of that name exists for the item

**Edge cases**

- The step comparison uses the value as passed.

**Evidence** [bom.py L1109–1132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1109-L1132) `BOM.add_materials_from_bom`

---

<a id="e-mfg-bom-plan-207"></a>

### E-MFG-BOM-PLAN-207 · Imported material row values

`calculation` · trigger `called-by:BOM.add_materials_from_bom; api:erpnext.manufacturing.doctype.bom.bom.get_bom_items` · applies to BOM, Material Request, Stock Entry · confidence high

Unexploded sub BOM items for the quantity (default 1) are added in stock unit with factor 1, set not to explode, linked to the step and flagged if sub assemblies. The items come from a read permission checked lookup that includes non stock items, expands phantom rows, merges rows of the same item and operation, and returns them sorted by item code. Quantities are the sub BOM stock quantity per unit of its quantity, with no process loss adjustment, times the requested quantity. The same lookup, also exposed as `get_bom_items` ([E-MFG-BOM-PLAN-247](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-247)) and therefore used by other callers of that method, returns quantities in the stock unit. Nothing is copied when the BOM already has a row for that operation row.

**Conditions**

- The copy reads direct rows only (`fetch_exploded` = 0).
- No row of the BOM already carries the same `operation_row_id`.

**Evidence** [bom.py L1127–1144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1127-L1144) `BOM.add_materials_from_bom`; [bom.py L1946–1950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1946-L1950) `get_bom_items`; [bom.py L1807–1808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1807-L1808) `get_bom_items_as_dict`; [bom.py L1890–1911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1890-L1911) `get_bom_items_as_dict`; [bom.py L1785–1785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1785-L1785) `get_bom_items_as_dict`

**Tests cited** `TestBOM.test_materials_imported_for_a_step_bom_are_in_stock_uom`, `TestBOM.test_materials_imported_for_a_step_bom_are_in_stock_uom`

---

<a id="e-mfg-bom-plan-208"></a>

### E-MFG-BOM-PLAN-208 · Collecting all sub BOMs

`data-model` · trigger `called-by:BOM.check_recursion` · applies to BOM · confidence high

The BOM and every BOM reachable through component sub BOMs are gathered breadth first without repeats and returned deepest first. Child lists are cached per BOM.

**Evidence** [bom.py L1146–1171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1146-L1171) `BOM.traverse_tree`; [bom.py L1147–1156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1147-L1156) `BOM.traverse_tree._get_children`

---

<a id="e-mfg-bom-plan-209"></a>

### E-MFG-BOM-PLAN-209 · Total cost of a BOM

`calculation` · trigger `called-by:BOM.validate` · applies to BOM · confidence high

Operation, raw material and secondary costs and allocation are computed, and exploded costs too when saving. Total is operating plus raw material less secondary cost; the company total is rounded. A changed total marks the cost updated. Only the company currency total is rounded, to its field precision; the BOM currency total is not rounded here, and the changed flag compares the BOM currency total.

**Formula**

total = operating + raw material - secondary

**Evidence** [bom.py L1173–1192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1173-L1192) `BOM.calculate_cost`

**Tests cited** `TestBOM.test_bom_cost`, `TestBOM.test_base_costs_are_rounded_for_foreign_currency_bom`

---

<a id="e-mfg-bom-plan-210"></a>

### E-MFG-BOM-PLAN-210 · Operating cost of a BOM with operations

`calculation` · trigger `called-by:BOM.calculate_cost` · applies to BOM · confidence high

Rows with a workstation or type refresh rate and time first. Batch costed rows count unit cost times BOM quantity, others their own cost. Totals are summed and the company total rounded. A row is costed per batch when it is not fixed time and either `set_cost_based_on_bom_qty` is on or its Operation creates job cards by batch size. A BOM with neither operations nor finished goods based costing has an operating cost of 0.

**Evidence** [bom.py L1194–1210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1194-L1210) `BOM.calculate_op_cost`; [bom.py L1219–1219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1219-L1219) `BOM.calculate_op_cost`; [bom.py L1699–1702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1699-L1702) `is_costed_per_batch`

**Tests cited** `TestBOM.test_bom_cost_with_batch_size`, `TestBOM.test_batch_operating_cost_matches_work_order`

---

<a id="e-mfg-bom-plan-211"></a>

### E-MFG-BOM-PLAN-211 · Operating cost per finished quantity

`calculation` · trigger `called-by:BOM.calculate_cost` · applies to BOM · confidence high

Without operations but with finished goods based costing, cost is quantity times cost per BOM quantity, and company cost multiplies by the conversion rate.

**Formula**

operating = quantity * operating_cost_per_bom_quantity

**Evidence** [bom.py L1212–1219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1212-L1219) `BOM.calculate_op_cost`

**Tests cited** `TestBOM.test_bom_cost_with_fg_based_operating_cost`

---

<a id="e-mfg-bom-plan-212"></a>

### E-MFG-BOM-PLAN-212 · Which operation rows are costed per batch of the BOM quantity

`calculation` · trigger `called-by:BOM.calculate_op_cost` · applies to BOM · confidence high

When the BOM sums operating cost, an operation row is costed per batch only if it is not marked `fixed_time` and either the row has `set_cost_based_on_bom_qty` or its Operation has `create_job_card_based_on_batch_size`. For such a row the BOM adds the row cost per unit (`cost_per_unit`, and `base_cost_per_unit` for company currency) times the BOM `quantity`. Every other row contributes its own `operating_cost` and `base_operating_cost` unchanged.

**Conditions**

- The BOM has `with_operations` set.

**Formula**

per batch: operating_cost = cost_per_unit * quantity; base_operating_cost = base_cost_per_unit * quantity

**Evidence** [bom.py L1697–1702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1697-L1702) `is_costed_per_batch`; [bom.py L1198–1210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1198-L1210) `BOM.calculate_op_cost`

**Tests cited** `TestBOM.test_fixed_time_operation_is_not_costed_per_batch`, `TestBOM.test_operation_no_longer_batch_based_is_not_costed_per_batch`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-213"></a>

### E-MFG-BOM-PLAN-213 · Operation hour rate

`calculation` · trigger `called-by:BOM.calculate_op_cost` · applies to BOM · confidence high

A stale rate is reset first. A missing rate, or a requested refresh, takes the workstation's or workstation type's rate (if non zero) divided by the conversion rate. The company rate is the rate times the conversion rate, rounded. When the row has a workstation, the workstation type rate is not consulted even if the workstation rate is zero; a zero rate leaves the row rate as it was.

**Evidence** [bom.py L1221–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1221-L1238) `BOM.update_rate_and_time`

**Tests cited** `TestBOM.test_operation_hour_rate_follows_workstation_and_conversion_rate`

---

<a id="e-mfg-bom-plan-214"></a>

### E-MFG-BOM-PLAN-214 · Operation row costs

`calculation` · trigger `called-by:BOM.calculate_op_cost` · applies to BOM · confidence high

With a time, operating cost is hour rate times minutes over 60.0, company cost is rounded, and unit costs divide by batch size (1.0 if none). The row is saved only when refreshing rates with saving. A row with no time keeps whatever costs it already had. The batch unit cost in company currency is derived from the unrounded company cost.

**Formula**

cost = hour_rate * time_in_mins / 60.0; unit cost = cost / batch_size

**Evidence** [bom.py L1240–1248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1240-L1248) `BOM.update_rate_and_time`

---

<a id="e-mfg-bom-plan-215"></a>

### E-MFG-BOM-PLAN-215 · Refreshing a stale manual hour rate

`calculation` · trigger `called-by:BOM.update_rate_and_time` · applies to BOM · confidence high

Only when the rate is unchanged since last save: a changed workstation or type clears it; a changed conversion rate rescales it so the company value stays the same.

**Formula**

rate = rate * old conversion / new conversion

**Evidence** [bom.py L1250–1265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1250-L1265) `BOM.update_stale_hour_rate`

**Tests cited** `TestBOM.test_operation_hour_rate_follows_workstation_and_conversion_rate`

---

<a id="e-mfg-bom-plan-216"></a>

### E-MFG-BOM-PLAN-216 · Raw material cost

`calculation` · trigger `called-by:BOM.calculate_cost` · applies to BOM · confidence high

Stock and phantom rows get a fresh rate without notices. Company rate, amount (from rounded rate and quantity), company amount and consumption per unit are computed. Changed rows are saved when asked, and totals summed with the company total rounded. Rows that are neither stock nor phantom keep their entered rate, even if supplier sourced. The fresh rate uses the row source warehouse, else the BOM default source warehouse. The raw material total in BOM currency is not rounded. When saving, a row is written only if its rate or company amount changed.

**Formula**

amount = round(round(rate) * round(qty)); base_amount = round(amount * conversion_rate)

**Evidence** [bom.py L1267–1307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1267-L1307) `BOM.calculate_rm_cost`

**Tests cited** `TestBOM.test_bom_cost_multi_uom_multi_currency_based_on_price_list`

---

<a id="e-mfg-bom-plan-217"></a>

### E-MFG-BOM-PLAN-217 · Secondary item costs

`calculation` · trigger `called-by:BOM.calculate_cost` · applies to BOM · confidence high

After own cost rows are set, percentage rows receive their share of raw material less own costs, with company value, rounded to the raw material precision. Totals are summed.

**Formula**

cost = round((raw - own) * pct / 100)

**Evidence** [bom.py L1309–1328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1309-L1328) `BOM.calculate_secondary_items_costs`

---

<a id="e-mfg-bom-plan-218"></a>

### E-MFG-BOM-PLAN-218 · Own cost of Valuation Rate and Manual rows

`calculation` · trigger `called-by:BOM.calculate_secondary_items_costs` · applies to BOM · confidence high

Valuation Rate rows take the valuation rate times stock quantity net of process loss, storing the loss; Manual rows keep their rounded cost. Company cost multiplies by the conversion rate. Percentage rows are skipped. The valuation lookup is requested with notices on, and its result has already been divided by the BOM conversion rate. Each Valuation Rate or Manual row is written to the database when saving.

**Formula**

cost = round(rate * (stock_qty - loss)); loss = min(round(stock_qty * pct / 100), stock_qty)

**Evidence** [bom.py L1330–1349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1330-L1349) `BOM._set_own_cost_secondary_items`; [bom.py L2675–2680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2675-L2680) `get_secondary_process_loss_qty`

**Tests cited** `TestBOM.test_valuation_rate_secondary_item_cost_net_of_process_loss`, `TestBOM.test_valuation_rate_secondary_item_loss_rounded_above_its_qty_is_capped`, `TestBOM.test_secondary_item_valuation_rate_method`, `TestBOM.test_valuation_rate_secondary_item_cost_uses_rounded_process_loss_qty`

---

<a id="e-mfg-bom-plan-219"></a>

### E-MFG-BOM-PLAN-219 · Valuation scope of secondary items

`data-model` · trigger `called-by:BOM._set_own_cost_secondary_items` · applies to BOM · confidence high

The rate is forced to valuation, restricted to the default target warehouse when set, ignoring the BOM costing basis. With no default target warehouse the valuation covers all warehouses of the company.

**Evidence** [bom.py L1351–1358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1351-L1358) `BOM._secondary_item_rate_args`

**Tests cited** `TestBOM.test_secondary_item_rate_scoped_to_target_warehouse`, `TestBOM.test_secondary_item_rate_scoped_to_target_warehouse`

---

<a id="e-mfg-bom-plan-220"></a>

### E-MFG-BOM-PLAN-220 · Costs of the exploded items table

`calculation` · trigger `called-by:BOM.calculate_cost` · applies to BOM · confidence high

Exploded rates are rebuilt from the components and sub BOMs; rows not found get 0. Amount is stock quantity times rate and only changed rows are saved.

**Evidence** [bom.py L1360–1372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1360-L1372) `BOM.calculate_exploded_cost`

---

<a id="e-mfg-bom-plan-221"></a>

### E-MFG-BOM-PLAN-221 · Rebuilding the exploded items

`automation` · trigger `called-by:BOM.validate` · applies to BOM · confidence high

Components and sub BOM materials are gathered and the exploded table rebuilt from them.

**Evidence** [bom.py L1374–1377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1374-L1377) `BOM.update_exploded_items`

---

<a id="e-mfg-bom-plan-222"></a>

### E-MFG-BOM-PLAN-222 · Direct components in the exploded list

`calculation` · trigger `called-by:BOM.update_exploded_items` · applies to BOM · confidence high

A component with a sub BOM contributes that BOM's exploded materials; otherwise it contributes itself with stock quantity and company rate per stock unit.

**Formula**

rate = base_rate / (conversion_factor or 1)

**Evidence** [bom.py L1379–1403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1379-L1403) `BOM.get_exploded_items`

**Tests cited** `TestBOM.test_exploded_items_use_the_current_stock_qty`

---

<a id="e-mfg-bom-plan-223"></a>

### E-MFG-BOM-PLAN-223 · Sub BOM materials in the exploded list

`calculation` · trigger `called-by:BOM.get_exploded_items` · applies to BOM · confidence high

Exploded rows of the submitted sub BOM are scaled by their stock quantity per good unit (phantom BOMs ignore loss) times the required quantity; a missing operation takes the parent's. A sub BOM that is not submitted contributes no rows. The rate is copied from the sub BOM exploded row, and the stored per unit quantity is not used, to avoid rounding loss.

**Formula**

qty = child stock_qty / good qty * required

**Evidence** [bom.py L1424–1472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1424-L1472) `BOM.get_child_exploded_items`; [bom.py L2688–2690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2688-L2690) `get_exploded_good_qty`

**Tests cited** `TestBOM.test_exploded_items_cover_sub_assembly_process_loss`, `TestBOM.test_exploded_items_ignore_phantom_process_loss`, `TestBOM.test_exploded_items_cover_sub_assembly_process_loss`, `TestBOM.test_exploded_items_ignore_phantom_process_loss`

---

<a id="e-mfg-bom-plan-224"></a>

### E-MFG-BOM-PLAN-224 · Merging exploded rows

`calculation` · trigger `called-by:BOM.get_exploded_items` · applies to BOM · confidence high

Rows are keyed by item and operation when an operation exists, else item. Duplicates add quantity and take the quantity weighted rate. All other attributes of the merged row are those of the first occurrence.

**Edge cases**

- Rows that sum to a zero stock quantity would make the weighted rate divide by zero.

**Formula**

rate = (q1*r1 + q2*r2) / (q1+q2)

**Evidence** [bom.py L1408–1410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1408-L1410) `BOM.get_key`; [bom.py L1412–1422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1412-L1422) `BOM.add_to_cur_exploded_items`

**Tests cited** `TestBOM.test_exploded_item_used_at_two_rates_merges_at_weighted_rate`, `TestBOM.test_exploded_item_used_at_two_rates_merges_at_weighted_rate`

---

<a id="e-mfg-bom-plan-225"></a>

### E-MFG-BOM-PLAN-225 · Writing the exploded table

`posting` · trigger `called-by:BOM.update_exploded_items` · applies to BOM · confidence high

The exploded items table is emptied and rebuilt. Rows are appended in the order of sorting the merge keys by their element at position 0. For a key with an operation that element is the whole item code; for a key without one, which is a plain item code string, it is only the first character, so such rows are ordered by first character and otherwise keep the order in which they were collected. Each row gets amount equal to stock quantity times rate, quantity consumed per unit equal to stock quantity divided by the BOM quantity (not the good quantity), and the BOM document status. When saving, the old database rows are deleted first and each new row is inserted directly.

**Evidence** [bom.py L1474–1490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1474-L1490) `BOM.add_exploded_items`

---

<a id="e-mfg-bom-plan-226"></a>

### E-MFG-BOM-PLAN-226 · Reactivating a submitted BOM needs usable sub-assembly BOMs

`validation` · trigger `on_update_after_submit` · applies to BOM · confidence high

When `is_active` of a BOM is changed to active, the system collects the distinct `bom_no` values of its component rows and operation rows. If any of those sub-assembly BOMs is inactive (`is_active` = 0) or not submitted (`docstatus` other than 1), the change is refused. Nothing is checked when the BOM is inactive, when `is_active` did not change, or when no row names a sub-assembly BOM.

**Conditions**

- `is_active` is set and has changed since the last save.

**Refused when**

- At least one sub-assembly BOM is inactive or not submitted: activation is refused and the message names this BOM and the unusable ones.

**Evidence** [bom.py L1492–1511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1492-L1511) `BOM.validate_child_boms_on_reactivation`; [bom.py L1513–1514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1513-L1514) `BOM.validate_bom_links`; [bom.py L537–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L537-L539) `BOM.on_update_after_submit`

**Tests cited** `TestBOM.test_bom_cannot_be_reactivated_with_an_inactive_sub_assembly_bom`

---

<a id="e-mfg-bom-plan-227"></a>

### E-MFG-BOM-PLAN-227 · Deactivating or cancelling a BOM that is in use

`validation` · trigger `on_cancel; on_update_after_submit` · applies to BOM · confidence high

When a BOM is inactive (cancelling first writes `is_active` = 0 and `is_default` = 0), the system refuses the operation if a row in BOM Item or BOM Operation with `docstatus` 1 names it as `bom_no` inside a BOM that is submitted and active. It also refuses if an active Subcontracting BOM uses it as `finished_good_bom`. An active BOM skips both checks. The checks run on every later save of an inactive submitted BOM, not only on the save that deactivates it.

**Conditions**

- `is_active` is not set.

**Refused when**

- An active submitted BOM uses this BOM in a component or operation row: deactivation or cancellation is refused because it is linked with other BOMs.
- An active Subcontracting BOM has this BOM as its finished good BOM: refused, with a link to that record.

**Evidence** [bom.py L1513–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1513-L1544) `BOM.validate_bom_links`; [bom.py L479–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L479-L484) `BOM.on_cancel`; [bom.py L537–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L537-L539) `BOM.on_update_after_submit`

**Tests cited** `TestBOM.test_bom_used_in_another_boms_operation_cannot_be_deactivated`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-228"></a>

### E-MFG-BOM-PLAN-228 · Material transfer basis of a BOM

`defaulting` · trigger `validate` · applies to BOM · confidence high

On validate, a BOM without operations (`with_operations` off) has `transfer_material_against` overwritten with Work Order. After that, a BOM that has already been saved once, has no `transfer_material_against` and does not track semi-finished goods (`track_semi_finished_goods`) is refused. A new unsaved BOM and a BOM tracking semi-finished goods may leave the field empty.

**Refused when**

- A previously saved BOM without semi-finished goods tracking has no transfer basis: the save is refused as a required value is missing.

**Evidence** [bom.py L1546–1553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1546-L1553) `BOM.validate_transfer_against`; [bom.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L303-L303) `BOM.validate`

**Tests cited** `TestBOM.test_valid_transfer_defaults`

---

<a id="e-mfg-bom-plan-229"></a>

### E-MFG-BOM-PLAN-229 · When routing operations are reapplied

`automation` · trigger `validate` · applies to BOM · confidence high

On validate, the routing is first checked (see [E-MFG-BOM-PLAN-231](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-231)). Then, if the BOM has a `routing` and `with_operations` is on, the operations are replaced from the routing (see [E-MFG-BOM-PLAN-174](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-174)) when the BOM has no operation rows, or when the routing differs from the last saved version while the operation values are equal to the saved ones (see [E-MFG-BOM-PLAN-230](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-230)). After replacing, the finished-good item of each operation is filled again. A BOM with no earlier saved version, or whose routing is unchanged, keeps the operations it already has.

**Evidence** [bom.py L1555–1559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1555-L1559) `BOM.set_routing_operations`; [bom.py L1561–1567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1561-L1567) `BOM.is_routing_changed_alone`; [bom.py L304–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L304-L304) `BOM.validate`

**Tests cited** `TestBOM.test_routing_change_replaces_operations`

---

<a id="e-mfg-bom-plan-230"></a>

### E-MFG-BOM-PLAN-230 · Comparing operations for user edits

`data-model` · trigger `called-by:BOM.is_routing_changed_alone` · applies to BOM · confidence high

Operation rows are compared on row name and routing fields except operating cost, with numbers rounded to field precision and other values cast to their type.

**Evidence** [bom.py L1569–1573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1569-L1573) `BOM.get_operation_values`; [bom.py L1575–1585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1575-L1585) `BOM.get_typed_value`

---

<a id="e-mfg-bom-plan-231"></a>

### E-MFG-BOM-PLAN-231 · Disabled routing is refused

`validation` · trigger `validate` · applies to BOM · confidence high

When the routing of a BOM is set for the first time or changed, a routing flagged `disabled` is refused. An unchanged routing is not rechecked, even if it has since been disabled.

**Refused when**

- The routing is disabled

**Evidence** [bom.py L1587–1592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1587-L1592) `BOM.validate_routing`

---

<a id="e-mfg-bom-plan-232"></a>

### E-MFG-BOM-PLAN-232 · Operation row requirements of a BOM

`validation` · trigger `validate` · applies to BOM · confidence high

On validate, when `with_operations` is on, each operation row is processed in order. An empty `description` is copied from the Operation, and a `batch_size` that is empty, zero or negative becomes 1. The row is then refused if it has neither `workstation` nor `workstation_type`, or if `time_in_mins` is empty, zero or negative. Separately, a BOM with operations on and no operation rows is refused only when `docstatus` is 1, so a draft may be saved without operations. Nothing is checked or defaulted when `with_operations` is off.

**Conditions**

- `with_operations` is set.

**Refused when**

- `docstatus` is 1, operations are on and there are no operation rows: operations cannot be left blank.
- An operation row has neither a workstation nor a workstation type: the row number and operation are reported.
- An operation row has no time or a time not greater than 0: the row number and operation are reported.

**Evidence** [bom.py L1594–1616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1594-L1616) `BOM.validate_operations`; [bom.py L305–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L305-L305) `BOM.validate`

**Tests cited** `TestBOM.test_bom_no_operation_time_validation`

---

<a id="e-mfg-bom-plan-233"></a>

### E-MFG-BOM-PLAN-233 · Process loss quantities of a BOM

`calculation` · trigger `validate` · applies to BOM · confidence high

On validate, `process_loss_qty` of the BOM is overwritten with `quantity` times `process_loss_percentage` divided by 100, rounded to the precision of `process_loss_qty`; missing values count as 0, so clearing the percentage clears the quantity. Each row of `secondary_items` likewise has its `process_loss_qty` overwritten by the capped calculation of [E-MFG-BOM-PLAN-285](/kb/rules/e-mfg-bom-plan-3/#e-mfg-bom-plan-285).

**Edge cases**

- The browser form also fills the BOM loss quantity (unrounded, 0 when the percentage is empty) as soon as the percentage is edited; the server value replaces it on validate.

**Formula**

loss = round(quantity * pct / 100)

**Evidence** [bom.py L1622–1628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1622-L1628) `BOM.set_process_loss_qty`; [bom.py L310–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L310-L310) `BOM.validate`; [bom.js L730–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L730-L736) `<module>`

**Tests cited** `TestBOM.test_bom_with_process_loss_item`, `TestBOM.test_clearing_process_loss_percentage_clears_process_loss_qty`

---

<a id="e-mfg-bom-plan-234"></a>

### E-MFG-BOM-PLAN-234 · Process loss limits

`validation` · trigger `validate` · applies to BOM · confidence high

On validate, the process loss of the finished item (its `uom`, `process_loss_percentage` and `process_loss_qty`) is checked, then that of each secondary item row (its `stock_uom`, `process_loss_per` and `process_loss_qty`). A percentage greater than 100 is refused (exactly 100 is allowed). If the unit of measure has `must_be_whole_number` set and the loss quantity is non-zero and has a fractional part, it is refused. A zero or empty percentage or quantity skips the respective check, and this check does not refuse a negative percentage.

**Refused when**

- A loss percentage of the finished item or of a secondary item is greater than 100.
- A non-zero fractional loss quantity for a unit of measure that requires whole numbers: the item and unit are named.

**Evidence** [bom.py L1630–1633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1630-L1633) `BOM.validate_uoms`; [bom.py L1635–1643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1635-L1643) `BOM.validate_uom`; [bom.py L311–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L311-L311) `BOM.validate`

---

<a id="e-mfg-bom-plan-235"></a>

### E-MFG-BOM-PLAN-235 · When a scrap warehouse is reported as mandatory for a BOM

`data-model` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.check_if_scrap_warehouse_mandatory` · applies to BOM, Work Order · confidence high

A BOM counts as having scrap items when any row of `secondary_items` has `secondary_item_type` equal to Scrap or `valuation_type` equal to Valuation Rate. The Work Order service returns `set_scrap_wh_mandatory` as true for such a BOM and false when no `bom_no` is given or no row matches.

**Evidence** [bom.py L1645–1649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1645-L1649) `BOM.has_scrap_items`; [work_order.py L3709–3718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3709-L3718) `check_if_scrap_warehouse_mandatory`

---

<a id="e-mfg-bom-plan-236"></a>

### E-MFG-BOM-PLAN-236 · Rate by costing basis

`calculation` · trigger `called-by:BOM.get_rm_rate; called-by:MaterialCost.get_rate` · applies to BOM · confidence high

The material rate lookup follows `rm_cost_as_per` of the calling document. For Valuation Rate it takes the valuation rate (see [E-MFG-BOM-PLAN-239](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-239) and [E-MFG-BOM-PLAN-240](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-240)) times `conversion_factor` (1 when empty). For Last Purchase Rate it takes the `last_purchase_rate` passed in, or when that is empty or zero the one on the Item, times `conversion_factor` (1 when empty). For Price List see [E-MFG-BOM-PLAN-237](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-237); no conversion factor is applied to it in this function. The result is returned as a number (0 when empty) without rounding.

**Formula**

rate = base rate * (conversion_factor or 1)

**Evidence** [bom.py L1652–1659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1652-L1659) `get_bom_item_rate`; [bom.py L1685–1685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1685-L1685) `get_bom_item_rate`

**Tests cited** `TestBOM.test_bom_pricing_based_on_lpp`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-237"></a>

### E-MFG-BOM-PLAN-237 · Price list rate lookup

`calculation` · trigger `called-by:get_bom_item_rate` · applies to BOM · confidence high

For the Price List basis a `buying_price_list` is required. The price is looked up as a buying transaction dated today, for the given quantity (1 if empty) and unit (`uom`, else the stock unit), with both exchange rates passed as 1, so the raw list price is returned and the caller applies any exchange rate. The item's own price is used, else that of its template. Candidate Item Price rows are those of the price list with no batch and no customer or supplier, valid on the date, for the requested unit or no unit, the latest `valid_from` first; a row with a packing unit fits only a quantity that is a multiple of it. If the item has no row for that unit, the stock-unit price is used and multiplied by the conversion factor unless the Price List is flagged `price_not_uom_dependent`. No price gives 0. A found price of 0 is replaced by the last purchase price unless Buying Settings `disable_last_purchase_rate` is on.

**Conditions**

- The costing basis is Price List.

**Steps**

1. Refuse if no buying price list is set.
2. Find the price for the item, else for the template item.
3. Fall back to the stock-unit price and convert it.
4. If a price was found but is 0, take the latest submitted purchase (order, receipt or invoice) price.

**Settings**

- Buying Settings `disable_last_purchase_rate`: when on, a zero list price stays 0.
- Price List `price_not_uom_dependent`: when on, a stock-unit price is not multiplied by the conversion factor.

**Refused when**

- Costing by Price List with no buying price list selected: the user is asked to select one.

**Edge cases**

- When the list has rows for the item but none fits the packing unit, the rate is 0 rather than falling back to another unit.
- The last purchase fallback takes the newest of the latest submitted non-free, non-internal Purchase Order, Receipt and Invoice lines (returns excluded for receipts and invoices), scaled from that line's unit to the requested one; on equal dates the order wins over the receipt and the receipt over the invoice.

**Evidence** [bom.py L1660–1685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1660-L1685) `get_bom_item_rate`; [get_item_details.py L1312–1344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1312-L1344) `get_price_list_rate`; [get_item_details.py L1347–1352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1347-L1352) `get_item_or_template_rate`; [get_item_details.py L1611–1658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1611-L1658) `get_price_list_rate_for`; [get_item_details.py L1691–1699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1691-L1699) `get_prices_fitting_packing_unit`; [get_item_details.py L1542–1570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1542-L1570) `_get_item_price_query`; [get_item_details.py L1575–1585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1575-L1585) `_order_item_prices`; [get_item_details.py L2098–2101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2098-L2101) `get_price_list_currency_and_exchange_rate`; [item.py L1592–1626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1592-L1626) `get_last_purchase_details`; [item.py L1646–1666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1646-L1666) `get_purchase_voucher_details`

**Tests cited** `TestBOM.test_price_list_rate_valid_today`

---

<a id="e-mfg-bom-plan-238"></a>

### E-MFG-BOM-PLAN-238 · Secondary item valuation rate service

`permission` · trigger `api:erpnext.manufacturing.doctype.bom.bom.get_secondary_item_valuation_rate` · applies to BOM · confidence high

With read permission on BOM, returns the company currency valuation rate of an item, scoped to a warehouse when given.

**Evidence** [bom.py L1688–1694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1688-L1694) `get_secondary_item_valuation_rate`

---

<a id="e-mfg-bom-plan-239"></a>

### E-MFG-BOM-PLAN-239 · Valuation rate from bins

`calculation` · trigger `called-by:get_bom_item_rate; called-by:BOM.get_rm_rate; called-by:get_secondary_item_valuation_rate` · applies to BOM · confidence high

The valuation rate is in company currency. It first uses the stock balances (Bin) of the item in all warehouses of the company: total `stock_value` divided by total `actual_qty`, taken as 0 when the division yields nothing. The balances are restricted to `source_warehouse`, or to `warehouse` instead when `set_rate_based_on_warehouse` is on and a `warehouse` is given. With no matching balance record the result is empty and the fallbacks of [E-MFG-BOM-PLAN-240](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-240) apply.

**Formula**

rate = sum(stock_value) / sum(actual_qty)

**Evidence** [bom.py L1705–1742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1705-L1742) `get_valuation_rate`

**Tests cited** `TestBOM.test_valuation_rate_ignores_stock_of_other_company`, `TestBOM.test_rm_rate_scoped_to_source_warehouse`

---

<a id="e-mfg-bom-plan-240"></a>

### E-MFG-BOM-PLAN-240 · Valuation rate fallbacks

`calculation` · trigger `called-by:get_bom_item_rate; called-by:BOM.get_rm_rate; called-by:get_secondary_item_valuation_rate` · applies to BOM · confidence high

If the rate from stock balances is empty, zero or negative, the `valuation_rate` of the latest stock ledger entry of the item in the company is used, considering only entries with a positive rate that are not cancelled, ordered by posting date-time and then creation, newest first. This lookup is not restricted to any warehouse; with no such entry the rate becomes 0. If the rate is then still 0, the `valuation_rate` of the Item master is used. The final value is returned as a number, 0 when empty.

**Evidence** [bom.py L1744–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1744-L1766) `get_valuation_rate`

**Tests cited** `TestBOM.test_valuation_rate_from_source_warehouse_without_bin`

---
