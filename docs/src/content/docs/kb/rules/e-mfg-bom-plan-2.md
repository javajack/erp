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

**Evidence** [bom_creator.js L118–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L118-L148) `<module>`; [bom_creator.js L326–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_creator.js#L326-L333) `<module>`

---

<a id="e-mfg-bom-plan-123"></a>

### E-MFG-BOM-PLAN-123 · Mapping unmapped design parts to items

`automation` · trigger `client` · applies to BOM Creator, Item · confidence high

Parts without an item and not excluded are grouped by part number or name. The dialog shows each with the server suggestion and score, preselected when the suggestion says so; a manual choice shows Manual. Selected parts with an item are written to all their rows and saved. Only enabled non template items can be chosen.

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

Current and new BOM pickers exclude each other. Saving is disabled and Replace is enabled only once both are chosen.

**Evidence** [bom_update_tool.js L5–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.js#L5-L44) `<module>`

---

<a id="e-mfg-bom-plan-128"></a>

### E-MFG-BOM-PLAN-128 · BOM Update Tool actions

`automation` · trigger `client` · applies to BOM Update Tool, BOM Update Log · confidence high

Replace queues replacement of the current BOM by the new one, and the cost button queues a cost update of all BOMs. A queued job is announced with a link to its log.

**Evidence** [bom_update_tool.js L46–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_tool/bom_update_tool.js#L46-L87) `<module>`

---

<a id="e-mfg-bom-plan-129"></a>

### E-MFG-BOM-PLAN-129 · BOM Update Log list

`report` · trigger `client` · applies to BOM Update Log · confidence high

The list colours Queued, In Progress, Completed and Failed. Users who may write Log Settings are told automatic deletion applies only to Update Cost logs.

**Evidence** [bom_update_log_list.js L1–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log_list.js#L1-L27) `<module>`

---

<a id="e-mfg-bom-plan-130"></a>

### E-MFG-BOM-PLAN-130 · MPS form pickers and locked tables

`defaulting` · trigger `client` · applies to Master Production Schedule · confidence high

Rows cannot be added by hand to items, material requests or sales orders, and rows cannot be duplicated. The parent warehouse must be a group of the company, the forecast of the company, and row BOMs of the row item.

**Evidence** [master_production_schedule.js L5–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.js#L5-L14) `<module>`; [master_production_schedule.js L32–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.js#L32-L57) `<module>`

---

<a id="e-mfg-bom-plan-131"></a>

### E-MFG-BOM-PLAN-131 · Order release indicator on schedule rows

`report` · trigger `client` · applies to Master Production Schedule · confidence high

A row is orange when its release date is before today, blue when after today and green otherwise.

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

CSV headings recognised are level, item number, part number, part name, description, and quantity or qty.

**Evidence** [bom_csv_file.py L9–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_csv_file.py#L9-L17) `<module>`

---

<a id="e-mfg-bom-plan-139"></a>

### E-MFG-BOM-PLAN-139 · Header fields copied to generated BOMs

`data-model` · trigger `called-by:bom_plan` · applies to BOM Creator, BOM · confidence high

Generated BOMs take company, costing basis, project, currency, conversion rate and buying price list from the creator.

**Evidence** [bom_plan.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/bom_plan.py#L8-L8) `<module>`

---

<a id="e-mfg-bom-plan-140"></a>

### E-MFG-BOM-PLAN-140 · Item matching score thresholds

`data-model` · trigger `called-by:item_matcher` · applies to BOM Creator, Item · confidence high

Item matching uses a high score of 90, a minimum score of 70, a candidate score of 50 and at most 5 candidates.

**Evidence** [item_matcher.py L12–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/item_matcher.py#L12-L15) `<module>`

---

<a id="e-mfg-bom-plan-141"></a>

### E-MFG-BOM-PLAN-141 · STEP file part limit

`validation` · trigger `called-by:read_step_file` · applies to BOM Creator · confidence medium

The STEP reader works with a limit of 5000 parts on product, formation, definition and assembly usage records.

**Open questions**

- The refusal for exceeding the limit belongs to the reader function.

**Evidence** [step_file.py L10–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_creator/step_file.py#L10-L18) `<module>`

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

**Evidence** [bom.py L38–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L38-L50) `BOMTree.__init__`

---

<a id="e-mfg-bom-plan-145"></a>

### E-MFG-BOM-PLAN-145 · Quantities through the BOM tree

`calculation` · trigger `called-by:BOMTree.__init__` · applies to BOM · confidence high

Each component's per unit quantity is its stock quantity divided by the parent BOM's good quantity, and its exploded quantity multiplies the parent's exploded quantity. The root divides by its BOM quantity, sub assemblies by their exploded good quantity. Rows with a sub BOM are expanded recursively.

**Formula**

qty = stock_qty / good_qty; exploded_qty = parent exploded_qty * qty

**Evidence** [bom.py L52–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L52-L68) `BOMTree.__create_tree`

**Tests cited** `TestBOM.test_bom_tree_representation`

---

<a id="e-mfg-bom-plan-146"></a>

### E-MFG-BOM-PLAN-146 · Level order listing of a BOM tree

`data-model` · trigger `called-by:WorkOrder.set_work_order_operations` · applies to BOM · confidence high

All descendants, excluding the root, are returned breadth first, keeping the row order of each node.

**Evidence** [bom.py L83–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L83-L94) `BOMTree.level_order_traversal`; [bom.py L1618–1620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1618-L1620) `BOM.get_tree_representation`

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

A BOM is named from its document type, item and a three digit index. Existing BOMs that are not amendments are searched to pick the next index, starting at 1. A name longer than 140 characters has the item code cut to fit, dropping a trailing partial word.

**Evidence** [bom.py L188–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L188-L211) `BOM.autoname`; [bom.py L224–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L224-L229) `BOM.get_index_for_bom`

**Tests cited** `TestBOM.test_bom_name_length`, `TestBOM.test_version_index`

---

<a id="e-mfg-bom-plan-149"></a>

### E-MFG-BOM-PLAN-149 · BOM name collision retry

`naming` · trigger `api:BOM.autoname` · applies to BOM · confidence high

If the built name already exists, the index is recomputed from all non amendment BOMs whose name begins with the document type and item, and the name is rebuilt with it, without repeating the length truncation.

**Edge cases**

- A truncated long name that collides is replaced by the untruncated form.

**Evidence** [bom.py L213–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L213-L222) `BOM.autoname`

---

<a id="e-mfg-bom-plan-150"></a>

### E-MFG-BOM-PLAN-150 · Next version index from existing names

`calculation` · trigger `called-by:BOM.get_index_for_bom` · applies to BOM · confidence high

Names are split at slashes and hyphens; only those with more than one part and a non empty last part count. The next index is the highest numeric last part plus 1, and names that do not fit are ignored.

**Evidence** [bom.py L260–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L260-L277) `BOM.get_next_version_index`

**Tests cited** `TestBOM.test_version_index`, `TestBOM.test_bom_versioning`

---

<a id="e-mfg-bom-plan-151"></a>

### E-MFG-BOM-PLAN-151 · Data sent to the BOM form

`data-model` · trigger `api:BOM.onload` · applies to BOM · confidence high

When a BOM is opened, the form receives the Work Order multi level default (from a property override, else 1) and the list of its operations that create job cards by batch size.

**Evidence** [bom.py L231–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L231-L245) `BOM.onload`; [bom.py L247–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L247-L257) `BOM.set_onload_for_multi_level_bom`

---

<a id="e-mfg-bom-plan-152"></a>

### E-MFG-BOM-PLAN-152 · Missing conversion factors before validation

`defaulting` · trigger `before_validate` · applies to BOM · confidence high

A component row with a unit but no conversion factor gets the item's factor for that unit.

**Evidence** [bom.py L279–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L279-L282) `BOM.before_validate`

---

<a id="e-mfg-bom-plan-153"></a>

### E-MFG-BOM-PLAN-153 · BOM validation order

`automation` · trigger `validate` · applies to BOM · confidence high

Validation first sets the web route from the name and refuses a missing company. It then checks operations setting, clears operations and inspection data, validates item and currencies, fills operation outputs and materials, sets exchange rates and row details, validates materials, routing and operations, computes quantities and costs, and finally checks semi finished goods, secondary items and cost allocation.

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

**Evidence** [bom.py L284–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L284-L316) `BOM.validate`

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

If no operation is ticked as final, the only operation producing the BOM item is ticked; if none produces it and the last operation has no output, the last is ticked. With several producers nothing is ticked.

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

**Tests cited** `TestBOM.test_make_in_stages_lists_every_step_problem_together`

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

**Tests cited** `TestBOM.test_duplicate_secondary_item_not_allowed`, `TestBOM.test_fg_item_not_allowed_in_secondary_items`

---

<a id="e-mfg-bom-plan-161"></a>

### E-MFG-BOM-PLAN-161 · Component stock unit follows the item

`defaulting` · trigger `validate` · applies to BOM · confidence high

Each component row whose stock unit differs from its item's current stock unit is corrected.

**Evidence** [bom.py L434–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L434-L449) `BOM.set_default_uom`

**Tests cited** `TestBOM.test_bom_raw_materials_stock_uom`

---

<a id="e-mfg-bom-plan-162"></a>

### E-MFG-BOM-PLAN-162 · Website listing context

`report` · trigger `api:BOM.get_context` · applies to BOM · confidence high

The public BOM web page receives a single breadcrumb parent that points to the list of all BOMs (route name `boms`).

**Evidence** [bom.py L451–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L451-L452) `BOM.get_context`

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

Cancellation marks the BOM inactive and not default, refuses if it is used elsewhere, reassigns the default BOM and updates the originating BOM Creator.

**Evidence** [bom.py L479–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L479-L486) `BOM.on_cancel`

**Tests cited** `TestBOM.test_cancelling_the_default_bom_promotes_another_active_bom`

---

<a id="e-mfg-bom-plan-167"></a>

### E-MFG-BOM-PLAN-167 · Feeding BOM status back to the BOM Creator

`integration` · trigger `on_submit` · applies to BOM · confidence high

For a BOM made by a BOM Creator, its source row is marked created when submitted and not otherwise, without changing the modified time, and the creator recomputes and saves its status.

**Evidence** [bom.py L488–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L488-L502) `BOM.update_bom_creator_status`

---

<a id="e-mfg-bom-plan-168"></a>

### E-MFG-BOM-PLAN-168 · Cost allocation between finished good and secondary items

`calculation` · trigger `called-by:BOM.calculate_cost` · applies to BOM · confidence high

Valuation Rate and Manual rows get a zero allocation and their cost counts as own cost. The finished good's percentage is 100 less the sum of row percentages, rounded, and its amount is that share of raw material cost less own costs.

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

The finished good percentage plus all secondary row percentages, rounded to the field precision, must equal 100.

**Refused when**

- The total is not 100

**Evidence** [bom.py L529–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L529-L535) `BOM.validate_total_cost_allocation`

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

The item data used by the BOM is the full item record; an empty result is refused as a missing item.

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

`automation` · trigger `called-by:BOM.set_routing_operations` · applies to BOM · confidence high

When a routing is set, operations are replaced by its rows ordered by sequence and position, carrying sequence, operation, workstation and type, description, time, batch size, operating cost, position, hour rate and costing flags. Each hour rate is divided by the BOM conversion rate and rounded.

**Formula**

hour_rate = round(routing rate / conversion_rate)

**Evidence** [bom.py L556–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L556-L566) `BOM.set_operations_from_routing`; [bom.py L569–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L569-L583) `BOM._get_routing_fields`

**Tests cited** `TestBOM.test_routing_change_replaces_operations`

---

<a id="e-mfg-bom-plan-175"></a>

### E-MFG-BOM-PLAN-175 · Refreshing component details on save

`defaulting` · trigger `validate` · applies to BOM · confidence high

For each component the sub BOM currency is checked, the sub BOM cleared if the row is not to be exploded, and details fetched with rate. Only empty row fields are filled, the source warehouse defaulting to the BOM's.

**Evidence** [bom.py L585–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L585-L613) `BOM.set_bom_material_details`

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

The result has name, description, image, units (factor 1 if missing), sub BOM, phantom flag from the sub BOM, rate (0 unless requested), base rate as rate times conversion rate, quantities defaulting to each other then 1, and supplier flag. Phantom rows are forced to explode, and rows marked not to explode drop the sub BOM.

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

`calculation` · trigger `called-by:BOM.calculate_rm_cost` · applies to BOM · confidence high

A missing costing basis becomes Valuation Rate. A forced valuation request uses the bin average. Otherwise customer provided and supplier sourced items cost 0; a sub BOM's unit cost times conversion factor is used when the BOM takes sub assembly rates or the row is phantom; else the basis rate applies, times the price list exchange rate for price lists. The result is divided by the BOM conversion rate.

**Formula**

rate = source rate / (conversion_rate or 1)

**Evidence** [bom.py L688–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L688-L712) `BOM.get_rm_rate`; [bom.py L726–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L726-L726) `BOM.get_rm_rate`

**Tests cited** `TestBOM.test_subcontractor_sourced_item`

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

Cancelled BOMs are skipped. Submitted ones may change after submission. Exchange rates and costs are recalculated, saved when asked, and if either total changed parents are updated. A notice says whether costs changed unless called from a child.

**Evidence** [bom.py L747–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L747-L771) `BOM._update_cost`

**Tests cited** `TestBOM.test_parent_bom_follows_child_base_total_cost`, `TestBOM.test_bom_cost_update_flag`

---

<a id="e-mfg-bom-plan-184"></a>

### E-MFG-BOM-PLAN-184 · Parent BOMs are recosted

`automation` · trigger `called-by:BOM._update_cost` · applies to BOM · confidence high

Every submitted BOM holding this one as a sub BOM is recosted as a child, which in turn can recost its own parents.

**Evidence** [bom.py L773–785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L773-L785) `BOM.update_parent_boms`

---

<a id="e-mfg-bom-plan-185"></a>

### E-MFG-BOM-PLAN-185 · Writing sub assembly unit cost to parent rows

`posting` · trigger `called-by:none found` · applies to BOM · confidence medium

If the BOM has a total cost, unit cost is total cost over good quantity, written as rate and amount (stock quantity times cost) on non cancelled BOM rows using it.

**Open questions**

- No Python caller was found.

**Formula**

rate = total_cost / good qty; amount = stock_qty * rate

**Evidence** [bom.py L787–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L787-L799) `BOM.update_parent_cost`

---

<a id="e-mfg-bom-plan-186"></a>

### E-MFG-BOM-PLAN-186 · Unit cost of a sub assembly BOM

`calculation` · trigger `called-by:BOM.get_rm_rate` · applies to BOM · confidence high

It is the active BOM's company currency total cost divided by its good quantity, 0 if no active BOM.

**Evidence** [bom.py L801–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L801-L808) `BOM.get_bom_unitcost`; [bom.py L2683–2685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2683-L2685) `get_good_qty`

**Tests cited** `TestBOM.test_sub_assembly_cost_is_per_good_unit_after_process_loss`

---

<a id="e-mfg-bom-plan-187"></a>

### E-MFG-BOM-PLAN-187 · Default BOM of an item

`state` · trigger `on_submit` · applies to BOM · confidence high

A default active BOM unsets other defaults of the item and is written to the item. Otherwise, if the item has no submitted default and this one is active, it becomes default. Else it is unset as default.

**Evidence** [bom.py L810–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L810-L829) `BOM.manage_default_bom`

**Tests cited** `TestBOM.test_default_bom`, `TestBOM.test_set_default_bom_for_item_having_single_bom`

---

<a id="e-mfg-bom-plan-188"></a>

### E-MFG-BOM-PLAN-188 · Replacing a lost default BOM

`state` · trigger `called-by:BOM.manage_default_bom` · applies to BOM · confidence high

Unsetting a BOM that the item names as default promotes the newest other active submitted BOM, or leaves the item without one.

**Evidence** [bom.py L831–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L831-L845) `BOM._unset_default_bom`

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

The finished item must exist, and its description, stock unit and name are copied to the BOM. The quantity must be non zero.

**Refused when**

- The item is missing
- The quantity is zero

**Evidence** [bom.py L877–889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L877-L889) `BOM.validate_main_item`

---

<a id="e-mfg-bom-plan-192"></a>

### E-MFG-BOM-PLAN-192 · Price list currency check

`validation` · trigger `validate` · applies to BOM · confidence high

With the Price List basis, the price list currency must be the BOM currency or the company currency.

**Refused when**

- Price list currency matches neither

**Evidence** [bom.py L891–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L891-L899) `BOM.validate_currency`; [bom.py L1405–1406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1405-L1406) `BOM.company_currency`

---

<a id="e-mfg-bom-plan-193"></a>

### E-MFG-BOM-PLAN-193 · Stock quantities of components and secondary items

`calculation` · trigger `validate` · applies to BOM · confidence high

A missing or stale conversion factor is refetched. With unit and quantity, stock quantity is factor times quantity; without unit, unit and quantity are taken from the stock values.

**Formula**

stock_qty = conversion_factor * qty

**Evidence** [bom.py L901–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L901-L909) `BOM.update_stock_qty`

**Tests cited** `TestBOM.test_conversion_factor_follows_changed_uom`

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

Component quantity in its unit and stock quantity in the stock unit must be whole where the unit requires it.

**Evidence** [bom.py L921–925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L921-L925) `BOM.validate_uom_is_interger`

---

<a id="e-mfg-bom-plan-196"></a>

### E-MFG-BOM-PLAN-196 · BOM exchange rate

`defaulting` · trigger `validate` · applies to BOM · confidence high

In company currency the rate is 1. Otherwise a rate of 1, zero or less, or stale after a currency change is replaced by the buying exchange rate.

**Evidence** [bom.py L927–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L927-L933) `BOM.set_conversion_rate`; [bom.py L935–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L935-L944) `BOM.has_stale_conversion_rate`

**Tests cited** `TestBOM.test_currency_change_fetches_conversion_rate`

---

<a id="e-mfg-bom-plan-197"></a>

### E-MFG-BOM-PLAN-197 · Price list exchange rate

`defaulting` · trigger `validate` · applies to BOM · confidence high

For valuation or last purchase bases it is 1. Otherwise the price list currency is read; a company currency list uses 1, a BOM currency list uses the BOM rate, and another currency uses the buying exchange rate, keeping the old value if none. Without a currency nothing changes.

**Evidence** [bom.py L946–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L946-L967) `BOM.set_plc_conversion_rate`

**Tests cited** `TestBOM.test_price_list_currency_and_rate_are_set_on_the_server`, `TestBOM.test_price_list_in_bom_currency_uses_bom_conversion_rate`

---

<a id="e-mfg-bom-plan-198"></a>

### E-MFG-BOM-PLAN-198 · Component material checks

`validation` · trigger `validate` · applies to BOM · confidence high

At least one component is required. A sub BOM must produce the row item or its template. Every quantity must be greater than zero.

**Refused when**

- No components
- A quantity is zero or less

**Evidence** [bom.py L969–983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L969-L983) `BOM.validate_materials`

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

Over this BOM and all sub BOMs reachable from it, no row may use this BOM as a sub BOM, or use this BOM's item with a sub BOM. The finished item may reappear as a plain raw material.

**Evidence** [bom.py L1023–1039](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1023-L1039) `BOM.check_recursion`

**Tests cited** `TestBOM.test_bom_recursion_1st_level`, `TestBOM.test_bom_recursion_transitive`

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

With tracking, each operation with a sub BOM and output loads that BOM's materials for the output quantity, replacing existing step materials only when the sub BOM was changed.

**Evidence** [bom.py L1041–1053](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1041-L1053) `BOM.set_materials_based_on_operation_bom`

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

Each given row is filled with item data and linked to the step. An existing row for the same item and step only gets the new quantity; otherwise a new row set not to explode is appended, flagged sub assembly if some operation produces it. The BOM is then saved.

**Evidence** [bom.py L1069–1092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1069-L1092) `BOM.add_raw_materials`; [bom.py L1104–1107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1104-L1107) `BOM.get_item_data`

**Tests cited** `TestBOM.test_add_raw_materials_when_item_is_used_by_another_operation`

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

`calculation` · trigger `called-by:BOM.add_materials_from_bom` · applies to BOM · confidence high

Unexploded sub BOM items for the quantity (default 1) are added in stock unit with factor 1, set not to explode, linked to the step and flagged if sub assemblies.

**Evidence** [bom.py L1127–1144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1127-L1144) `BOM.add_materials_from_bom`

**Tests cited** `TestBOM.test_materials_imported_for_a_step_bom_are_in_stock_uom`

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

Operation, raw material and secondary costs and allocation are computed, and exploded costs too when saving. Total is operating plus raw material less secondary cost; the company total is rounded. A changed total marks the cost updated.

**Formula**

total = operating + raw material - secondary

**Evidence** [bom.py L1173–1192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1173-L1192) `BOM.calculate_cost`

**Tests cited** `TestBOM.test_bom_cost`, `TestBOM.test_base_costs_are_rounded_for_foreign_currency_bom`

---

<a id="e-mfg-bom-plan-210"></a>

### E-MFG-BOM-PLAN-210 · Operating cost of a BOM with operations

`calculation` · trigger `called-by:BOM.calculate_cost` · applies to BOM · confidence high

Rows with a workstation or type refresh rate and time first. Batch costed rows count unit cost times BOM quantity, others their own cost. Totals are summed and the company total rounded.

**Evidence** [bom.py L1194–1210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1194-L1210) `BOM.calculate_op_cost`; [bom.py L1219–1219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1219-L1219) `BOM.calculate_op_cost`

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

### E-MFG-BOM-PLAN-212 · Which operations are costed per batch

`calculation` · trigger `called-by:BOM.calculate_op_cost` · applies to BOM · confidence high

Fixed time rows never are; otherwise rows costed by BOM quantity or whose operation creates job cards by batch size are.

**Evidence** [bom.py L1697–1702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1697-L1702) `is_costed_per_batch`

**Tests cited** `TestBOM.test_fixed_time_operation_is_not_costed_per_batch`, `TestBOM.test_operation_no_longer_batch_based_is_not_costed_per_batch`

---

<a id="e-mfg-bom-plan-213"></a>

### E-MFG-BOM-PLAN-213 · Operation hour rate

`calculation` · trigger `called-by:BOM.calculate_op_cost` · applies to BOM · confidence high

A stale rate is reset first. A missing rate, or a requested refresh, takes the workstation's or workstation type's rate (if non zero) divided by the conversion rate. The company rate is the rate times the conversion rate, rounded.

**Evidence** [bom.py L1221–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1221-L1238) `BOM.update_rate_and_time`

---

<a id="e-mfg-bom-plan-214"></a>

### E-MFG-BOM-PLAN-214 · Operation row costs

`calculation` · trigger `called-by:BOM.calculate_op_cost` · applies to BOM · confidence high

With a time, operating cost is hour rate times minutes over 60.0, company cost is rounded, and unit costs divide by batch size (1.0 if none). The row is saved only when refreshing rates with saving.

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

Stock and phantom rows get a fresh rate without notices. Company rate, amount (from rounded rate and quantity), company amount and consumption per unit are computed. Changed rows are saved when asked, and totals summed with the company total rounded.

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

Valuation Rate rows take the valuation rate times stock quantity net of process loss, storing the loss; Manual rows keep their rounded cost. Company cost multiplies by the conversion rate. Percentage rows are skipped.

**Formula**

cost = round(rate * (stock_qty - loss)); loss = min(round(stock_qty * pct / 100), stock_qty)

**Evidence** [bom.py L1330–1349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1330-L1349) `BOM._set_own_cost_secondary_items`; [bom.py L2675–2680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2675-L2680) `get_secondary_process_loss_qty`

**Tests cited** `TestBOM.test_valuation_rate_secondary_item_cost_net_of_process_loss`, `TestBOM.test_valuation_rate_secondary_item_loss_rounded_above_its_qty_is_capped`

---

<a id="e-mfg-bom-plan-219"></a>

### E-MFG-BOM-PLAN-219 · Valuation scope of secondary items

`data-model` · trigger `called-by:BOM._set_own_cost_secondary_items` · applies to BOM · confidence high

The rate is forced to valuation, restricted to the default target warehouse when set, ignoring the BOM costing basis.

**Evidence** [bom.py L1351–1358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1351-L1358) `BOM._secondary_item_rate_args`

**Tests cited** `TestBOM.test_secondary_item_rate_scoped_to_target_warehouse`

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

---

<a id="e-mfg-bom-plan-223"></a>

### E-MFG-BOM-PLAN-223 · Sub BOM materials in the exploded list

`calculation` · trigger `called-by:BOM.get_exploded_items` · applies to BOM · confidence high

Exploded rows of the submitted sub BOM are scaled by their stock quantity per good unit (phantom BOMs ignore loss) times the required quantity; a missing operation takes the parent's.

**Formula**

qty = child stock_qty / good qty * required

**Evidence** [bom.py L1424–1472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1424-L1472) `BOM.get_child_exploded_items`; [bom.py L2688–2690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2688-L2690) `get_exploded_good_qty`

**Tests cited** `TestBOM.test_exploded_items_cover_sub_assembly_process_loss`, `TestBOM.test_exploded_items_ignore_phantom_process_loss`

---

<a id="e-mfg-bom-plan-224"></a>

### E-MFG-BOM-PLAN-224 · Merging exploded rows

`calculation` · trigger `called-by:BOM.get_exploded_items` · applies to BOM · confidence high

Rows are keyed by item and operation when an operation exists, else item. Duplicates add quantity and take the quantity weighted rate.

**Formula**

rate = (q1*r1 + q2*r2) / (q1+q2)

**Evidence** [bom.py L1408–1410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1408-L1410) `BOM.get_key`; [bom.py L1412–1422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1412-L1422) `BOM.add_to_cur_exploded_items`

**Tests cited** `TestBOM.test_exploded_item_used_at_two_rates_merges_at_weighted_rate`

---

<a id="e-mfg-bom-plan-225"></a>

### E-MFG-BOM-PLAN-225 · Writing the exploded table

`posting` · trigger `called-by:BOM.update_exploded_items` · applies to BOM · confidence high

The table is replaced, rows sorted by key, amount set to quantity times rate, consumption to quantity over BOM quantity, status following the BOM. When saving, old rows are deleted and new ones inserted.

**Evidence** [bom.py L1474–1490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1474-L1490) `BOM.add_exploded_items`

---

<a id="e-mfg-bom-plan-226"></a>

### E-MFG-BOM-PLAN-226 · Reactivating needs active sub BOMs

`validation` · trigger `on_update_after_submit` · applies to BOM · confidence high

When a BOM is turned active, every sub BOM on components and operations must be active and submitted.

**Refused when**

- A sub BOM is inactive or not submitted

**Evidence** [bom.py L1492–1511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1492-L1511) `BOM.validate_child_boms_on_reactivation`

**Tests cited** `TestBOM.test_bom_cannot_be_reactivated_with_an_inactive_sub_assembly_bom`

---

<a id="e-mfg-bom-plan-227"></a>

### E-MFG-BOM-PLAN-227 · Deactivating a BOM in use

`validation` · trigger `on_update_after_submit` · applies to BOM · confidence high

An inactive or cancelled BOM must not be a sub BOM of any active submitted BOM, on components or operations, nor the finished good BOM of an active Subcontracting BOM.

**Refused when**

- Used by another active BOM
- Used by an active Subcontracting BOM

**Evidence** [bom.py L1513–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1513-L1544) `BOM.validate_bom_links`

**Tests cited** `TestBOM.test_bom_used_in_another_boms_operation_cannot_be_deactivated`

---

<a id="e-mfg-bom-plan-228"></a>

### E-MFG-BOM-PLAN-228 · Material transfer basis of a BOM

`defaulting` · trigger `validate` · applies to BOM · confidence high

Without operations the basis is Work Order. A saved BOM not tracking semi finished goods must have a basis.

**Refused when**

- The basis is missing

**Evidence** [bom.py L1546–1553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1546-L1553) `BOM.validate_transfer_against`

**Tests cited** `TestBOM.test_valid_transfer_defaults`

---

<a id="e-mfg-bom-plan-229"></a>

### E-MFG-BOM-PLAN-229 · When routing operations are reapplied

`automation` · trigger `validate` · applies to BOM · confidence high

With a routing and operations enabled, routing operations are copied when there are none, or when the routing changed while operations were left as saved; outputs are then refilled.

**Evidence** [bom.py L1555–1559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1555-L1559) `BOM.set_routing_operations`; [bom.py L1561–1567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1561-L1567) `BOM.is_routing_changed_alone`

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

### E-MFG-BOM-PLAN-232 · Operation row requirements

`validation` · trigger `validate` · applies to BOM · confidence high

A submitted BOM with operations needs at least one. Missing descriptions come from the operation, batch sizes of zero or less become 1, each row needs a workstation or type and a time above 0.

**Refused when**

- No operations on submission
- No workstation or type
- Time not above zero

**Evidence** [bom.py L1594–1616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1594-L1616) `BOM.validate_operations`

**Tests cited** `TestBOM.test_bom_no_operation_time_validation`

---

<a id="e-mfg-bom-plan-233"></a>

### E-MFG-BOM-PLAN-233 · Process loss quantity

`calculation` · trigger `validate` · applies to BOM · confidence high

BOM loss is quantity times loss percentage over 100, rounded. Each secondary row loss is computed and capped at its stock quantity.

**Formula**

loss = round(quantity * pct / 100)

**Evidence** [bom.py L1622–1628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1622-L1628) `BOM.set_process_loss_qty`

**Tests cited** `TestBOM.test_bom_with_process_loss_item`, `TestBOM.test_clearing_process_loss_percentage_clears_process_loss_qty`

---

<a id="e-mfg-bom-plan-234"></a>

### E-MFG-BOM-PLAN-234 · Process loss limits

`validation` · trigger `validate` · applies to BOM · confidence high

For the finished item and secondary items, loss percentage may not exceed 100, and a whole number stock unit cannot have a fractional loss.

**Refused when**

- Percentage above 100
- Fractional loss for a whole number unit

**Evidence** [bom.py L1630–1633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1630-L1633) `BOM.validate_uoms`; [bom.py L1635–1643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1635-L1643) `BOM.validate_uom`

---

<a id="e-mfg-bom-plan-235"></a>

### E-MFG-BOM-PLAN-235 · Scrap presence test

`data-model` · trigger `called-by:check_if_scrap_warehouse_mandatory` · applies to BOM · confidence high

A BOM has scrap if a secondary row is of type Scrap or valued at Valuation Rate.

**Evidence** [bom.py L1645–1649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1645-L1649) `BOM.has_scrap_items`

---

<a id="e-mfg-bom-plan-236"></a>

### E-MFG-BOM-PLAN-236 · Rate by costing basis

`calculation` · trigger `called-by:BOM.get_rm_rate` · applies to BOM · confidence high

Valuation Rate uses the valuation rate times conversion factor; Last Purchase Rate uses the given or item last purchase rate times factor.

**Evidence** [bom.py L1652–1659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1652-L1659) `get_bom_item_rate`

**Tests cited** `TestBOM.test_bom_pricing_based_on_lpp`

---

<a id="e-mfg-bom-plan-237"></a>

### E-MFG-BOM-PLAN-237 · Price list rate lookup

`calculation` · trigger `called-by:get_bom_item_rate` · applies to BOM · confidence high

A price list is required. The buying price rate is read for quantity (default 1), unit, company and currency as of today, ignoring party and conversion rates.

**Refused when**

- No price list is selected

**Evidence** [bom.py L1660–1685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1660-L1685) `get_bom_item_rate`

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

`calculation` · trigger `called-by:get_bom_item_rate` · applies to BOM · confidence high

Stock value over actual quantity is taken across the company's warehouses, restricted to the source warehouse, or the given warehouse when warehouse based rating is requested.

**Formula**

rate = sum(stock_value) / sum(actual_qty)

**Evidence** [bom.py L1705–1742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1705-L1742) `get_valuation_rate`

**Tests cited** `TestBOM.test_valuation_rate_ignores_stock_of_other_company`, `TestBOM.test_rm_rate_scoped_to_source_warehouse`

---

<a id="e-mfg-bom-plan-240"></a>

### E-MFG-BOM-PLAN-240 · Valuation rate fallbacks

`calculation` · trigger `called-by:get_bom_item_rate` · applies to BOM · confidence high

If that rate is zero or less, the latest positive non cancelled ledger valuation of the company is used; if still zero, the item's valuation rate.

**Evidence** [bom.py L1744–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1744-L1766) `get_valuation_rate`

**Tests cited** `TestBOM.test_valuation_rate_from_source_warehouse_without_bin`

---
