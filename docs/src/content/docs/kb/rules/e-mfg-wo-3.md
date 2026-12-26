---
title: "E-MFG-WO: rules 250 to 370"
description: "Rule catalogue for Work orders and job cards, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Work orders and job cards](/kb/manufacturing/e-mfg-wo/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-mfg-wo-250"></a>

### E-MFG-WO-250 · Required material quantity scaled up for the target quantity

`calculation` · trigger `called-by:stock entry pending rows, allowed transfer quantity and pick list allocation` · applies to Work Order, Stock Entry · confidence high

A required material quantity is scaled to the order's target quantity (`target_qty`, see [E-MFG-WO-249](/kb/rules/e-mfg-wo-2/#e-mfg-wo-249)): the ordered quantity, plus the process loss quantity when the order is completed on the basis of Manufactured Qty. The row quantity is increased in proportion to the extra quantity (target less ordered quantity). When there is extra, the result is rounded up for a stock unit that must be a whole number, after first rounding to 9 decimals to remove floating point noise. With no extra, the quantity is returned unrounded.

**Porting notes**

- It is used when computing allowed transfer quantities, material demand and pending rows of stock entries.

**Formula**

required_qty + required_qty * (target - qty) / qty

**Evidence** [work_order.py L235–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L235-L245) `WorkOrder.get_required_qty_for_target`; [work_order.py L230–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L230-L233) `WorkOrder.target_qty`; [stock_entry.py L6559–6564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6559-L6564) `ceil_qty_if_uom_has_whole_number`

**Tests cited** `TestWorkOrder.test_material_for_lost_qty_made_again_is_requested_and_reserved`

---

<a id="e-mfg-wo-251"></a>

### E-MFG-WO-251 · Secondary items shown from actual production

`report` · trigger `onload` · applies to Work Order · confidence high

The secondary items table of a Work Order is computed, not stored. If any submitted Stock Entry of the order has rows with a secondary item type or a valuation type, those rows are listed with quantity, unit and amount, a row with no type being labelled as legacy scrap, and the form is told that they were actually generated.

**Porting notes**

- The table is a virtual field, evaluated whenever the document is serialised.

**Evidence** [work_order.py L247–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L247-L271) `WorkOrder.secondary_items`

**Tests cited** `TestWorkOrder.test_secondary_items_reflect_manufacture_entry`

---

<a id="e-mfg-wo-252"></a>

### E-MFG-WO-252 · Secondary items estimated from the BOM

`calculation` · trigger `called-by:reading the secondary_items property of a Work Order` · applies to Work Order · confidence high

When no submitted stock entry has produced secondary items, the table is estimated from the BOM's secondary items. Each quantity is the BOM row quantity divided by the BOM quantity, times the ordered quantity, without rounding. Each amount is the company currency cost (`base_cost`, blank as zero) times the ordered quantity divided by the BOM quantity, rounded to the precision of the amount field. Rows without an item code, such as the one a BOM without secondary items returns, are dropped.

**Formula**

qty = row qty / bom_qty * qty; amount = round(base_cost * qty / bom_qty)

**Evidence** [work_order.py L272–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L272-L290) `WorkOrder.secondary_items`

**Tests cited** `TestWorkOrder.test_secondary_items_from_bom_without_manufacture_entry`

---

<a id="e-mfg-wo-253"></a>

### E-MFG-WO-253 · Non stock cost items shown from the BOM

`calculation` · trigger `onload` · applies to Work Order · confidence high

The additional cost table of a Work Order lists the BOM's items that are not stock items and not phantom items. Each quantity is scaled from the BOM quantity to the ordered quantity, and the amount is the company currency rate times that scaled quantity. No rounding is applied.

**Formula**

qty = item qty / bom_qty * qty; amount = base_rate * qty

**Evidence** [work_order.py L292–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L292-L309) `WorkOrder.non_stock_items`

**Tests cited** `TestWorkOrder.test_non_stock_items_shown_in_work_order`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-254"></a>

### E-MFG-WO-254 · Whether job cards can still be created

`automation` · trigger `onload` · applies to Work Order · confidence high

The create job card button is offered when at least one operation still has quantity without a job card. For each operation the covered quantity is the sum, over draft and submitted job cards of this order, of For Quantity less Pending Qty. The open quantity is the operation's target quantity (its quantity less upstream process loss) minus the covered quantity, rounded to the precision of `completed_qty`, and it must be greater than zero.

**Edge cases**

- The covered quantity query does not exclude corrective job cards, so a corrective card carrying an operation row id reduces the open quantity.
- Only draft and submitted cards count.

**Evidence** [work_order.py L311–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L311-L331) `WorkOrder.show_create_job_card_button`; [work_order.py L4133–4138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4133-L4138) `get_operation_target_qty`

**Tests cited** `TestJobCard.test_semi_fg_pending_qty_is_left_to_another_job_card`

---

<a id="e-mfg-wo-255"></a>

### E-MFG-WO-255 · Sequence of work order validation

`validation` · trigger `validate` · applies to Work Order · confidence high

On each save a Work Order runs its checks and defaults in a fixed order: production item and BOM checks, the sales order check (skipped for subcontracting inward orders), warehouse defaults and company checks, operation resync from the BOM, operating cost, quantity, transfer basis and operation checks, status, then reservation and date checks. A header source warehouse is then copied to required rows lacking one and whole number units are enforced on required quantity. Required items are regenerated only when there are none or when Manufacturing Settings does not allow editing items and quantities (only quantities are reset if rows exist); otherwise the details of the edited rows are refreshed. Amounts are then set, and the auto reservation, operation sequence and subcontracting inward steps run last.

**Steps**

1. Production item and BOM.
2. Sales order, unless subcontracting inward.
3. Warehouses.
4. BOM resync and operating cost.
5. Quantity, transfer basis and operations.
6. Status, workstation and reservation checks, dates.
7. Source warehouses, units, required items and amounts.
8. Auto reservation, operation sequence, subcontracting inward.

**Porting notes**

- The status is computed during validation, before the required items are rebuilt.

**Evidence** [work_order.py L339–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L339-L379) `WorkOrder.validate`

---

<a id="e-mfg-wo-256"></a>

### E-MFG-WO-256 · Required items are rebuilt or kept depending on the editing setting

`defaulting` · trigger `validate` · applies to Work Order · confidence high

If the order has no required items, or Manufacturing Settings does not allow editing items and quantities, the required items are regenerated; when rows already exist only their quantities are reset. Otherwise the user's edited rows are kept and only their details are filled. The line amounts are recalculated in both cases.

**Settings**

- Manufacturing Settings `allow_editing_of_items_and_quantities_in_work_order`

**Evidence** [work_order.py L369–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L369-L376) `WorkOrder.validate`

---

<a id="e-mfg-wo-257"></a>

### E-MFG-WO-257 · A new work order for a serial controlled sales line reserves stock

`defaulting` · trigger `before_insert` · applies to Work Order · confidence high

Before a new Work Order is inserted, its Reserve Stock flag is switched on if it is linked to a Sales Order item that requires delivery based on produced serial numbers (`ensure_delivery_based_on_produced_serial_no`) and stock reservation is enabled in Stock Settings. Nothing changes if the flag is already set or no sales line is linked.

**Evidence** [work_order.py L408–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L408-L420) `WorkOrder.enable_reserve_stock_for_produced_serial_no`; [work_order.py L336–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L336-L337) `WorkOrder.before_insert`

---

<a id="e-mfg-wo-258"></a>

### E-MFG-WO-258 · Planned and actual end dates may not precede start dates

`validation` · trigger `validate` · applies to Work Order · confidence high

When both planned dates are present, the planned end must not be earlier than the planned start. When both actual dates are present, the actual end must not be earlier than the actual start. Equal values are accepted.

**Refused when**

- The planned end date is before the planned start date
- The actual end date is before the actual start date

**Evidence** [work_order.py L381–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L381-L388) `WorkOrder.validate_dates`

---

<a id="e-mfg-wo-259"></a>

### E-MFG-WO-259 · Target warehouse must match the sales order when stock is reserved

`validation` · trigger `validate` · applies to Work Order · confidence high

For an order that reserves stock, is linked to a Sales Order, is not for a subcontracting inward order and is not a sub assembly of a production plan, the target warehouse must be one of the warehouses on the matching sales order lines or packed item lines. If those lines carry no warehouse, any target warehouse is accepted.

**Refused when**

- The target warehouse is not among the warehouses of the sales order lines; the message names the first allowed warehouse

**Edge cases**

- The sales lines are those of the production item, narrowed to the specific line or bundle component when one is known.

**Evidence** [work_order.py L390–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L390-L406) `WorkOrder.validate_fg_warehouse_for_reservation`; [work_order.py L3116–3132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3116-L3132) `WorkOrder.get_sales_order_rows`; [work_order.py L3134–3141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3134-L3141) `WorkOrder.get_sales_order_row`

**Tests cited** `TestWorkOrder.test_sales_order_work_order_rejects_other_target_warehouse`, `TestWorkOrder.test_bundle_items_use_their_own_packed_item_warehouse`

---

<a id="e-mfg-wo-260"></a>

### E-MFG-WO-260 · Reserve Stock flag follows the global setting and is copied to rows

`defaulting` · trigger `validate` · applies to Work Order · confidence high

Unless the order is for a subcontracting inward order, which always reserves the customer's materials, the Reserve Stock flag is cleared when stock reservation is disabled in Stock Settings. The flag of the header is then copied to every required item row.

**Evidence** [work_order.py L422–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L422-L425) `WorkOrder.clear_reserve_stock_if_disabled`; [stock_reservation_entry.py L889–892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L889-L892) `clear_reserve_stock_if_disabled`; [work_order.py L427–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L427-L429) `WorkOrder.set_reserve_stock`

---

<a id="e-mfg-wo-261"></a>

### E-MFG-WO-261 · Automatic stock reservation on new work orders

`defaulting` · trigger `validate` · applies to Work Order · confidence high

On a new Work Order, Reserve Stock is switched on when automatic stock reservation is enabled in Stock Settings. This runs after the header flag has already been copied to the required rows and after the required rows have been rebuilt in the same save, so rows generated during that first validation are appended without the reservation flag; a later validation copies it to them.

**Evidence** [work_order.py L431–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L431-L433) `WorkOrder.enable_auto_reserve_stock`; [work_order.py L360–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L360-L377) `WorkOrder.validate`; [work_order.py L427–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L427-L429) `WorkOrder.set_reserve_stock`; [work_order.py L2233–2269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2233-L2269) `WorkOrder.set_required_items`

---

<a id="e-mfg-wo-262"></a>

### E-MFG-WO-262 · Operations inherit the skip transfer setting for semi finished goods

`defaulting` · trigger `called-by:WorkOrder.before_save` · applies to Work Order · confidence high

Before a Work Order that tracks semi finished goods is saved, every operation's skip material transfer flag is set to the order's skip transfer flag. Other orders are left unchanged.

**Edge cases**

- The step is tied to the save event only; the framework does not run it during the submit action itself.

**Evidence** [work_order.py L438–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L438-L443) `WorkOrder.set_skip_transfer_for_operations`; [work_order.py L435–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L435-L436) `WorkOrder.before_save`; [document.py L1752–1757](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1752-L1757) `Document.run_before_save_methods`

---

<a id="e-mfg-wo-263"></a>

### E-MFG-WO-263 · Operation sequence numbers must start at 1 and rise by at most one

`validation` · trigger `validate` · applies to Work Order · confidence high

If no operation has a sequence number, each takes its row number. Otherwise the first row must have sequence 1, and every following row must carry either the same sequence number as the row before it or the next one. A shared number marks operations that may run in parallel.

**Refused when**

- The first operation row does not have sequence number 1
- A later row's sequence number is neither the previous number nor the previous number plus one

**Edge cases**

- If only some rows have a number, a blank row is refused.
- An order without operations passes.

**Evidence** [work_order.py L445–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L445-L467) `WorkOrder.validate_operations_sequence`

---

