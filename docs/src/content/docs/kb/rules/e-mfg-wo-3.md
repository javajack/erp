---
title: "E-MFG-WO: rules 241 to 360"
description: "Rule catalogue for Work orders and job cards, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Work orders and job cards](/kb/manufacturing/e-mfg-wo/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-mfg-wo-241"></a>

### E-MFG-WO-241 · Shape of a timer row

`report` · trigger `called-by:get_timer_rows` · applies to Job Card · confidence high

A timer row carries the card's name, status, document status, operation, workstation and For Quantity, plus elapsed seconds, whether it is running, the number of open logs, the assigned employees and the available timer action. The action is left empty for a user without write permission on the card.

**Evidence** [timer.py L199–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L199-L208) `JobCardTimer.as_list_row`; [timer.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L14-L14) `<module>`

---

<a id="e-mfg-wo-242"></a>

### E-MFG-WO-242 · Elapsed seconds and running flag of a timer row

`calculation` · trigger `called-by:JobCardTimer.as_list_row` · applies to Job Card · confidence high

Elapsed time is the logged minutes times 60 plus, for every open log, the seconds from its start until now, truncated to whole seconds. A card is shown as running when its last time log is open and it is not paused.

**Edge cases**

- Several operators working in parallel are each counted here, unlike the workstation time calculation, which counts overlapping work once.

**Formula**

elapsed = int(logged_minutes * 60 + sum(now - open start))

**Evidence** [timer.py L210–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L210-L213) `JobCardTimer.get_elapsed_seconds`; [timer.py L215–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L215-L216) `JobCardTimer.is_running`

---

<a id="e-mfg-wo-243"></a>

### E-MFG-WO-243 · When a timer row offers no action

`state` · trigger `called-by:JobCardTimer.as_list_row` · applies to Job Card · confidence high

No timer action is offered for a card that is not a draft, is subcontracted, belongs to a Closed or Stopped Work Order, has no remaining quantity, or is still waiting for materials. Quantity remains when For Quantity plus process loss is greater than the total completed quantity.

**Edge cases**

- The remaining quantity test adds the process loss to For Quantity, whereas the job card form compares For Quantity with completed quantity plus process loss.

**Open questions**

- Whether the difference from the form's remaining quantity test is intended was not established.

**Evidence** [timer.py L218–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L218-L225) `JobCardTimer.get_action`; [timer.py L234–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L234-L236) `JobCardTimer.has_remaining_qty`; [job_card.py L46–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L46-L46) `<module>`; [job_card.js L824–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L824-L828) `<module>`

**Tests cited** `TestJobCard.test_no_timer_action_when_work_order_closed_or_stopped`, `TestJobCard.test_job_card_timer_action_edge_cases`

---

<a id="e-mfg-wo-244"></a>

### E-MFG-WO-244 · Which timer action is offered: resume, start or pause

`state` · trigger `called-by:JobCardTimer.as_list_row` · applies to Job Card · confidence high

For an eligible card, a paused card offers resume. Otherwise start is offered if the card can be started. Failing that, pause is offered if the quantity yet to manufacture is above zero, and nothing is offered otherwise.

**Evidence** [timer.py L226–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L226-L232) `JobCardTimer.get_action`

**Tests cited** `TestJobCard.test_timer_action_follows_last_time_log`

---

<a id="e-mfg-wo-245"></a>

### E-MFG-WO-245 · Materials must be moved before a card can be timed

`validation` · trigger `called-by:JobCardTimer.get_action` · applies to Job Card · confidence high

Materials are treated as ready for a card that skips material transfer or is corrective. Any other card is ready only when no item row has transferred less than its required quantity.

**Evidence** [timer.py L238–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L238-L241) `JobCardTimer.materials_ready`; [timer.py L94–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L94-L96) `attach_timer_summary`

---

<a id="e-mfg-wo-246"></a>

### E-MFG-WO-246 · When a card can be started again

`state` · trigger `called-by:JobCardTimer.get_action` · applies to Job Card · confidence high