<a id="e-mfg-wo-264"></a>

### E-MFG-WO-264 · Subcontracting inward orders fix the header warehouses

`validation` · trigger `validate` · applies to Work Order, Subcontracting Inward Order · confidence high

For a Work Order made for a Subcontracting Inward Order, the source warehouse must equal the inward order's customer warehouse, and the target warehouse must equal the delivery warehouse of the linked inward order item. Orders without such a link are not checked.

**Refused when**

- The source warehouse differs from the customer warehouse of the inward order
- The target warehouse differs from the delivery warehouse of the inward order item

**Evidence** [work_order.py L469–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L469-L504) `WorkOrder.validate_subcontracting_inward_order`

---

<a id="e-mfg-wo-265"></a>

### E-MFG-WO-265 · Customer provided materials must fit what the inward order holds

`validation` · trigger `validate` · applies to Work Order, Subcontracting Inward Order · confidence high

Each required row flagged as customer provided must use the order's source warehouse, may appear only once per item, and must exist among the submitted customer provided received items of the linked inward order item. Its required quantity may not exceed received less returned less the quantity already allocated to work orders (`work_order_qty`). A row that is not customer provided may not draw from a customer warehouse.

**Refused when**

- A customer provided row uses a source warehouse different from the order's
- A customer provided item is listed more than once
- The required quantity exceeds what is still available on the inward order; the message states the available quantity
- A customer provided item does not exist among the inward order's received items
- A row that is not customer provided uses a customer warehouse as source

**Formula**

required_qty &lt;= received_qty - returned_qty - work_order_qty

**Evidence** [work_order.py L506–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L506-L572) `WorkOrder.validate_subcontracting_inward_order`

---

<a id="e-mfg-wo-266"></a>

### E-MFG-WO-266 · Header source warehouse fills empty required rows

`defaulting` · trigger `validate` · applies to Work Order · confidence high

When the order has a source warehouse, every required item without one receives it. Rows that already have a source warehouse keep it.

**Evidence** [work_order.py L574–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L574-L577) `WorkOrder.set_warehouses`; [work_order.py L364–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L364-L365) `WorkOrder.validate`

---

<a id="e-mfg-wo-267"></a>

### E-MFG-WO-267 · Operations and materials follow the BOM and quantity on draft edits

`automation` · trigger `validate` · applies to Work Order · confidence high

On a new order that has neither operations nor required items, the operations are filled from the BOM. On a saved order, a change of BOM or of the multi level BOM option reloads items and operations from the BOM. If only the quantity changed, and the previous quantity was not zero, saved operation times and output quantities are rescaled instead.

**Edge cases**

- The reload after a BOM change rebuilds the required items from scratch, so hand edited rows are lost even when editing is allowed.
- The reload also fills an empty target warehouse and applies the default source warehouse.
- A new order that already has operations or required items is left as it is.
- For a new order only operations are filled here; required items are built later in validation.

**Evidence** [work_order.py L583–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L583-L594) `WorkOrder.sync_operations_with_bom`; [work_order.py L579–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L579-L581) `WorkOrder.reset_use_multi_level_bom`; [work_order.py L2188–2195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2188-L2195) `WorkOrder.get_items_and_operations_from_bom`; [work_order.py L2212–2215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2212-L2215) `WorkOrder.set_required_items`

**Tests cited** `TestWorkOrder.test_draft_bom_change_resets_operating_cost`

---

<a id="e-mfg-wo-268"></a>

### E-MFG-WO-268 · Rescaling operation output quantity after a quantity change

`calculation` · trigger `called-by:WorkOrder.sync_operations_with_bom` · applies to Work Order · confidence high

An operation row that existed before and whose output quantity is nonzero and unchanged by the user is rescaled in proportion to the new order quantity and rounded to the field's precision. New rows and rows the user edited are left alone.

**Formula**

output_qty = round(saved output_qty * qty / previous qty)

**Evidence** [work_order.py L596–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L596-L602) `WorkOrder.scale_saved_output_qty`

**Tests cited** `TestWorkOrder.test_semi_fg_job_card_qty_follows_operation_output_qty`

---

<a id="e-mfg-wo-269"></a>

### E-MFG-WO-269 · Rescaling operation time after a quantity change

`calculation` · trigger `called-by:WorkOrder.sync_operations_with_bom` · applies to Work Order · confidence high

An existing operation row whose time was not edited is rescaled in proportion to the new order quantity, unless the matching BOM operation has a fixed time. The match uses the pair of BOM (the row's or the order's) and operation name, and repeated occurrences are matched in order, wrapping around when there are more rows than BOM entries. No rounding is applied.

**Formula**

time_in_mins = saved time_in_mins * qty / previous qty

**Evidence** [work_order.py L604–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L604-L616) `WorkOrder.scale_saved_operation_time`

**Tests cited** `TestWorkOrder.test_draft_qty_change_keeps_fixed_time_of_sub_assembly_operations`, `TestWorkOrder.test_qty_change_scales_a_normal_row_of_a_repeated_fixed_operation`, `TestWorkOrder.test_qty_change_keeps_every_copy_of_a_shared_child_fixed_operation`

---

<a id="e-mfg-wo-270"></a>

### E-MFG-WO-270 · Fixed time flags read from BOM operations

`data-model` · trigger `called-by:WorkOrder.scale_saved_operation_time` · applies to Work Order · confidence high

The fixed time flags are read from the operation rows of all BOMs used by the order's operations, in row order, and grouped by BOM and operation name, so repeated operations keep separate flags.

**Evidence** [work_order.py L618–628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L618-L628) `WorkOrder.get_fixed_time_flags`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-271"></a>

### E-MFG-WO-271 · Submitted work orders need a workstation or type on every operation

`validation` · trigger `validate` · applies to Work Order · confidence high

Once the order is being submitted or is submitted, each operation must name a workstation or a workstation type. Drafts are not checked.

**Refused when**

- An operation row has neither a workstation nor a workstation type

**Evidence** [work_order.py L630–640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L630-L640) `WorkOrder.validate_workstation_type`

---

<a id="e-mfg-wo-272"></a>

### E-MFG-WO-272 · Linked sales order must be valid for the production item

`validation` · trigger `validate` · applies to Work Order, Sales Order · confidence high

A Work Order linked to a Sales Order requires that order not to be on hold or closed, to be submitted, not to skip delivery notes, and to contain the production item directly or as a bundle component; a given sales line narrows the match. If no direct or bundle match exists, the packed item lines are searched. Orders created for a production plan sub assembly are not checked.

**Conditions**

- The order is not for a subcontracting inward order and not for a production plan sub assembly.
- A `sales_order` is set.

**Refused when**

- The sales order is Closed or On Hold

**Edge cases**

- When the order comes from a material request of a production plan that names a main item, that main item is used instead of the production item for matching.

**Evidence** [work_order.py L642–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L642-L716) `WorkOrder.validate_sales_order`; [work_order.py L345–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L345-L346) `WorkOrder.validate`; [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `check_on_hold_or_closed_status`

---

<a id="e-mfg-wo-273"></a>

### E-MFG-WO-273 · Values taken from the sales order and the quantity limit check

`defaulting` · trigger `validate` · applies to Work Order, Sales Order · confidence high

If a matching sales line is found, its delivery date fills an empty expected delivery date and a sales order project replaces the order's project. Unless the order comes from a material request, the quantity is then checked against the sales order. If nothing matches, the order is refused.

**Refused when**

- The sales order does not match the production item under the required conditions

**Evidence** [work_order.py L717–727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L717-L727) `WorkOrder.validate_sales_order`

---

<a id="e-mfg-wo-274"></a>

### E-MFG-WO-274 · Default warehouses of a work order

`defaulting` · trigger `validate` · applies to Work Order · confidence high

An empty work in progress warehouse is filled from the Company default unless material transfer is skipped. An empty target warehouse gets the default target warehouse, an empty scrap warehouse gets the Company default, and the source warehouse default is applied.

**Evidence** [work_order.py L729–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L729-L736) `WorkOrder.set_default_warehouse`

**Tests cited** `TestWorkOrder.test_scrap_warehouse_defaults_from_company`

---

<a id="e-mfg-wo-275"></a>

### E-MFG-WO-275 · Default source warehouse follows the BOM

`defaulting` · trigger `validate` · applies to Work Order · confidence high

The source warehouse is taken from the BOM's default source warehouse when it is empty, or when the BOM was changed on a saved order while the source warehouse was left as it was. This second case is not applied to subcontracting inward orders.

**Edge cases**

- If the BOM has no usable default, the source warehouse is set to empty.

**Evidence** [work_order.py L738–740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L738-L740) `WorkOrder.set_default_source_warehouse`; [work_order.py L742–749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L742-L749) `WorkOrder.has_bom_changed_without_source_warehouse`; [work_order.py L758–761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L758-L761) `WorkOrder.get_bom_warehouse`

**Tests cited** `TestWorkOrder.test_changed_header_source_warehouse_wins_over_bom_rows`

---

<a id="e-mfg-wo-276"></a>

### E-MFG-WO-276 · Default target warehouse precedence

`defaulting` · trigger `validate` · applies to Work Order · confidence high

The default target warehouse is the BOM's default target warehouse, else the Company's default finished goods warehouse, else the production item's default warehouse.

**Evidence** [work_order.py L751–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L751-L756) `WorkOrder.get_default_fg_warehouse`

**Tests cited** `TestWorkOrder.test_default_fg_warehouse_prefers_bom_then_company_over_item`

---

<a id="e-mfg-wo-277"></a>

### E-MFG-WO-277 · A BOM warehouse is used only if it belongs to the company

`validation` · trigger `called-by:WorkOrder.set_default_warehouse` · applies to Work Order · confidence high

A default warehouse read from the BOM is used only when the order has a BOM, the BOM field is filled and that warehouse belongs to the order's company. Otherwise no warehouse is returned.

**Evidence** [work_order.py L758–761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L758-L761) `WorkOrder.get_bom_warehouse`

---

<a id="e-mfg-wo-278"></a>

### E-MFG-WO-278 · Item and item group default warehouse

`defaulting` · trigger `called-by:WorkOrder.get_default_fg_warehouse` · applies to Work Order · confidence high

The production item's default warehouse is its company specific item default, and if that is empty the company specific default of its item group. Without a production item there is none.

**Evidence** [work_order.py L763–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L763-L769) `WorkOrder.get_production_item_warehouse`

---

<a id="e-mfg-wo-279"></a>

### E-MFG-WO-279 · Work in progress warehouse is cleared when transfer is skipped

`defaulting` · trigger `validate` · applies to Work Order · confidence high

When material transfer is skipped and materials are not taken from the work in progress warehouse, that warehouse is cleared.

**Evidence** [work_order.py L771–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L771-L773) `WorkOrder.check_wip_warehouse_skip`

---

<a id="e-mfg-wo-280"></a>

### E-MFG-WO-280 · Warehouses must belong to the work order company

`validation` · trigger `validate` · applies to Work Order · confidence high

The target warehouse, the work in progress warehouse and each distinct source warehouse of the required items must belong to the order's company. An empty value or a warehouse with no company is accepted.

**Refused when**

- A warehouse belongs to a different company than the work order

**Evidence** [work_order.py L775–782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L775-L782) `WorkOrder.validate_warehouse_belongs_to_company`; [utils.py L644–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L650) `validate_warehouse_company`

---

<a id="e-mfg-wo-281"></a>

### E-MFG-WO-281 · Work order operating cost totals

`calculation` · trigger `validate; called-by:job card roll up into the work order, corrective cost update, job card Manufacture entry and WorkOrder.calculate_time` · applies to Work Order · confidence high

Planned and actual operating cost are the sums of the operation rows' costs. The total operating cost is the additional operating cost plus the actual cost, or the planned cost when the actual cost is zero, plus the corrective operation cost, rounded to the precision of `total_operating_cost`.

**Porting notes**

- It is also recalculated by job card updates and before building a job card Manufacture entry.
- The planned and actual sums are not rounded themselves; only the total is rounded.

**Formula**

total = round(additional_operating_cost + (actual or planned) + corrective_operation_cost)

**Evidence** [work_order.py L784–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L784-L799) `WorkOrder.calculate_operating_cost`

**Tests cited** `TestWorkOrder.test_planned_operating_cost`

---

<a id="e-mfg-wo-282"></a>

### E-MFG-WO-282 · Cost of each operation row

`calculation` · trigger `called-by:WorkOrder.calculate_operating_cost` · applies to Work Order · confidence high

A row with a workstation takes the workstation's hour rate when it has none or when its rate is stale; the rate is read from the workstation with a per request cache and is zero when the workstation has none. Planned cost is the hour rate times the planned minutes divided by 60. Actual cost is the sum from the operation's job cards when there is one, else the hour rate times the actual operation minutes divided by 60. Each is rounded to its own field precision.

**Formula**

planned = round(hour_rate * time_in_mins / 60); actual = round(job card cost, or hour_rate * actual_operation_time / 60)

**Evidence** [work_order.py L801–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L801-L811) `WorkOrder.set_operation_cost`; [work_order.py L4737–4739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4737-L4739) `get_hour_rate`

**Tests cited** `TestWorkOrder.test_hour_rate_follows_changed_workstation`, `TestWorkOrder.test_planned_operating_cost`

---

<a id="e-mfg-wo-283"></a>

### E-MFG-WO-283 · A workstation change refreshes an unchanged hour rate

`defaulting` · trigger `called-by:WorkOrder.set_operation_cost` · applies to Work Order · confidence high

An operation's hour rate is treated as stale when the row existed before, its workstation changed and its rate is the same as before. This covers changes made through the API, where nothing else refreshes the rate.

**Evidence** [work_order.py L813–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L813-L819) `WorkOrder.has_stale_hour_rate`

**Tests cited** `TestWorkOrder.test_hour_rate_follows_changed_workstation`

---

<a id="e-mfg-wo-284"></a>

### E-MFG-WO-284 · Actual operation cost is taken from each job card rate

`calculation` · trigger `called-by:WorkOrder.calculate_operating_cost` · applies to Work Order, Job Card · confidence high

For a submitted order with operations, actual cost per operation is the sum over its submitted, non corrective job cards of total minutes times hour rate divided by 60. A card's own hour rate is used; if it is zero or blank, the operation's rate is used when the card ran on the operation's workstation, else the card workstation's rate, or zero. Draft orders and orders without operations have no job card costs.

**Formula**

cost per operation = sum(total_time_in_mins * rate / 60)

**Evidence** [work_order.py L821–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L821-L852) `WorkOrder.get_job_card_operating_costs`

**Tests cited** `TestJobCard.test_operation_cost_uses_each_job_card_workstation_rate`, `TestJobCard.test_operation_cost_of_job_card_without_hour_rate`, `TestJobCard.test_operation_cost_of_job_card_without_hour_rate_on_alternate_workstation`

---

<a id="e-mfg-wo-285"></a>

### E-MFG-WO-285 · Work order quantity is limited by the sales order quantity

`validation` · trigger `called-by:WorkOrder.validate_sales_order` · applies to Work Order, Sales Order · confidence high

The sales quantity of the item is the stock quantity of its submitted sales lines plus its submitted packed item lines, over the whole Sales Order. The allowance percentage for sales orders is added, and what other submitted work orders of the same item and sales order already count, excluding sub assembly orders, is deducted. A Closed order counts its produced quantity; any other counts the larger of its produced quantity and its quantity less loss, where the loss is the larger of the planned loss of its plan row and its recorded loss (ignored when completed on Manufactured Qty). The result is grossed up for this order's planned process loss, and the order quantity, rounded to its precision, may not exceed it.

**Settings**

- Manufacturing Settings `overproduction_percentage_for_sales_order`

**Refused when**

- The order quantity exceeds what the sales order still allows; the message names the item and the sales order quantity with its unit

**Edge cases**

- The linked sales line is not used to narrow the quantities.
- The production item itself is matched, not a main item substituted from a material request plan.

**Formula**

max = (so_qty * (1 + percentage / 100) - counted) grossed up for loss; require round(qty) &lt;= round(max)

**Evidence** [work_order.py L859–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L859-L909) `WorkOrder.validate_work_order_against_so`; [work_order.py L3968–3979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3968-L3979) `qty_against_sales_order`

**Tests cited** `TestWorkOrder.test_over_production_for_sales_order`, `TestWorkOrder.test_sales_order_row_work_order_qty_is_per_row`

---

<a id="e-mfg-wo-287"></a>

### E-MFG-WO-287 · Planned process loss grosses up the allowed quantity

`calculation` · trigger `called-by:WorkOrder.validate_work_order_against_so` · applies to Work Order, Production Plan · confidence high

The planned loss percentage is that of the order's production plan item, or zero without one. A percentage of 100 or more is treated as zero. With a nonzero percentage the allowed quantity is divided by the remaining yield and, for a whole number unit, rounded up after rounding to the Work Order quantity precision.

**Formula**

qty / (1 - loss / 100)

**Evidence** [work_order.py L911–916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L911-L916) `WorkOrder._planned_process_loss_percentage`; [production_plan.py L1917–1920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1917-L1920) `get_planned_loss_percentage`; [production_plan.py L1923–1928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1923-L1928) `get_qty_before_process_loss`; [production_plan.py L1931–1935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1931-L1935) `round_up_to_whole_unit`

**Tests cited** `TestWorkOrder.test_sales_order_work_order_ignores_bom_process_loss`

---

<a id="e-mfg-wo-288"></a>

### E-MFG-WO-288 · Recomputing and saving work order status

`state` · trigger `called-by:WorkOrder.update_status` · applies to Work Order · confidence high

For a submitted order the material transferred quantity is first recalculated, unless transfer is skipped. If the stored status is not Closed, a requested Stopped or Closed status is taken as given and any other request is replaced by the computed status; a changed status is written to the database. A Closed order keeps its status.

**Conditions**

- It runs on stop, resume and close actions, after stock entry postings, from stock reservation updates and from production plan updates.

**Edge cases**

- The material transferred quantity is refreshed for a submitted order even when its status is Closed.
- Stopped or Closed passed by the caller is also the value returned for a Closed order.

**Evidence** [work_order.py L918–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L918-L931) `WorkOrder.update_status`; [work_order.py L2327–2335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2327-L2335) `WorkOrder.refresh_material_transferred_for_manufacturing`; [work_order.py L4007–4008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4007-L4008) `stop_unstop`; [work_order.py L4090–4091](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4090-L4091) `close_work_order`; [stock_entry.py L3882–3882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3882-L3882) `StockEntry.update_work_order`; [work_order.py L1270–1270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1270-L1270) `WorkOrder.update_production_plan_status`

**Tests cited** `TestWorkOrder.test_close_work_order`

---

<a id="e-mfg-wo-289"></a>

### E-MFG-WO-289 · Status change also refreshes material quantities and reservation status

`automation` · trigger `called-by:WorkOrder.update_status` · applies to Work Order · confidence high

After the status step, the required item quantities are updated. For a submitted order that reserves stock, the order is reloaded and its status recomputed once more. The method returns the requested or computed status, or else the stored one.

**Evidence** [work_order.py L933–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L933-L938) `WorkOrder.update_status`

---

<a id="e-mfg-wo-290"></a>

### E-MFG-WO-290 · Base status of a work order from document state and activity

`state` · trigger `called-by:WorkOrder.validate, update_status, refresh_status, job card roll up and stock reservation updates` · applies to Work Order · confidence high

A draft order is Draft and a cancelled order is Cancelled. A submitted Closed order stays Closed, and Stopped is kept at this stage. Any other submitted order is Not Started, becomes In Process when material has been transferred or consumed, and Completed when produced quantity plus process loss, rounded to the produced quantity precision, reaches the target quantity.

**Formula**

Completed when round(round(produced_qty) + round(process_loss_qty)) &gt;= round(target_qty)

**Evidence** [work_order.py L940–965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L940-L965) `WorkOrder.get_status`; [work_order.py L1054–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1054-L1065) `WorkOrder._has_consumed_material`

**Tests cited** `TestWorkOrder.test_process_loss_completes_work_order_by_default`

---

<a id="e-mfg-wo-291"></a>

### E-MFG-WO-291 · Skip transfer and operation progress override the base status

`state` · trigger `called-by:WorkOrder.get_status` · applies to Work Order · confidence high

If transfer is skipped, something has been produced, and produced plus loss is still below the target, the status becomes In Process. Then, for any status other than Completed, if any operation is not Pending the status becomes In Process. These overrides also apply to orders whose earlier status was Stopped, Cancelled or Draft.

**Edge cases**

- An order without operations is not changed by the operation test.
- A submitted Closed order returns before these overrides.
- The stop action stores the requested Stopped without computing, but reservation updates and the job card roll up store the computed status without a Stopped guard, so a Stopped order with a non Pending operation can then show In Process.

**Evidence** [work_order.py L944–975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L944-L975) `WorkOrder.get_status`; [work_order.py L924–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L924-L931) `WorkOrder.update_status`; [work_order.py L3411–3413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3411-L3413) `unreserve_stock_for_work_order`; [job_card.py L1455–1456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1455-L1456) `JobCard.update_work_order_data`

**Tests cited** `TestWorkOrder.test_skip_transfer_work_order_completed_with_fractional_process_loss`

---

<a id="e-mfg-wo-292"></a>

### E-MFG-WO-292 · Reservation status of an order not yet started

`state` · trigger `called-by:WorkOrder.get_status` · applies to Work Order · confidence high

An order that would be Not Started and reserves stock shows Stock Reserved or Stock Partially Reserved once any row has reserved or subcontracted quantity. It is partially reserved if any row still has required less subcontracted less reserved quantity above zero, rounded to the precision of `required_qty`.

**Evidence** [work_order.py L977–984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L977-L984) `WorkOrder.get_status`; [work_order.py L997–1001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L997-L1001) `WorkOrder.get_unreserved_qty`

**Tests cited** `TestWorkOrder.test_unreserved_component_keeps_partially_reserved_status`, `TestWorkOrder.test_stock_sent_to_subcontractor_stays_reserved_in_the_status`

---

<a id="e-mfg-wo-293"></a>

### E-MFG-WO-293 · Refreshing a status without overwriting a concurrent change

`state` · trigger `called-by:WorkOrder.update_status, release of reservations for subcontract transfers and subcontracting order updates` · applies to Work Order · confidence high

The computed status is saved only if it differs from the one in memory. The stored status is then read with a row lock, and the new value is written only if the stored one still equals the in memory status and is neither Stopped nor Closed.

**Porting notes**

- It relies on a database row lock held until the transaction ends. Reservation release for subcontract transfers and subcontracting order updates use the same method.

**Evidence** [work_order.py L986–994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L986-L994) `WorkOrder.refresh_status`

**Tests cited** `TestWorkOrder.test_subcontracting_refreshes_the_saved_work_order_status`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-294"></a>

### E-MFG-WO-294 · Detecting material in WIP moved by pick list or material request

`state` · trigger `called-by:WorkOrder.get_status` · applies to Work Order, Stock Entry · confidence high

Transfers made from a pick list or a material request may leave the transferred quantity of the order at zero, so they are detected separately. The stock quantity of submitted, non return transfer entries of the order that carry a pick list or have any row from a material request is summed, all submitted return transfers of the order are deducted, and a positive remainder means material is in work in progress.

**Formula**

sum(transfer_qty of pick list or material request transfers) - sum(transfer_qty of returns) &gt; 0

**Evidence** [work_order.py L1003–1052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1003-L1052) `WorkOrder._has_transferred_material`

**Tests cited** `TestWorkOrder.test_status_in_process_when_only_one_required_item_transferred_via_material_request`, `TestWorkOrder.test_status_in_process_when_only_one_required_item_transferred_via_pick_list`

---

<a id="e-mfg-wo-295"></a>

### E-MFG-WO-295 · Roll up of manufactured and transferred quantities

`calculation` · trigger `called-by:StockEntry.update_work_order` · applies to Work Order, Stock Entry · confidence high

When a stock entry of the order is submitted or cancelled, produced quantity, material transferred quantity and additional transferred quantity are recomputed from submitted entries and written to the order. The process loss quantity is updated first. The two transfer figures are skipped for orders with operations that transfer against job cards, and the whole roll up is skipped for orders that track semi finished goods.

**Conditions**

- The stock entry has a nonzero finished quantity

**Evidence** [work_order.py L1067–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1067-L1095) `WorkOrder.update_work_order_qty`; [work_order.py L1120–1120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1120-L1120) `WorkOrder.update_work_order_qty`; [stock_entry.py L3874–3880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3874-L3880) `StockEntry.update_work_order`

**Tests cited** `TestWorkOrder.test_over_production`

---

<a id="e-mfg-wo-296"></a>

### E-MFG-WO-296 · Overproduction limit on manufactured and transferred quantity

`validation` · trigger `called-by:WorkOrder.update_work_order_qty` · applies to Work Order, Stock Entry · confidence high

Each recomputed figure may not exceed the target quantity plus an allowance percentage of the ordered quantity. Manufacturing uses the work order overproduction percentage; transfers use the extra material transfer percentage, or the overproduction percentage when that is zero. For manufacture the process loss quantity is added to the figure before comparing, and both sides are rounded to the field's precision.

**Settings**

- Manufacturing Settings `overproduction_percentage_for_work_order`
- Manufacturing Settings `transfer_extra_materials_percentage`

**Refused when**

- A recomputed quantity exceeds the planned quantity with its allowance; the message names the figure and the order

**Formula**

round(qty, plus loss for manufacture) &lt;= round(target_qty + percentage / 100 * qty)

**Evidence** [work_order.py L1076–1115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1076-L1115) `WorkOrder.update_work_order_qty`

**Tests cited** `TestWorkOrder.test_allow_overproduction`, `TestWorkOrder.test_over_production`

---

<a id="e-mfg-wo-297"></a>

### E-MFG-WO-297 · Downstream updates after a work order quantity roll up

`automation` · trigger `called-by:StockEntry.update_work_order` · applies to Work Order, Production Plan, Sales Order · confidence high

For the manufacture figure, the manufactured quantity may not fall below the disassembled quantity; after it is written, an order from a production plan has its plan row limit checked again with the process loss. After each figure, the produced quantity of the linked sales order line is updated for orders that are not sub assemblies. When all figures are done, the work order quantity on the sales order is recomputed, a plan order updates the sub assembly produced quantity and the plan status, and a nonzero additional transferred quantity is validated.

**Evidence** [work_order.py L1117–1138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1117-L1138) `WorkOrder.update_work_order_qty`

---

<a id="e-mfg-wo-298"></a>

### E-MFG-WO-298 · Limit on additional transferred material

`validation` · trigger `called-by:WorkOrder.update_work_order_qty` · applies to Work Order, Stock Entry · confidence high

The material transferred quantity plus the additional transferred quantity may not exceed the target quantity plus the extra material transfer percentage of the ordered quantity, compared at the precision of the order quantity.

**Refused when**

- The combined transfer exceeds the allowed quantity; the user is told to raise the extra transfer percentage in Manufacturing Settings

**Formula**

round(target_qty + qty * percentage / 100 - transferred - additional) &gt;= 0

**Evidence** [work_order.py L1140–1159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1140-L1159) `WorkOrder.validate_additional_transferred_qty`

**Tests cited** `TestWorkOrder.test_allow_additional_material_transfer`

---

<a id="e-mfg-wo-299"></a>

### E-MFG-WO-299 · Produced quantity must cover what was disassembled

`validation` · trigger `called-by:WorkOrder.update_work_order_qty` · applies to Work Order, Stock Entry · confidence high

If the recomputed manufactured quantity, rounded, is lower than the order's disassembled quantity, the change is refused. This stops a manufacture entry from being cancelled while its output has been disassembled.

**Refused when**

- The manufactured quantity would become less than the disassembled quantity; the user is told to cancel the disassembly first

**Evidence** [work_order.py L1161–1169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1161-L1169) `WorkOrder.validate_produced_qty_covers_disassembly`

**Tests cited** `TestWorkOrder.test_manufacture_cannot_be_cancelled_below_the_disassembled_qty`

---

<a id="e-mfg-wo-300"></a>

### E-MFG-WO-300 · Maintaining the disassembled quantity

`calculation` · trigger `called-by:StockEntry.update_disassembled_order` · applies to Work Order, Stock Entry · confidence high

Submitting a disassembly entry adds its quantity to the disassembled quantity of a submitted order, and cancelling subtracts it, never below zero, rounding to the field's precision. On submission the total may not exceed the produced quantity. The value is written directly to the order.

**Refused when**

- The disassembled total would exceed the produced quantity

**Evidence** [work_order.py L1171–1182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1171-L1182) `WorkOrder.update_disassembled_qty`; [stock_entry.py L3888–3893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3888-L3893) `StockEntry.update_disassembled_order`

**Tests cited** `TestWorkOrder.test_disassembled_qty_sums_without_float_noise`

---

<a id="e-mfg-wo-301"></a>

### E-MFG-WO-301 · Quantity summed from stock entries for a purpose

`calculation` · trigger `called-by:WorkOrder.update_work_order_qty` · applies to Work Order, Stock Entry · confidence high

The quantity for a purpose is summed over submitted stock entries of the order, separating additional transfer entries from normal ones. For manufacture it is the stock quantity of finished item rows. For transfers it is the header finished quantity, excluding entries of corrective job cards.

**Edge cases**

- Return entries of the same purpose are not excluded by this query itself.

**Evidence** [work_order.py L1184–1211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1184-L1211) `WorkOrder.get_transferred_or_manufactured_qty`

**Tests cited** `TestJobCard.test_corrective_job_card_transfer_excluded_from_transferred_qty`

---

<a id="e-mfg-wo-302"></a>

### E-MFG-WO-302 · Updating the work order process loss under plan locking

`state` · trigger `called-by:WorkOrder.update_work_order_qty; called-by:job card roll up when semi finished goods are tracked` · applies to Work Order, Production Plan · confidence high

The process loss quantity is recomputed and written to the order. For a submitted order from a production plan, the plan row is locked first; if the new loss is smaller than the stored one, read with a lock, the plan quantity limit is checked again because replacement orders may already have used the recorded loss.

**Conditions**

- The plan locking applies only to submitted orders linked to a production plan

**Porting notes**

- The plan row is locked before the order row, and other writers must follow the same order to avoid deadlocks.

**Evidence** [work_order.py L1213–1227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1213-L1227) `WorkOrder.set_process_loss_qty`; [job_card.py L1451–1453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1451-L1453) `JobCard.update_work_order_data`

---

<a id="e-mfg-wo-303"></a>

### E-MFG-WO-303 · Operation loss expressed in finished good units

`calculation` · trigger `called-by:WorkOrder._process_loss_qty` · applies to Work Order · confidence high

An operation's process loss is converted to finished good units by multiplying by the order quantity and dividing by the operation's quantity, rounded to the precision of `process_loss_qty`. The operation quantity is its output quantity when semi finished goods are tracked and it is set, otherwise the order quantity; if it is zero the loss is zero.

**Formula**

round(row loss * qty / operation qty)

**Evidence** [work_order.py L1229–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1229-L1235) `WorkOrder._process_loss_in_finished_good_units`; [work_order.py L4097–4101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4097-L4101) `get_operation_qty`

**Tests cited** `TestJobCard.test_semi_fg_process_loss_of_an_intermediate_operation_rolls_up_to_work_order`

---

<a id="e-mfg-wo-304"></a>

### E-MFG-WO-304 · Source of the work order process loss

`calculation` · trigger `called-by:WorkOrder.set_process_loss_qty` · applies to Work Order · confidence high

When semi finished goods are tracked, the order's process loss is the sum of all operations' losses in finished good units. Otherwise it is the sum of the process loss quantity of the order's submitted Manufacture entries.

**Evidence** [work_order.py L1237–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1237-L1250) `WorkOrder._process_loss_qty`

**Tests cited** `TestJobCard.test_semi_fg_process_loss_rolls_up_to_work_order`

---

<a id="e-mfg-wo-305"></a>

### E-MFG-WO-305 · Updating the production plan after manufacture

`integration` · trigger `called-by:WorkOrder.update_work_order_qty` · applies to Work Order, Production Plan · confidence high

The produced quantity of all submitted work orders for the same plan item is summed, or zero when the order is not tied to a plan item. The order's status is updated, and the Production Plan, with permission checks bypassed, sets on that plan item the produced quantity and a pending quantity equal to planned less produced (not floored at zero), then recomputes its total produced quantity and status.

**Evidence** [work_order.py L1252–1271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1252-L1271) `WorkOrder.update_production_plan_status`; [production_plan.py L696–704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L696-L704) `ProductionPlan.update_produced_pending_qty`

---

<a id="e-mfg-wo-306"></a>

### E-MFG-WO-306 · Warehouses required before submission

`validation` · trigger `on_submit` · applies to Work Order · confidence high

Submission requires a work in progress warehouse unless transfer is skipped, a target warehouse unless semi finished goods are tracked, and a source warehouse on every required item.

**Refused when**

- The work in progress warehouse is missing and transfer is not skipped
- The target warehouse is missing on an order that does not track semi finished goods
- A required item row has no source warehouse

**Evidence** [work_order.py L1273–1284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1273-L1284) `WorkOrder.validate_warehouse`

**Tests cited** `TestWorkOrder.test_source_warehouse_required_for_required_items_on_submit`, `TestWorkOrder.test_wip_warehouse_required_when_tracking_semi_finished_goods`

---

<a id="e-mfg-wo-307"></a>

### E-MFG-WO-307 · Before submission: plan limit check and serial or batch creation

`automation` · trigger `before_submit` · applies to Work Order, Production Plan · confidence high

For an order from a production plan, the quantity is first checked against the remaining allowance of its plan row. Then serial numbers and batches for the finished good are prepared.

**Evidence** [work_order.py L1286–1289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1286-L1289) `WorkOrder.before_submit`

---

<a id="e-mfg-wo-308"></a>

### E-MFG-WO-308 · Work order quantity limit on a production plan row

`validation` · trigger `called-by:WorkOrder.before_submit, update_work_order_qty and set_process_loss_qty` · applies to Work Order, Production Plan · confidence high

A plan referencing order must point to exactly one plan item or sub assembly row of its plan, which is locked. The maximum is the row's order quantity (grossed up for planned loss) plus the work order overproduction percentage, less what other submitted orders already commit, rounded up for whole number units and to the quantity precision. The order's committed quantity may not exceed it.

**Settings**

- Manufacturing Settings `overproduction_percentage_for_work_order`

**Refused when**

- The committed quantity exceeds what the plan row still allows
- The order references both a plan item and a sub assembly row
- The referenced plan row does not exist in the production plan

**Formula**

committed &lt;= round(order_qty * (1 + allowance / 100) - committed by others)

**Evidence** [work_order_quantities.py L19–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L19-L62) `ProductionPlanWorkOrderQuantities.validate_work_order`; [work_order_quantities.py L64–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L64-L98) `ProductionPlanWorkOrderQuantities.lock_plan_row`; [work_order.py L1287–1288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1287-L1288) `WorkOrder.before_submit`; [work_order.py L1118–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1118-L1121) `WorkOrder.update_work_order_qty`; [work_order.py L1224–1226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1224-L1226) `WorkOrder.set_process_loss_qty`

---

<a id="e-mfg-wo-309"></a>

### E-MFG-WO-309 · Effects of submitting a work order

`automation` · trigger `on_submit` · applies to Work Order · confidence high

Submitting a Work Order validates its warehouses, then updates the quantity on linked sales orders, the ordered quantity on the production plan, the reserved quantity for production, the completed quantity on the material request and the planned quantity of the item. It creates job cards, updates the allocation on a subcontracting inward order and, when stock is reserved, creates the reservations.

**Steps**

1. Validate warehouses.
2. Update sales order, plan, reserved, requested and planned quantities.
3. Create job cards.
4. Update the inward order allocation.
5. Reserve stock if enabled.

**Evidence** [work_order.py L1291–1303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1291-L1303) `WorkOrder.on_submit`

---

<a id="e-mfg-wo-310"></a>

### E-MFG-WO-310 · Cancelling a work order

`state` · trigger `on_cancel` · applies to Work Order · confidence high

Cancellation is refused for a Stopped order or when any submitted stock entry exists against it. Otherwise the status is written as Cancelled and the closing clean up runs ([E-MFG-WO-311](/kb/rules/e-mfg-wo-3/#e-mfg-wo-311)).

**Refused when**

- The order is Stopped and must be resumed first
- A submitted stock entry exists against the order

**Evidence** [work_order.py L1305–1309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1305-L1309) `WorkOrder.on_cancel`; [work_order.py L1681–1696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1681-L1696) `WorkOrder.validate_cancel`

---

<a id="e-mfg-wo-311"></a>

### E-MFG-WO-311 · Clean up shared by cancelling and closing a work order

`automation` · trigger `called-by:WorkOrder.on_cancel` · applies to Work Order · confidence high

Cancelling or closing an order updates linked sales order, material request, planned, ordered and reserved for production quantities, releases stock reservations when the order reserves stock, recomputes the allocation on a subcontracting inward order, and discards the order's draft job cards.

**Conditions**

- It is called on cancellation and after the close action has set the status

**Evidence** [work_order.py L1311–1323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1311-L1323) `WorkOrder.on_close_or_cancel`

**Tests cited** `TestJobCard.test_cancelled_or_closed_work_order_discards_its_draft_job_cards`

---

<a id="e-mfg-wo-312"></a>

### E-MFG-WO-312 · Draft job cards are discarded with their work order

`automation` · trigger `called-by:WorkOrder.on_close_or_cancel` · applies to Work Order, Job Card · confidence high

Every draft Job Card of the order is discarded with permission checks bypassed. A discarded job card takes the status Cancelled. Submitted job cards are not touched here.

**Evidence** [work_order.py L1325–1331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1325-L1331) `WorkOrder.discard_draft_job_cards`; [job_card.py L166–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L166-L167) `JobCard.on_discard`

**Tests cited** `TestJobCard.test_cancelled_or_closed_work_order_discards_its_draft_job_cards`

---

<a id="e-mfg-wo-313"></a>

### E-MFG-WO-313 · Updating reservations and status of a work order

`automation` · trigger `called-by:WorkOrder.on_submit` · applies to Work Order, Stock Reservation Entry · confidence high

Reservations are processed for the order and the status is recomputed and stored (see [E-MFG-WO-404](/kb/rules/e-mfg-wo-4/#e-mfg-wo-404) for the branches by order state). A cancelled or Closed order has its reservations cancelled. A submitted order takes over the reservations of its production plan when that plan holds reserved stock; otherwise a subcontracting inward order's reservations are taken over, after the surplus quantity is worked out, whether or not any exist; otherwise new reservations are created and the user is told.

**Conditions**

- The order has Reserve Stock set; it also runs on cancel and close

**Evidence** [work_order.py L1333–1335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1333-L1335) `WorkOrder.update_stock_reservation`; [work_order.py L3365–3388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3365-L3388) `reserve_stock_for_work_order`

---

<a id="e-mfg-wo-314"></a>

### E-MFG-WO-314 · Excess customer material moves into the work order reservation

`calculation` · trigger `called-by:reserve_stock_for_work_order` · applies to Work Order, Subcontracting Inward Order · confidence high

For an order of a subcontracting inward order item, each submitted customer provided received item is matched to the first required row with the same item. If the quantity allocated to work orders equals the BOM quantity and more was received than that, the surplus is recorded as extra quantity to reserve for that row.

**Formula**

qty_change = received_qty - bom_qty when work_order_qty = bom_qty and received_qty &gt; bom_qty

**Evidence** [work_order.py L1337–1358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1337-L1358) `WorkOrder.set_qty_change`

---

<a id="e-mfg-wo-315"></a>

### E-MFG-WO-315 · Allocation of inward order materials to work orders

`calculation` · trigger `called-by:WorkOrder.on_submit` · applies to Work Order, Subcontracting Inward Order · confidence high

For an order linked to an inward order item, the allocated quantity of every submitted received item whose material is among the required items is recomputed from all submitted work orders of that inward item and written back. A Closed order counts the quantity used or still held; any other order counts its required quantity, or the used quantity when that is larger.

**Conditions**

- It also runs on cancel and close and when required item quantities are updated

**Porting notes**

- The update is a bulk database write that bypasses document events.

**Formula**

used = transferred - returned if transferred &gt; consumed, else consumed - returned

**Evidence** [work_order.py L1360–1387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1360-L1387) `WorkOrder.update_subcontracting_inward_order_received_items`; [work_order.py L3470–3500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3470-L3500) `get_work_order_allocated_qty`

---

<a id="e-mfg-wo-316"></a>

### E-MFG-WO-316 · When serial numbers and batches are created from the work order

`automation` · trigger `before_submit` · applies to Work Order · confidence high

Creation happens only for items with serial or batch control, on orders that do not track semi finished goods, when Manufacturing Settings enables creating serial numbers and batches from work orders. Batches are made first, for the order quantity less what was carried over from the amended order, then serial numbers likewise. Nothing is created when nothing remains.

**Settings**

- Manufacturing Settings `make_serial_no_batch_from_work_order`

**Evidence** [work_order.py L1389–1411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1389-L1411) `WorkOrder.create_serial_no_batch_no`

**Tests cited** `TestWorkOrder.test_auto_serial_no_batch_creation`, `TestWorkOrder.test_auto_batch_creation`

---

<a id="e-mfg-wo-317"></a>

### E-MFG-WO-317 · Amended work orders take over the batches of the cancelled order

`automation` · trigger `called-by:WorkOrder.create_serial_no_batch_no` · applies to Work Order, Batch · confidence high

On an amendment, batches of the production item that refer to the previous order are re-pointed to the new order, and the sum of their quantities to produce is returned so that only the remainder gets new batches. Orders that are not amendments, or with no such batches, return zero.

**Evidence** [work_order.py L1413–1433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1413-L1433) `WorkOrder.reuse_batches_of_amended_order`

**Tests cited** `TestWorkOrder.test_amended_work_order_reuses_serial_and_batch_nos`, `TestWorkOrder.test_amended_work_order_fills_reused_batches_before_new_ones`

---

<a id="e-mfg-wo-318"></a>

### E-MFG-WO-318 · Discarding a draft work order

`state` · trigger `called-by:WorkOrder.on_discard` · applies to Work Order · confidence high

When a draft Work Order is discarded, its status is written as Cancelled. No other quantities or documents are updated by this step.

**Evidence** [work_order.py L333–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L333-L334) `WorkOrder.on_discard`

---

<a id="e-mfg-wo-319"></a>

### E-MFG-WO-319 · Amended work orders take over unused serial numbers

`automation` · trigger `called-by:WorkOrder.create_serial_no_batch_no` · applies to Work Order, Serial No · confidence high

On an amendment, serial numbers of the production item that belong to the previous order and have status Inactive are moved to the new order, oldest first and at most as many as the whole number part of the order quantity. The count moved is returned so only the remainder is created. Orders that are not amendments return zero.

**Evidence** [work_order.py L1435–1455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1435-L1455) `WorkOrder.reuse_serial_nos_of_amended_order`

**Tests cited** `TestWorkOrder.test_amended_work_order_reuses_serial_and_batch_nos`

---

<a id="e-mfg-wo-320"></a>

### E-MFG-WO-320 · Free serial capacity of each batch of a work order

`calculation` · trigger `called-by:WorkOrder.make_serial_nos` · applies to Work Order, Batch · confidence high

For every batch that refers to the order, oldest first, the free capacity is the whole number part of its quantity to produce less the number of serial numbers of this order already assigned to it.

**Formula**

capacity = int(qty_to_produce) - serial numbers assigned

**Evidence** [work_order.py L1457–1475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1457-L1475) `WorkOrder.get_batch_capacity`

**Tests cited** `TestWorkOrder.test_amended_work_order_fills_reused_batches_before_new_ones`

---

<a id="e-mfg-wo-321"></a>

### E-MFG-WO-321 · Batches for the finished good are split by the batch size

`automation` · trigger `called-by:WorkOrder.create_serial_no_batch_no` · applies to Work Order, Batch · confidence high

The quantity to batch is the passed remainder, or the order quantity. An order without a batch size takes the order quantity as its batch size. Batches of that size are created until the quantity is used up, the last one holding the remainder, each referring back to the order. A batch is inserted only if the item is batch controlled, without requiring Batch permissions.

**Refused when**

- The production item is not set to create new batches; see the missing item setting rule

**Edge cases**

- The default batch size is set on the document in memory.

**Evidence** [work_order.py L1477–1505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1477-L1505) `WorkOrder.create_batch_for_finished_good`; [batch.py L478–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L478-L482) `make_batch`

---

<a id="e-mfg-wo-322"></a>

### E-MFG-WO-322 · Serial numbers created for the finished good

`automation` · trigger `called-by:WorkOrder.create_serial_no_batch_no` · applies to Work Order, Serial No · confidence high

The item must have a serial number series. As many numbers as the whole number part of the requested quantity (or the order quantity) are generated from it, skipping existing ones. Each is inserted with status Inactive, linked to the company, item and order. For batch controlled items each serial number is assigned to the first batch that still has capacity, or to none when all are full.

**Refused when**

- The production item has no serial number series

**Porting notes**

- Records are written by bulk insert, so serial number document validations and events do not run.

**Evidence** [work_order.py L1507–1573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1507-L1573) `WorkOrder.make_serial_nos`; [serial_no.py L139–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L139-L153) `get_available_serial_nos`

**Tests cited** `TestWorkOrder.test_auto_serial_no_creation`, `TestWorkOrder.test_work_order_without_serial_no_series_is_not_submitted`

---

<a id="e-mfg-wo-323"></a>

### E-MFG-WO-323 · Refusal when an item lacks the setting needed to create serials or batches

`validation` · trigger `called-by:WorkOrder.make_serial_nos` · applies to Work Order, Item · confidence high

When the item lacks the batch creation flag or the serial number series, submission is refused. The message names the missing Item field, the item, and the Manufacturing Settings option `make_serial_no_batch_from_work_order` that can be disabled instead.

**Refused when**

- A needed Item setting is empty while creating serial numbers or batches from work orders is enabled

**Evidence** [work_order.py L1665–1679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1665-L1679) `WorkOrder.throw_missing_item_setting`

---

<a id="e-mfg-wo-324"></a>

### E-MFG-WO-324 · Creating job cards when a work order is submitted

`automation` · trigger `on_submit` · applies to Work Order, Job Card · confidence high

For every operation row, the operation quantity (its output quantity for semi finished goods, else the order quantity) is split by batch size and one job card is prepared for each positive split. When an operation got several cards, its planned span is widened to cover them all. The order's planned end date is then set to the latest planned end among the operations.

**Settings**

- Manufacturing Settings `disable_capacity_planning`: when off, cards are scheduled on workstation capacity

**Edge cases**

- An order without operations creates no cards.

**Evidence** [work_order.py L1575–1597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1575-L1597) `WorkOrder.create_job_card`; [work_order.py L4097–4101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4097-L4101) `get_operation_qty`

**Tests cited** `TestWorkOrder.test_capcity_planning_for_workstation`

---

<a id="e-mfg-wo-325"></a>

### E-MFG-WO-325 · Operation span covers all batch job cards

`calculation` · trigger `called-by:WorkOrder.create_job_card` · applies to Work Order · confidence high

With two or more job cards for one operation, the operation's planned start is the earliest card start and its planned end the latest card end, because batch cards can be scheduled out of order. The row is saved only if this differs from the last card's times.

**Evidence** [work_order.py L1600–1609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1600-L1609) `WorkOrder.set_batch_operation_time`

**Tests cited** `TestJobCard.test_batch_operation_spans_job_cards_scheduled_out_of_order`

---

<a id="e-mfg-wo-326"></a>

### E-MFG-WO-326 · Preparing and inserting a job card with capacity planning

`automation` · trigger `called-by:WorkOrder.create_job_card` · applies to Work Order, Job Card · confidence high

Tentative operation times are set and the job card is inserted. With capacity planning the status of the inserted card is then set to Open, so that its scheduled logs do not mark it as in progress. With capacity planning, the operation's planned start and end are replaced by the first and last scheduled time log of the card; if that end is more days after the order's planned start than the planning horizon, submission is refused, else the operation row is saved. Without capacity planning the tentative times are not saved on the operation row by this step, although they still feed the order's planned end date.

**Conditions**

- The horizon check applies only with capacity planning

**Settings**

- Manufacturing Settings `capacity_planning_for_days`: horizon; a default constant applies when zero

**Refused when**

- No time slot for the operation falls within the planning horizon; the user is told to increase it

**Porting notes**

- The most recent user message is removed before the refusal, to hide the card creation notice.

**Evidence** [work_order.py L1611–1635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1611-L1635) `WorkOrder.prepare_data_for_job_card`; [manufacturing_settings.py L87–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L87-L91) `get_capacity_planning_days`; [work_order.py L4248–4259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4248-L4259) `create_job_card`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-mfg-wo-327"></a>

### E-MFG-WO-327 · Tentative operation times follow the sequence

`calculation` · trigger `called-by:WorkOrder.prepare_data_for_job_card` · applies to Work Order · confidence high

The first operation starts at the order's planned start. An operation with the same sequence number as the previous row starts with it. A later sequence starts after the latest end of the previous sequence plus the minimum gap between operations; without sequence numbers it starts after the previous row plus that gap. The end is the start plus the operation's minutes.

**Settings**

- Manufacturing Settings `mins_between_operations`

**Refused when**

- The computed start equals the end, meaning the operation has no duration

**Edge cases**

- Later operations build on the earlier rows' times as already replaced by capacity scheduling.

**Formula**

end = start + time_in_mins

**Evidence** [work_order.py L1637–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1637-L1663) `WorkOrder.set_operation_start_end_time`; [manufacturing_settings.py L81–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L81-L84) `get_mins_between_operations`

---

<a id="e-mfg-wo-328"></a>

### E-MFG-WO-328 · Orders that cannot be cancelled

`validation` · trigger `on_cancel` · applies to Work Order, Stock Entry · confidence high

A Stopped order cannot be cancelled until resumed. An order with any submitted Stock Entry cannot be cancelled; the message names one such entry.

**Refused when**

- The order is Stopped
- A submitted stock entry exists for the order

**Evidence** [work_order.py L1681–1696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1681-L1696) `WorkOrder.validate_cancel`

---

<a id="e-mfg-wo-329"></a>

### E-MFG-WO-329 · Planned quantity of the finished item

`calculation` · trigger `on_submit` · applies to Work Order, Bin, Material Request · confidence high

The planned quantity of the production item in the target warehouse is recomputed and stored on its stock balance (Bin) when it differs. It sums, over submitted orders not Stopped, Completed or Closed, the positive remainder of quantity less produced less counted process loss. A linked Material Request then updates its requested quantity for that line. Orders tracking semi finished goods are skipped.

**Conditions**

- Also runs on cancel, close, stop, resume and after Manufacture entries

**Formula**

planned_qty = sum(qty - produced_qty - counted loss) where positive

**Evidence** [work_order.py L1698–1710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1698-L1710) `WorkOrder.update_planned_qty`; [stock_balance.py L258–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L258-L276) `get_planned_qty`; [stock_balance.py L279–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L279-L289) `update_bin_qty`

**Tests cited** `TestWorkOrder.test_planned_qty_leaves_out_process_loss`

---

<a id="e-mfg-wo-330"></a>

### E-MFG-WO-330 · Produced quantity on the production plan sub assembly row

`calculation` · trigger `called-by:WorkOrder.update_work_order_qty` · applies to Work Order, Production Plan · confidence high

The produced quantities of all submitted orders for the same plan sub assembly row are summed and written to that row (`wo_produced_qty`).

**Evidence** [work_order.py L1712–1732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1712-L1732) `WorkOrder.set_produced_qty_for_sub_assembly_item`

---

<a id="e-mfg-wo-331"></a>

### E-MFG-WO-331 · Ordered quantity on the production plan

`calculation` · trigger `on_submit` · applies to Work Order, Production Plan · confidence high

For an order tied to a plan item or sub assembly row, the quantities of all submitted orders of that row are summed and written as its ordered quantity; the plan item takes precedence when both are set. The plan then refreshes its status and stock balance quantities, including those of the order's required items, without permission checks.

**Conditions**

- Also runs on cancel and close

**Edge cases**

- Closed orders are submitted documents and so still count in the ordered quantity.

**Formula**

ordered_qty = sum(qty of submitted orders for the row)

**Evidence** [work_order.py L1734–1767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1734-L1767) `WorkOrder.update_ordered_qty`

---

<a id="e-mfg-wo-332"></a>

### E-MFG-WO-332 · Choosing how sales order lines receive work order quantity

`integration` · trigger `called-by:WorkOrder.on_submit` · applies to Work Order, Sales Order · confidence high

If the order's plan item has its own sales order, or the order has no plan, or the plan has no sales order references, only the order's own sales line is updated. Otherwise the quantity is allocated over the plan's references.

**Conditions**

- Runs on submit, cancel, close, quantity roll up and job card updates

**Edge cases**

- A sub assembly order of a plan with references has no plan item and also takes the plan reference path, where normally no reference matches.

**Evidence** [work_order.py L1769–1781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1769-L1781) `WorkOrder.update_work_order_qty_in_sales_orders`

---

<a id="e-mfg-wo-333"></a>

### E-MFG-WO-333 · Work order quantity written to a sales order line

`calculation` · trigger `called-by:WorkOrder.update_work_order_qty_in_sales_orders` · applies to Work Order, Sales Order · confidence medium

Orders with neither a sales order nor a sales line, and sub assembly orders, are skipped. The counted quantity of all submitted orders for the same sales order and line (same bundle item, or else same production item) is divided by a bundle divisor and rounded to the precision of `work_order_qty` on the line. The divisor is meant to be the total component quantity of the product bundle, but the bundle name is escaped into a quoted literal and then passed as a query parameter, which quotes it again; the lookup therefore normally finds no rows and the divisor stays 1.

**Edge cases**

- A bundle line receives the raw component quantity sum rather than the number of bundle sets.

**Open questions**

- The double escaping of the bundle name was established by reading the code, not by running it; decide whether a re-implementation should divide by the bundle component total as evidently intended.

**Formula**

work_order_qty = round(counted / bundle total)

**Evidence** [work_order.py L1783–1809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1783-L1809) `WorkOrder.update_work_order_qty_in_so`; [work_order.py L1811–1830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1811-L1830) `WorkOrder.get_work_order_qty_against_sales_order`; [database.py L284–288](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L284-L288) `Database.sql`; [database.py L262–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/mariadb/database.py#L262-L265) `MariaDBDatabase.escape`

**Tests cited** `TestWorkOrder.test_sales_order_row_work_order_qty_is_per_row`

---

<a id="e-mfg-wo-334"></a>

### E-MFG-WO-334 · Allocating work order quantity over combined sales order references

`calculation` · trigger `called-by:WorkOrder.update_work_order_qty_in_sales_orders` · applies to Work Order, Sales Order, Production Plan · confidence medium

The counted quantity of the plan item's submitted orders that are not Closed is distributed over the plan references matching the plan item's sales line, in order, each receiving at most its reference quantity. Each share, divided by the bundle divisor, is written to that sales line without rounding. The divisor lookup is written the same way as for a single sales line ([E-MFG-WO-333](/kb/rules/e-mfg-wo-3/#e-mfg-wo-333)), so for a bundle it normally stays 1.

**Edge cases**

- References receive zero once the quantity is exhausted.

**Open questions**

- Whether the bundle divisor is ever other than 1 depends on the double escaping described in [E-MFG-WO-333](/kb/rules/e-mfg-wo-3/#e-mfg-wo-333).

**Formula**

share = min(reference qty, remaining); remaining reduces by each share

**Evidence** [work_order.py L1832–1862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1832-L1862) `WorkOrder.update_work_order_qty_in_combined_so`; [work_order.py L1864–1879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1864-L1879) `WorkOrder.get_ordered_qty_of_plan_item`

---

<a id="e-mfg-wo-335"></a>

### E-MFG-WO-335 · Counted quantity of a production plan item

`calculation` · trigger `called-by:WorkOrder.update_work_order_qty_in_combined_so` · applies to Work Order, Production Plan · confidence high

The counted quantity is the sum of the good output counted by each submitted, not Closed Work Order of the same production plan item, using the same per order measure as the sales order limit; no orders give zero.

**Evidence** [work_order.py L1864–1879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1864-L1879) `WorkOrder.get_ordered_qty_of_plan_item`

---

<a id="e-mfg-wo-336"></a>

### E-MFG-WO-336 · Loading operations from the BOM

`automation` · trigger `api:WorkOrder.get_items_and_operations_from_bom` · applies to Work Order, BOM · confidence high

Existing operation rows are cleared. Nothing is loaded without a BOM, or for a single level order whose BOM has no operations. With multiple levels, the operations of every sub assembly BOM are taken, deepest levels first, then those of the top BOM, each BOM's rows in row order. All rows are renumbered from 1, set to Pending, their operating time computed and default warehouses applied.

**Conditions**

- Also called by production plans, sales orders and subcontracting inward orders when they create orders

**Evidence** [work_order.py L1922–1968](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1922-L1968) `WorkOrder.set_work_order_operations`; [bom.py L83–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L83-L93) `BOMTree.level_order_traversal`

**Tests cited** `TestWorkOrder.test_multi_level_operation_time_with_batch_size`

---

<a id="e-mfg-wo-337"></a>

### E-MFG-WO-337 · Per unit scaling of operation time and quantities across BOM levels

`calculation` · trigger `called-by:WorkOrder.set_work_order_operations` · applies to Work Order, BOM · confidence high

For each sub assembly BOM, the number of BOM runs per finished good is its exploded quantity divided by its good quantity (quantity less process loss, ignored for phantom BOMs), and the units of sub assembly per finished good are those runs times the BOM quantity (1 for the top BOM). A non fixed operation time is made per finished good: for operations that create cards by batch size or are costed on BOM quantity, and have a batch size, time times units divided by batch size; otherwise time times runs for a sub assembly, or time divided by BOM quantity for the top BOM. When semi finished goods are tracked, a missing sequence number takes the row number.

**Evidence** [work_order.py L1938–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1938-L1961) `WorkOrder.set_work_order_operations`; [work_order.py L3961–3965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3961-L3965) `get_operation_time_per_unit`; [bom.py L2688–2690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2688-L2690) `get_exploded_good_qty`; [bom.py L2683–2685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2683-L2685) `get_good_qty`

**Tests cited** `TestWorkOrder.test_multi_level_operation_time_includes_sub_assembly_process_loss`

---

<a id="e-mfg-wo-338"></a>

### E-MFG-WO-338 · Fields copied from BOM operations

`data-model` · trigger `called-by:WorkOrder.set_work_order_operations` · applies to Work Order, BOM · confidence high

Each operation row copies the BOM operation's operation, description, workstation and type, finished good, subcontracting flag, the three warehouses, the company currency hour rate as hour rate, time, source BOM and row, sub assembly BOM, batch size, sequence, fixed time, transfer and backflush flags, cost basis flag and inspection flag.

**Evidence** [work_order.py L1890–1920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1890-L1920) `WorkOrder.set_work_order_operations._get_operations`

---

<a id="e-mfg-wo-339"></a>

### E-MFG-WO-339 · Batch size of an operation in work order units

`calculation` · trigger `called-by:WorkOrder.set_work_order_operations` · applies to Work Order · confidence high

A semi finished goods operation with an output quantity keeps the BOM batch size. Otherwise the batch size is divided by the units of the BOM's item needed per finished good (1 for the top BOM), rounded to 9 decimals, and used only if it is a whole number; else the BOM batch size is kept.

**Formula**

batch = batch_size / units if whole, else batch_size

**Evidence** [work_order.py L1970–1978](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1970-L1978) `WorkOrder._operation_batch_size`

**Tests cited** `TestWorkOrder.test_sub_assembly_batch_job_cards_split_on_sub_assembly_qty`

---

<a id="e-mfg-wo-340"></a>

### E-MFG-WO-340 · Output quantity of an intermediate operation

`calculation` · trigger `called-by:WorkOrder.set_work_order_operations` · applies to Work Order · confidence high

An output quantity is set only for an operation with its own finished good, different from the production item, with a BOM finished good quantity. It is that quantity per finished good (multiplied by the level factor for sub assemblies, divided by the BOM quantity for the top BOM) times the order quantity, rounded to the precision of `output_qty`. Otherwise it is zero.

**Evidence** [work_order.py L1980–1989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1980-L1989) `WorkOrder._operation_output_qty`

**Tests cited** `TestWorkOrder.test_semi_fg_fractional_output_qty_completes_work_order`

---

<a id="e-mfg-wo-341"></a>

### E-MFG-WO-341 · Default warehouses of semi finished goods operations

`defaulting` · trigger `validate and WorkOrder.set_work_order_operations` · applies to Work Order · confidence high

For orders tracking semi finished goods, each operation without a source warehouse takes the order's source warehouse, and without a work in progress warehouse takes the order's. A missing output warehouse is the order's target warehouse for the last row and the order's source warehouse for earlier rows.

**Evidence** [work_order.py L1991–2005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1991-L2005) `WorkOrder.set_operation_warehouses`

---

<a id="e-mfg-wo-342"></a>

### E-MFG-WO-342 · Scaling operation time to the order quantity

`calculation` · trigger `called-by:WorkOrder.set_work_order_operations` · applies to Work Order · confidence high

After loading, each non fixed operation time is multiplied by the order quantity, with no rounding, and operating costs are recalculated.

**Formula**

time_in_mins = per unit time * qty

**Evidence** [work_order.py L2007–2012](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2007-L2012) `WorkOrder.calculate_time`

---

<a id="e-mfg-wo-343"></a>

### E-MFG-WO-343 · Holiday dates of a workstation

`data-model` · trigger `called-by:WorkOrder.get_holidays` · applies to Work Order, Workstation · confidence medium

This helper returns the dates of the workstation's holiday list in date order, without a row limit. No caller of this Work Order method was found in the application.

**Open questions**

- Capacity scheduling uses its own holiday lookup on the workstation; this method appears unused.

**Evidence** [work_order.py L2014–2034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2014-L2034) `WorkOrder.get_holidays`

---

<a id="e-mfg-wo-344"></a>

### E-MFG-WO-344 · Operation status from completed and lost quantity

`state` · trigger `called-by:JobCard.update_work_order_data` · applies to Work Order, Job Card · confidence high

For each operation, processed quantity is completed plus process loss, rounded to the precision of `completed_qty`. It is Pending when nothing is processed and the target (operation quantity less upstream loss) is nonzero, Work in Progress when below the target, and Completed when at or above the target: equal to the operation quantity, within the overproduction allowance, or between target and operation quantity. Above the allowance it is refused only for the operation being updated; other rows are marked Completed. When no operation is named, as in the data patch that recomputes statuses, nothing is refused.

**Settings**

- Manufacturing Settings `overproduction_percentage_for_work_order`

**Refused when**

- The processed quantity of the updated operation exceeds the operation quantity plus the allowance

**Formula**

max allowed = operation qty * (1 + percentage / 100)

**Evidence** [work_order.py L2036–2056](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2036-L2056) `WorkOrder.update_operation_status`; [job_card.py L1445–1449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1445-L1449) `JobCard.update_work_order_data`

**Tests cited** `TestJobCard.test_overproduction_of_operation_is_capped_across_job_cards`

---

<a id="e-mfg-wo-345"></a>

### E-MFG-WO-345 · Actual dates from operations

`calculation` · trigger `called-by:JobCard.update_work_order_data` · applies to Work Order · confidence high

With operations, the order's actual start is the earliest operation start and its actual end the latest operation end; a date with no operation values is left unchanged. The lead time is then derived.

**Edge cases**

- The method does not itself save these values for orders with operations; the caller saves the document.

**Evidence** [work_order.py L2058–2066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2058-L2066) `WorkOrder.set_actual_dates`; [work_order.py L2087–2087](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2087-L2087) `WorkOrder.set_actual_dates`

**Tests cited** `TestWorkOrder.test_actual_dates_recompute_on_cancellation`

---

<a id="e-mfg-wo-346"></a>

### E-MFG-WO-346 · Actual dates from stock entries for orders without operations

`calculation` · trigger `called-by:StockEntry.update_work_order` · applies to Work Order, Stock Entry · confidence high

Without operations, the actual start is the earliest posting date and time of the submitted transfer or Manufacture entries. The actual end is the latest one, only when the order is Completed, else empty. Lead time in minutes is computed when both exist, else zero, and the three values are written.

**Formula**

lead_time = hours(end - start) * 60

**Evidence** [work_order.py L2067–2085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2067-L2085) `WorkOrder.set_actual_dates`; [stock_entry.py L3885–3886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3885-L3886) `StockEntry.update_work_order`

**Tests cited** `TestWorkOrder.test_actual_dates_recompute_on_cancellation`

---

<a id="e-mfg-wo-347"></a>

### E-MFG-WO-347 · Lead time in minutes

`calculation` · trigger `called-by:WorkOrder.set_actual_dates` · applies to Work Order · confidence high

When both actual dates are present, lead time is their difference in hours times 60.

**Evidence** [work_order.py L2089–2091](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2089-L2091) `WorkOrder.set_lead_time`

---

<a id="e-mfg-wo-348"></a>

### E-MFG-WO-348 · The production item must be a usable, non template item

`validation` · trigger `validate` · applies to Work Order, Item · confidence high

A template item with variants cannot be manufactured. The item must also not be disabled, and its end of life date must be in the future: a date today or earlier is refused.

**Refused when**

- The production item is a template
- The item has reached its end of life
- The item is disabled

**Evidence** [work_order.py L2093–2098](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2093-L2098) `WorkOrder.validate_production_item`; [item.py L1559–1568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1559-L1568) `validate_end_of_life`

---

<a id="e-mfg-wo-349"></a>

### E-MFG-WO-349 · Quantity and batch size validation

`validation` · trigger `validate` · applies to Work Order · confidence high

The quantity must be greater than zero and the batch size not negative. For a whole number stock unit, the quantity rounded to its precision may differ from its integer part by no more than 0.0000001. For subcontracting inward orders, exceeding the maximum producible quantity only shows a warning.

**Refused when**

- The quantity is zero or negative
- The batch size is negative
- The quantity is a fraction for a whole number unit

**Evidence** [work_order.py L2100–2129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2100-L2129) `WorkOrder.validate_qty`

---

<a id="e-mfg-wo-350"></a>

### E-MFG-WO-350 · Material transfer basis on submission

`defaulting` · trigger `validate` · applies to Work Order · confidence high

Only when the document is submitted: an order without operations transfers materials against the Work Order, and an order with operations must have the transfer basis chosen. Drafts are not checked.

**Refused when**

- The transfer basis (`transfer_material_against`) is empty on submission

**Evidence** [work_order.py L2131–2141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2131-L2141) `WorkOrder.validate_transfer_against`

---

<a id="e-mfg-wo-351"></a>

### E-MFG-WO-351 · Operation batch size and time checks

`validation` · trigger `validate` · applies to Work Order · confidence high

An operation with no or non positive batch size gets 1. Each operation time must be greater than zero.

**Refused when**

- An operation has a time of zero or less

**Evidence** [work_order.py L2143–2149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2143-L2149) `WorkOrder.validate_operations`

---

<a id="e-mfg-wo-352"></a>

### E-MFG-WO-352 · Completion basis of a work order

`defaulting` · trigger `validate` · applies to Work Order · confidence high

The completion basis is taken from Manufacturing Settings, but is forced to manufactured quantity plus process loss when the order has operations or the setting is not Manufactured Qty.

**Settings**

- Manufacturing Settings `complete_work_order_based_on`

**Evidence** [work_order.py L2151–2155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2151-L2155) `WorkOrder.set_complete_work_order_based_on`

---

<a id="e-mfg-wo-353"></a>

### E-MFG-WO-353 · Refreshing required item quantities and reservations

`automation` · trigger `called-by:WorkOrder.update_status` · applies to Work Order · confidence high

Consumed quantity is recomputed for any document status, and reserved quantity is validated and inward order allocation updated. Only for submitted orders are returned quantities updated first, and transferred quantities and Bin reservations updated after consumption.

**Conditions**

- Also run by the stock entry ledger preview for orders that reserve stock

**Steps**

1. Returned quantities (submitted only).
2. Consumed quantities.
3. Transferred quantities and Bin reserved quantity (submitted only).
4. Reserved quantity check.
5. Inward order allocation.

**Evidence** [work_order.py L2157–2177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2157-L2177) `WorkOrder.update_required_items`

---

<a id="e-mfg-wo-354"></a>

### E-MFG-WO-354 · Reserved for production quantity in stock balances

`integration` · trigger `on_submit` · applies to Work Order, Bin · confidence high

For every required item with a source warehouse, the stock balance recalculates its reserved quantity for production from open work orders, then its production plan reservation and projected quantity.

**Conditions**

- Also on cancel, close and required item refresh

**Evidence** [work_order.py L2179–2184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2179-L2184) `WorkOrder.update_reserved_qty_for_production`; [bin.py L148–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L148-L164) `Bin.update_reserved_qty_for_production`

**Tests cited** `TestWorkOrder.test_reserved_qty_for_production_submit`, `TestWorkOrder.test_reserved_qty_for_production_cancel`

---

<a id="e-mfg-wo-355"></a>

### E-MFG-WO-355 · Fetching items and operations when the BOM or quantity changes

`automation` · trigger `api:WorkOrder.get_items_and_operations_from_bom` · applies to Work Order, BOM · confidence high

A missing target warehouse is defaulted, the source warehouse default applied, required items rebuilt and operations reloaded from the BOM. The result tells the form whether a scrap warehouse is mandatory, which is so when the BOM has a secondary item of type Scrap or valued at Valuation Rate.

**Conditions**

- The form calls it on a change of BOM, multi level option or quantity; on a BOM change outside inward orders it first clears the source warehouse

**Evidence** [work_order.py L2187–2195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2187-L2195) `WorkOrder.get_items_and_operations_from_bom`; [work_order.py L3710–3718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3710-L3718) `check_if_scrap_warehouse_mandatory`; [bom.py L1645–1649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1645-L1649) `BOM.has_scrap_items`; [work_order.js L660–678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L660-L678) `<module>`

---

<a id="e-mfg-wo-356"></a>

### E-MFG-WO-356 · Available stock shown on required items

`report` · trigger `called-by:WorkOrder.set_required_items` · applies to Work Order · confidence high

Each required row shows the actual quantity of its item in its source warehouse and in the order's work in progress warehouse, summed over all child warehouses for a group warehouse. The user needs read permission on Item.

**Evidence** [work_order.py L2197–2210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2197-L2210) `WorkOrder.set_available_qty`; [utils.py L248–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L248-L267) `get_latest_stock_qty_for_items`

---

<a id="e-mfg-wo-357"></a>

### E-MFG-WO-357 · Generating required items from the BOM

`calculation` · trigger `called-by:WorkOrder.validate` · applies to Work Order, BOM · confidence high

With a BOM and a quantity, the BOM items scaled to the order quantity (exploded when multi level is on) become the required rows, ordered by BOM row position, rows without one last. Each carries rate, amount as rate times quantity, operation (the single operation of the order when the item has none), unit, flags and operation row. Rows are cleared first unless only quantities are being reset. An empty project is filled from the item. Each appended row also gets a `source_warehouse` chosen as in [E-MFG-WO-358](/kb/rules/e-mfg-wo-3/#e-mfg-wo-358), including the override for items of an inward order that are not customer provided, and the available stock quantities of the rows are refreshed afterwards ([E-MFG-WO-356](/kb/rules/e-mfg-wo-3/#e-mfg-wo-356)). In quantity reset mode no rows are appended ([E-MFG-WO-359](/kb/rules/e-mfg-wo-3/#e-mfg-wo-359)).

**Edge cases**

- Without a BOM or with zero quantity, a full rebuild leaves no required rows.

**Evidence** [work_order.py L2212–2248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2212-L2248) `WorkOrder.set_required_items`; [work_order.py L2263–2276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2263-L2276) `WorkOrder.set_required_items`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-mfg-wo-358"></a>

### E-MFG-WO-358 · Source warehouse of generated required items

`defaulting` · trigger `called-by:WorkOrder.set_required_items` · applies to Work Order · confidence high

A row takes the BOM item's source warehouse, else the order's, else the item's default, else the item group default. The order's source warehouse overrides all when a caller asks to reset source warehouses, or when it is set and either the order is subcontracting inward or it differs from the BOM's default. In an inward order, items not customer provided use the item's default warehouse.

**Edge cases**

- When a source warehouse reset is requested while the order has no source warehouse, the row source is left blank.

**Evidence** [work_order.py L2233–2262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2233-L2262) `WorkOrder.set_required_items`; [work_order.py L2268–2271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2268-L2271) `WorkOrder.set_required_items`

**Tests cited** `TestWorkOrder.test_changed_header_source_warehouse_wins_over_bom_rows`

---

<a id="e-mfg-wo-359"></a>

### E-MFG-WO-359 · Resetting only quantities of existing required items

`calculation` · trigger `called-by:WorkOrder.validate` · applies to Work Order · confidence high

In quantity reset mode each existing row whose item is found in the BOM (by item and operation, item and operation row, or item alone) receives the BOM quantity; other rows keep theirs. Rows without an operation get the single operation, if the order has exactly one.

**Evidence** [work_order.py L2217–2232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2217-L2232) `WorkOrder.set_required_items`; [work_order.py L3939–3942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3939-L3942) `find_bom_item`

---

<a id="e-mfg-wo-360"></a>

### E-MFG-WO-360 · Detecting and completing hand edited required rows

`defaulting` · trigger `called-by:WorkOrder.validate` · applies to Work Order · confidence high

When editing is allowed, a saved row counts as edited if its item changed; a new row if it lacks a rate or item name or is not in the BOM. Edited rows get item details and a fresh rate, rounded to the rate precision. Details already fetched for a new item are not overwritten.

**Evidence** [work_order.py L2278–2291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2278-L2291) `WorkOrder.set_details_for_edited_items`; [work_order.py L3933–3936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3933-L3936) `is_edited_item`; [work_order.py L3921–3930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3921-L3930) `set_item_details`

---

<a id="e-mfg-wo-361"></a>

### E-MFG-WO-361 · Rate of a changed or substituted raw material

`calculation` · trigger `called-by:WorkOrder.set_details_for_edited_items, add_variant_item` · applies to Work Order, BOM · confidence high

The rate of an edited or variant raw material is obtained from the BOM's own raw material costing, asked for the order company, the item, the row's required quantity, its stock unit (conversion factor 1) and its source warehouse, with its missing-rate notice turned off. The costing method is the BOM field `rm_cost_as_per` (Valuation Rate when blank); a customer provided item costs zero. That routine divides by the BOM `conversion_rate` (1 when blank) and this helper multiplies by it again, so the result is in company currency.

**Edge cases**

- With the Price List method the price list rate is first multiplied by the price list conversion rate, and a missing price still raises an on-screen alert.

**Formula**

rate = BOM raw material rate (BOM currency) * conversion_rate

**Evidence** [work_order.py L3686–3700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3686-L3700) `get_raw_material_rate`; [bom.py L688–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L688-L726) `BOM.get_rm_rate`

---

<a id="e-mfg-wo-362"></a>

### E-MFG-WO-362 · Required item amounts

`calculation` · trigger `validate` · applies to Work Order · confidence high

Each required row's amount is rate times required quantity, rounded to the amount precision.

**Formula**

amount = round(rate * required_qty)

**Evidence** [work_order.py L2293–2295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2293-L2295) `WorkOrder.set_required_item_amounts`

**Tests cited** `TestWorkOrder.test_required_item_amount_follows_qty_change`

---

<a id="e-mfg-wo-363"></a>

### E-MFG-WO-363 · Transferred quantity per required row and reservation update

`calculation` · trigger `called-by:WorkOrder.update_required_items` · applies to Work Order, Stock Entry · confidence high

Unless transfer is skipped, net transfers are distributed over the required rows and written to each. When stock is reserved, the row's reservations receive the transferred quantity plus stock sent to subcontractors from the same item and warehouse; what reservations could not take stays available to other rows of that key. Then the order's transferred quantity is recomputed per item.

**Evidence** [work_order.py L2297–2325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2297-L2325) `WorkOrder.update_transferred_qty_for_required_items`

**Tests cited** `TestWorkOrder.test_stock_sent_to_subcontractor_is_not_reserved_again`

---

<a id="e-mfg-wo-364"></a>

### E-MFG-WO-364 · Distributing transfers over rows of the same item

`calculation` · trigger `called-by:WorkOrder.update_transferred_qty_for_required_items` · applies to Work Order · confidence high

Transfer totals arrive grouped by item, warehouse, operation row number and operation name, and each total is allocated only to required rows of that item; a total for an item with no required row is dropped. When the total carries an operation name, only the rows belonging to that operation are candidates (see [E-MFG-WO-423](/kb/rules/e-mfg-wo-4/#e-mfg-wo-423)), or all rows of the item if none belongs. Among the candidates, rows whose source warehouse equals the transfer warehouse are preferred, or all candidates if none matches. The total is split in proportion to required quantity with the last row taking the remainder, and the shares of all totals are added up per row, starting from zero for every row.

**Edge cases**

- If the total required quantity of the candidates is zero, the last candidate receives everything.
- No rounding is applied to the shares.
- A row that receives no transfer gets zero.

**Evidence** [work_order.py L3828–3853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3828-L3853) `distribute_transfers_over_rows`; [work_order.py L3856–3861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3856-L3861) `is_row_of_operation`; [work_order.py L3911–3918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3911-L3918) `split_item_qty`

**Tests cited** `TestWorkOrder.test_same_material_from_two_warehouses_keeps_its_rows`

---

<a id="e-mfg-wo-365"></a>

### E-MFG-WO-365 · Net transferred quantity by item

`calculation` · trigger `called-by:WorkOrder.refresh_material_transferred_for_manufacturing` · applies to Work Order, Stock Entry · confidence high

Stock quantity of submitted transfer rows of the order is summed per original item (or the item itself), leaving out corrective job card entries. Outward mode takes non return entries and all job card entries, job card returns counting negative. Return mode takes only returns without a job card, capped per item at what was transferred.

**Evidence** [work_order.py L2337–2368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2337-L2368) `WorkOrder._material_transfer_qty_by_item`; [work_order.py L2370–2382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2370-L2382) `WorkOrder._material_transfer_filter`; [work_order.py L2384–2386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2384-L2386) `WorkOrder._signed_transfer_qty`; [work_order.py L2388–2395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2388-L2395) `WorkOrder._cap_returned_qty_to_transferred`

**Tests cited** `TestWorkOrder.test_material_returns_net_off_transferred_materials`

---

<a id="e-mfg-wo-366"></a>

### E-MFG-WO-366 · Net transfers keyed by item, warehouse and operation

`calculation` · trigger `called-by:WorkOrder.update_transferred_qty_for_required_items` · applies to Work Order, Stock Entry · confidence high

The same outward transfer set is grouped by original item, warehouse and the job card's operation. The warehouse is the source warehouse for a normal row and the target warehouse for a job card return, so a return reduces the quantity of the warehouse it came from.

**Evidence** [work_order.py L2397–2435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2397-L2435) `WorkOrder._material_transfer_qty_by_item_warehouse_and_operation`

---

<a id="e-mfg-wo-367"></a>

### E-MFG-WO-367 · Returned quantity on required rows

`calculation` · trigger `called-by:WorkOrder.update_required_items` · applies to Work Order, Stock Entry · confidence high

Returned quantity per item (returns made without a job card) is split over the rows of that item in proportion to required quantity and written to each row.

**Evidence** [work_order.py L2547–2552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2547-L2552) `WorkOrder.update_returned_qty`; [work_order.py L3889–3897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3889-L3897) `distribute_over_rows`

---

<a id="e-mfg-wo-368"></a>

### E-MFG-WO-368 · Refreshing the transferred quantity: cases that use entry quantities

`calculation` · trigger `called-by:WorkOrder.refresh_material_transferred_for_manufacturing` · applies to Work Order, Stock Entry · confidence high

Orders skipping transfer, and orders with operations transferring against job cards, are left unchanged. If the finished quantities of the transfer entries sum to a nonzero value and no plain transfer entry (no job card, not return or additional) has a zero finished quantity, that sum is stored.

**Evidence** [work_order.py L2332–2335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2332-L2335) `WorkOrder.refresh_material_transferred_for_manufacturing`; [work_order.py L2440–2450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2440-L2450) `WorkOrder.recompute_material_transferred_for_manufacturing`; [work_order.py L2473–2485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2473-L2485) `WorkOrder._has_transfer_without_for_quantity`

---

<a id="e-mfg-wo-369"></a>

### E-MFG-WO-369 · Refreshing the transferred quantity from the least supplied material

`calculation` · trigger `called-by:WorkOrder.recompute_material_transferred_for_manufacturing` · applies to Work Order · confidence high

Otherwise the fraction transferred is computed for each item included in manufacturing with positive required quantity, and the smallest is applied to the order quantity, capped at the target quantity. The result is at least the finished quantity sum, rounded to the field precision. With no such item nothing is written.

**Formula**

value = round(max(min(min fraction * qty, target), sum of finished quantities))

**Evidence** [work_order.py L2452–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2452-L2471) `WorkOrder.recompute_material_transferred_for_manufacturing`

**Tests cited** `TestWorkOrder.test_work_order_material_transferred_qty_with_process_loss`

---

<a id="e-mfg-wo-370"></a>

### E-MFG-WO-370 · Applying transferred quantity to a row reservations

`calculation` · trigger `called-by:WorkOrder.update_transferred_qty_for_required_items` · applies to Work Order, Stock Reservation Entry · confidence high

The row's submitted reservations for its source warehouse are filled, serial and batch based ones first, then oldest. A Closed order also includes cancelled ones that had transfers. Each takes at most reserved less consumed; a serial and batch one takes only what matches. The unabsorbed quantity is returned.

**Edge cases**

- Once nothing is left to apply, the remaining reservations are set to a transferred quantity of zero, which reopens them; a reservation whose consumption exceeds its reserved quantity is left unchanged and the excess is added to the quantity still to apply.

**Evidence** [work_order.py L2489–2522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2489-L2522) `WorkOrder.update_qty_in_stock_reservation`; [work_order.py L2542–2545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2542-L2545) `WorkOrder.update_qty_in_stock_reservation`

**Tests cited** `TestWorkOrder.test_transfer_stays_on_the_oldest_reservation`, `TestWorkOrder.test_transfer_of_other_batch_keeps_reservation_open`

---