A card with no time log can always be started. A card with logs can be started again only if it has further cycles, meaning a pending quantity above zero or sub operations, and its last log is not open.

**Evidence** [timer.py L243–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L243-L247) `JobCardTimer.can_start`

---

<a id="e-mfg-wo-247"></a>

### E-MFG-WO-247 · Quantity yet to manufacture used by the timer

`calculation` · trigger `called-by:JobCardTimer.get_action` · applies to Job Card · confidence high

The quantity yet to manufacture is For Quantity less the processed quantity. Processed is the Manufactured Qty, or the Total Completed Qty when the manufactured quantity is zero or blank, plus the process loss.

**Formula**

for_quantity - ((manufactured_qty or total_completed_qty) + process_loss_qty)

**Evidence** [timer.py L249–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L249-L252) `JobCardTimer.qty_yet_to_manufacture`

---

<a id="e-mfg-wo-248"></a>

### E-MFG-WO-248 · Settings and derived values sent to the work order form

`data-model` · trigger `onload` · applies to Work Order · confidence high

When a Work Order is opened, the form receives these Manufacturing Settings: whether items and quantities may be edited, material consumption, the backflush basis, the work order overproduction percentage and the extra material transfer percentage. It also receives whether job cards can still be created, the target quantity of each operation, the process loss upstream of the finished good, and the Stock Settings flag for stock reservation. A `backflush_based_on` value on the BOM replaces the global backflush basis.

**Evidence** [work_order.py L208–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L208-L227) `WorkOrder.onload`

---

<a id="e-mfg-wo-249"></a>

### E-MFG-WO-249 · Target quantity of a work order

`calculation` · trigger `called-by:WorkOrder.get_status` · applies to Work Order · confidence high

The target quantity is the ordered quantity (`qty`). When the order is completed on the basis of Manufactured Qty, the recorded process loss quantity is added, so lost units must be made again.

**Formula**

target = qty + process_loss_qty when complete_work_order_based_on is Manufactured Qty, else qty

**Evidence** [work_order.py L229–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L229-L233) `WorkOrder.target_qty`

**Tests cited** `TestWorkOrder.test_work_order_completed_on_manufactured_qty_makes_lost_qty_again`

---

<a id="e-mfg-wo-250"></a>

### E-MFG-WO-250 · Required material quantity scaled up for the target quantity

`calculation` · trigger `called-by:WorkOrder.target_qty` · applies to Work Order, Stock Entry · confidence high

A required material quantity is scaled to the target quantity: the row quantity is increased in proportion to the extra quantity (target less ordered quantity). When there is extra, the result is rounded up for a stock unit that must be a whole number, after first rounding to 9 decimals to remove floating point noise. With no extra, the quantity is returned unrounded.

**Porting notes**

- It is used when computing allowed transfer quantities, material demand and pending rows of stock entries.

**Formula**

required_qty + required_qty * (target - qty) / qty

**Evidence** [work_order.py L235–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L235-L245) `WorkOrder.get_required_qty_for_target`; [stock_entry.py L6559–6564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6559-L6564) `ceil_qty_if_uom_has_whole_number`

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

`calculation` · trigger `onload` · applies to Work Order · confidence high

When no submitted stock entry has produced secondary items, the table is estimated from the BOM's secondary items. Each quantity is the BOM row quantity divided by the BOM quantity, times the ordered quantity. Each amount is the company currency cost (`base_cost`) scaled the same way and rounded to the precision of the amount field. Empty rows without an item code are dropped.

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

---

<a id="e-mfg-wo-254"></a>

### E-MFG-WO-254 · Whether job cards can still be created

`automation` · trigger `onload` · applies to Work Order · confidence high

The create job card button is offered when at least one operation still has quantity without a job card. For each operation the covered quantity is the sum, over draft and submitted job cards of this order, of For Quantity less Pending Qty. The open quantity is the operation's target quantity (its quantity less upstream process loss) minus the covered quantity, rounded to the precision of `completed_qty`, and it must be greater than zero.

**Evidence** [work_order.py L311–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L311-L331) `WorkOrder.show_create_job_card_button`; [work_order.py L4133–4138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4133-L4138) `get_operation_target_qty`

**Tests cited** `TestJobCard.test_semi_fg_pending_qty_is_left_to_another_job_card`

---

<a id="e-mfg-wo-255"></a>

### E-MFG-WO-255 · Sequence of work order validation

`validation` · trigger `validate` · applies to Work Order · confidence high

On each save a Work Order runs its checks and defaults in a fixed order: production item and BOM checks, the sales order check (skipped for subcontracting inward orders), warehouse defaults and company checks, operation resync from the BOM, operating cost, quantity, transfer basis and operation checks, status, then reservation and date checks. A header source warehouse is then copied to required rows lacking one, whole number units are enforced on required quantity, required items are rebuilt and amounts set, and the sequence and subcontracting inward checks run last.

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

`defaulting` · trigger `validate` · applies to Work Order · confidence medium

On a new Work Order, Reserve Stock is switched on when automatic stock reservation is enabled in Stock Settings. It runs after the flag has already been copied to the required rows during the same save.

**Open questions**

- Whether rows rebuilt after the flag copy carry the reservation flag on the first save was not established.

**Evidence** [work_order.py L431–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L431-L433) `WorkOrder.enable_auto_reserve_stock`; [work_order.py L358–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L358-L378) `WorkOrder.validate`

---

<a id="e-mfg-wo-262"></a>

### E-MFG-WO-262 · Operations inherit the skip transfer setting for semi finished goods

`defaulting` · trigger `called-by:WorkOrder.before_save` · applies to Work Order · confidence high

Before a Work Order that tracks semi finished goods is saved, every operation's skip material transfer flag is set to the order's skip transfer flag. Other orders are left unchanged.

**Evidence** [work_order.py L438–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L438-L443) `WorkOrder.set_skip_transfer_for_operations`; [work_order.py L435–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L435-L436) `WorkOrder.before_save`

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

**Evidence** [work_order.py L583–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L583-L594) `WorkOrder.sync_operations_with_bom`; [work_order.py L579–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L579-L581) `WorkOrder.reset_use_multi_level_bom`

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

**Refused when**

- The sales order is Closed or On Hold

**Edge cases**

- When the order comes from a material request of a production plan that names a main item, that main item is used instead of the production item for matching.

**Evidence** [work_order.py L642–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L642-L716) `WorkOrder.validate_sales_order`; [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `check_on_hold_or_closed_status`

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

`calculation` · trigger `validate` · applies to Work Order · confidence high

Planned and actual operating cost are the sums of the operation rows' costs. The total operating cost is the additional operating cost plus the actual cost, or the planned cost when the actual cost is zero, plus the corrective operation cost, rounded to the precision of `total_operating_cost`.

**Porting notes**

- It is also recalculated by job card updates and before building a job card Manufacture entry.

**Formula**

total = round(additional_operating_cost + (actual or planned) + corrective_operation_cost)

**Evidence** [work_order.py L784–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L784-L799) `WorkOrder.calculate_operating_cost`

**Tests cited** `TestWorkOrder.test_planned_operating_cost`

---

<a id="e-mfg-wo-282"></a>

### E-MFG-WO-282 · Cost of each operation row

`calculation` · trigger `called-by:WorkOrder.calculate_operating_cost` · applies to Work Order · confidence high

A row with a workstation takes the workstation's hour rate when it has none or when its rate is stale. Planned cost is the hour rate times the planned minutes divided by 60. Actual cost is the sum from the operation's job cards when there is one, else the hour rate times the actual operation minutes divided by 60. Each is rounded to its own field precision.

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

The sales quantity of the item is the stock quantity of its submitted sales lines plus its submitted packed item lines. The allowance percentage for sales orders is added, and the quantity already counted by other submitted work orders of the same item and sales order, excluding sub assembly orders, is deducted. The result is grossed up for the planned process loss, and the order quantity, rounded to its precision, may not exceed it.

**Settings**

- Manufacturing Settings `overproduction_percentage_for_sales_order`

**Refused when**

- The order quantity exceeds what the sales order still allows; the message names the item and the sales order quantity with its unit

**Formula**

max = (so_qty * (1 + percentage / 100) - counted) grossed up for loss; require round(qty) &lt;= round(max)

**Evidence** [work_order.py L859–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L859-L909) `WorkOrder.validate_work_order_against_so`

**Tests cited** `TestWorkOrder.test_over_production_for_sales_order`, `TestWorkOrder.test_sales_order_row_work_order_qty_is_per_row`

---

<a id="e-mfg-wo-286"></a>

### E-MFG-WO-286 · Quantity another work order counts against a sales order

`calculation` · trigger `called-by:WorkOrder.validate_work_order_against_so` · applies to Work Order, Sales Order · confidence high

A Closed order counts only its produced quantity. Any other order counts the larger of its produced quantity and its quantity less loss, where loss is the larger of the planned loss from its production plan item and the recorded loss. The recorded loss is ignored for orders completed on Manufactured Qty.

**Formula**

Closed: produced_qty; else max(produced_qty, qty - max(planned loss, recorded loss))

**Evidence** [work_order.py L3968–3975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3968-L3975) `qty_against_sales_order`; [work_order.py L3978–3979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3978-L3979) `counted_process_loss_qty`

**Tests cited** `TestWorkOrder.test_sales_order_work_order_qty_follows_recorded_process_loss`, `TestWorkOrder.test_sales_order_counts_planned_process_loss_from_production_plan`, `TestWorkOrder.test_closed_work_order_keeps_produced_qty_on_sales_order`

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

- It runs on stop, resume and close actions, after stock entry postings, from reservation quantity updates and from production plan updates

**Evidence** [work_order.py L918–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L918-L931) `WorkOrder.update_status`; [work_order.py L2327–2335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2327-L2335) `WorkOrder.refresh_material_transferred_for_manufacturing`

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

`state` · trigger `called-by:WorkOrder.validate` · applies to Work Order · confidence high

A draft order is Draft and a cancelled order is Cancelled. A submitted Closed order stays Closed, and Stopped is kept at this stage. Any other submitted order is Not Started, becomes In Process when material has been transferred or consumed, and Completed when produced quantity plus process loss, rounded to the produced quantity precision, reaches the target quantity.

**Formula**

Completed when round(round(produced_qty) + round(process_loss_qty)) &gt;= round(target_qty)

**Evidence** [work_order.py L940–965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L940-L965) `WorkOrder.get_status`; [work_order.py L1054–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1054-L1065) `WorkOrder._has_consumed_material`

**Tests cited** `TestWorkOrder.test_process_loss_completes_work_order_by_default`

---

<a id="e-mfg-wo-291"></a>

### E-MFG-WO-291 · Skip transfer and operation progress override the base status

`state` · trigger `called-by:WorkOrder.get_status` · applies to Work Order · confidence medium

If transfer is skipped, something has been produced, and produced plus loss is still below the target, the status becomes In Process. Then, for any status other than Completed, if any operation is not Pending the status becomes In Process. These overrides also apply to orders whose earlier status was Stopped, Cancelled or Draft.

**Open questions**

- Because a Stopped order with operations in progress is turned into In Process by this step, callers that pass Stopped explicitly avoid this computation; whether other paths can overwrite Stopped was not fully established.

**Evidence** [work_order.py L967–975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L967-L975) `WorkOrder.get_status`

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

`state` · trigger `called-by:WorkOrder.update_status` · applies to Work Order · confidence high

The computed status is saved only if it differs from the one in memory. The stored status is then read with a row lock, and the new value is written only if the stored one still equals the in memory status and is neither Stopped nor Closed.

**Porting notes**

- It relies on a database row lock held until the transaction ends. Reservation release for subcontract transfers and subcontracting order updates use the same method.

**Evidence** [work_order.py L986–994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L986-L994) `WorkOrder.refresh_status`

**Tests cited** `TestWorkOrder.test_subcontracting_refreshes_the_saved_work_order_status`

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

Manufactured quantity may not fall below the disassembled quantity. For an order from a production plan, the plan row limit is checked again with the process loss, and the plan's sub assembly produced quantity and status are updated. Sales order produced quantity is updated for orders linked to a sales line that are not sub assemblies. Finally, a nonzero additional transferred quantity is validated.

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

`state` · trigger `called-by:WorkOrder.update_work_order_qty` · applies to Work Order, Production Plan · confidence high

The process loss quantity is recomputed and written to the order. For a submitted order from a production plan, the plan row is locked first; if the new loss is smaller than the stored one, read with a lock, the plan quantity limit is checked again because replacement orders may already have used the recorded loss.

**Conditions**

- The plan locking applies only to submitted orders linked to a production plan

**Porting notes**

- The plan row is locked before the order row, and other writers must follow the same order to avoid deadlocks.

**Evidence** [work_order.py L1213–1227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1213-L1227) `WorkOrder.set_process_loss_qty`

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

The produced quantity of all submitted work orders for the same plan item is summed, or zero when the order is not tied to a plan item. The order's status is updated, and the Production Plan, with permission checks bypassed, updates its produced and pending quantities for that item.

**Evidence** [work_order.py L1252–1271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1252-L1271) `WorkOrder.update_production_plan_status`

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

`validation` · trigger `called-by:WorkOrder.before_submit` · applies to Work Order, Production Plan · confidence high

A plan referencing order must point to exactly one plan item or sub assembly row of its plan, which is locked. The maximum is the row's order quantity (grossed up for planned loss) plus the work order overproduction percentage, less what other submitted orders already commit, rounded up for whole number units and to the quantity precision. The order's committed quantity may not exceed it.

**Settings**

- Manufacturing Settings `overproduction_percentage_for_work_order`

**Refused when**

- The committed quantity exceeds what the plan row still allows
- The order references both a plan item and a sub assembly row
- The referenced plan row does not exist in the production plan

**Formula**

committed &lt;= round(order_qty * (1 + allowance / 100) - committed by others)

**Evidence** [work_order_quantities.py L19–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L19-L62) `ProductionPlanWorkOrderQuantities.validate_work_order`; [work_order_quantities.py L64–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L64-L98) `ProductionPlanWorkOrderQuantities.lock_plan_row`; [work_order.py L1287–1288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1287-L1288) `WorkOrder.before_submit`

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

Cancellation is refused for a Stopped order or when any submitted stock entry exists against it. Otherwise the status is set to Cancelled and the closing clean up runs.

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

Reservations are processed for the order and the status is recomputed. A cancelled or Closed order has its reservations cancelled. A submitted order takes over reservations from its production plan or subcontracting inward order when they exist, and otherwise creates new ones.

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

Tentative operation times are set and the job card is inserted. With capacity planning, the operation's planned start and end are replaced by the first and last scheduled time log of the card. If that end is more days after the order's planned start than the planning horizon, submission is refused; otherwise the operation row is saved.

**Conditions**

- The horizon check applies only with capacity planning

**Settings**

- Manufacturing Settings `capacity_planning_for_days`: horizon; a default constant applies when zero

**Refused when**

- No time slot for the operation falls within the planning horizon; the user is told to increase it

**Porting notes**

- The most recent user message is removed before the refusal, to hide the card creation notice.

**Evidence** [work_order.py L1611–1635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1611-L1635) `WorkOrder.prepare_data_for_job_card`; [manufacturing_settings.py L87–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L87-L91) `get_capacity_planning_days`; [work_order.py L4248–4259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4248-L4259) `create_job_card`

---

<a id="e-mfg-wo-327"></a>

### E-MFG-WO-327 · Tentative operation times follow the sequence

`calculation` · trigger `called-by:WorkOrder.prepare_data_for_job_card` · applies to Work Order · confidence high

The first operation starts at the order's planned start. An operation with the same sequence number as the previous row starts with it. A later sequence starts after the latest end of the previous sequence plus the minimum gap between operations; without sequence numbers it starts after the previous row plus that gap. The end is the start plus the operation's minutes.

**Settings**

- Manufacturing Settings `mins_between_operations`

**Refused when**

- The computed start equals the end, meaning the operation has no duration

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

**Evidence** [work_order.py L1769–1781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1769-L1781) `WorkOrder.update_work_order_qty_in_sales_orders`

---

<a id="e-mfg-wo-333"></a>

### E-MFG-WO-333 · Work order quantity written to a sales order line

`calculation` · trigger `called-by:WorkOrder.update_work_order_qty_in_sales_orders` · applies to Work Order, Sales Order · confidence high

Orders with neither a sales order nor a sales line, and sub assembly orders, are skipped. The counted quantity of all submitted orders for the same sales order and line (same bundle item, or else same production item) is divided by the total component quantity of the product bundle, taken as 1 when there is no bundle or the total is zero, and rounded to the precision of `work_order_qty` on the line.

**Formula**

work_order_qty = round(counted / bundle total)

**Evidence** [work_order.py L1783–1809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1783-L1809) `WorkOrder.update_work_order_qty_in_so`; [work_order.py L1811–1830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1811-L1830) `WorkOrder.get_work_order_qty_against_sales_order`

**Tests cited** `TestWorkOrder.test_sales_order_row_work_order_qty_is_per_row`

---

<a id="e-mfg-wo-334"></a>

### E-MFG-WO-334 · Allocating work order quantity over combined sales order references

`calculation` · trigger `called-by:WorkOrder.update_work_order_qty_in_sales_orders` · applies to Work Order, Sales Order, Production Plan · confidence high

The counted quantity of the plan item's submitted orders that are not Closed is distributed over the plan references matching the plan item's sales line, in order, each receiving at most its reference quantity. Each share, divided by the bundle component total (1 if none or zero), is written to that sales line without rounding.

**Edge cases**

- References receive zero once the quantity is exhausted.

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

For a sub assembly BOM the units needed per finished good are its exploded quantity divided by its good quantity (quantity less process loss, ignored for phantom BOMs). A non fixed operation time is first made per finished good: for batch based or BOM quantity costed operations with a batch size, time times units divided by batch size; otherwise time times that factor for sub assemblies, or time divided by BOM quantity for the top BOM. When semi finished goods are tracked, a missing sequence number takes the row number.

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

A semi finished goods operation with an output quantity keeps the BOM batch size. Otherwise the batch size is divided by the units needed per finished good, rounded to 9 decimals, and used only if it is a whole number; else the BOM batch size is kept.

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

`defaulting` · trigger `validate` · applies to Work Order · confidence high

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

For each operation, processed quantity is completed plus process loss, rounded to the precision of `completed_qty`. It is Pending when nothing is processed and the target (operation quantity less upstream loss) is nonzero, Work in Progress when below the target, and Completed when it equals the operation quantity or is within the overproduction allowance. Above the allowance it is refused only for the operation being updated; other rows are marked Completed.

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

With a BOM and a quantity, the BOM items scaled to the order quantity (exploded when multi level is on) become the required rows, ordered by BOM row position, rows without one last. Each carries rate, amount as rate times quantity, operation (the single operation of the order when the item has none), unit, flags and operation row. Rows are cleared first unless only quantities are being reset. An empty project is filled from the item.

**Edge cases**

- Without a BOM or with zero quantity, a full rebuild leaves no required rows.

**Evidence** [work_order.py L2212–2248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2212-L2248) `WorkOrder.set_required_items`; [work_order.py L2263–2276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2263-L2276) `WorkOrder.set_required_items`

---

<a id="e-mfg-wo-358"></a>

### E-MFG-WO-358 · Source warehouse of generated required items

`defaulting` · trigger `called-by:WorkOrder.set_required_items` · applies to Work Order · confidence high

A row takes the BOM item's source warehouse, else the order's, else the item's default, else the item group default. The order's source warehouse overrides all when a caller asks to reset source warehouses, or when it is set and either the order is subcontracting inward or it differs from the BOM's default. In an inward order, items not customer provided use the item's default warehouse.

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
