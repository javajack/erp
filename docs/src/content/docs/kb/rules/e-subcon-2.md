---
title: "E-SUBCON: rules 121 to 240"
description: "Rule catalogue for Subcontracting, part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Subcontracting](/kb/inventory/e-subcon/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-subcon-121"></a>

### E-SUBCON-121 · Inward order conversion factor from the sales order

`calculation` · trigger `before_validate` · applies to Subcontracting Inward Order · confidence high

Before validation, after the shared pre-validation, each line `subcontracting_conversion_factor` is set to the sales order row `stock_qty` divided by its `fg_item_qty`. Rows where either is zero keep their current value.

**Formula**

factor = stock_qty / fg_item_qty

**Evidence** [subcontracting_inward_order.py L75–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L75-L77) `SubcontractingInwardOrder.before_validate`; [subcontracting_inward_order.py L168–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L168-L181) `SubcontractingInwardOrder.set_subcontracting_conversion_factor`

---

<a id="e-subcon-122"></a>

### E-SUBCON-122 · Inward order validation sequence

`validation` · trigger `validate` · applies to Subcontracting Inward Order · confidence high

After the shared validation the order is refused when its sales order is Closed or On Hold. Then the customer provided flags are set, at least one customer material per finished good, the customer warehouse, the link to sales order rows and the service rows are checked, and missing values are filled.

**Refused when**

- The sales order is Closed or On Hold.

**Evidence** [subcontracting_inward_order.py L79–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L79-L87) `SubcontractingInwardOrder.validate`; [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `check_on_hold_or_closed_status`

---

<a id="e-subcon-123"></a>

### E-SUBCON-123 · Customer provided flag copied from the item

`defaulting` · trigger `validate` · applies to Subcontracting Inward Order · confidence high

Every received material row takes `is_customer_provided_item` from its raw material item master, overriding what was entered.

**Evidence** [subcontracting_inward_order.py L286–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L286-L290) `SubcontractingInwardOrder.set_is_customer_provided_item`

---

<a id="e-subcon-124"></a>

### E-SUBCON-124 · Each finished good needs a customer provided material

`validation` · trigger `validate` · applies to Subcontracting Inward Order · confidence high

For every line, at least one received material row whose `main_item_code` is the line item must be customer provided.

**Refused when**

- No customer provided raw material for a finished good.

**Evidence** [subcontracting_inward_order.py L275–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L275-L284) `SubcontractingInwardOrder.validate_customer_provided_items`

---

<a id="e-subcon-125"></a>

### E-SUBCON-125 · Customer warehouse must belong to the customer

`validation` · trigger `validate` · applies to Subcontracting Inward Order · confidence high

The `customer` recorded on the chosen `customer_warehouse` must equal the order customer.

**Refused when**

- The customer warehouse does not belong to the customer.

**Evidence** [subcontracting_inward_order.py L183–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L183-L189) `SubcontractingInwardOrder.validate_customer_warehouse`

---

<a id="e-subcon-126"></a>

### E-SUBCON-126 · Inward lines checked against sales order rows

`validation` · trigger `validate` · applies to Subcontracting Inward Order · confidence high

Each line linked by `sales_order_item` is checked against that Sales Order Item through the shared previous document validation; no field values are compared.

**Evidence** [subcontracting_inward_order.py L191–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L191-L200) `SubcontractingInwardOrder.validate_with_previous_doc`

---

<a id="e-subcon-127"></a>

### E-SUBCON-127 · Inward service lines rebuilt from order lines and sales order

`calculation` · trigger `validate` · applies to Subcontracting Inward Order · confidence high

Service rows whose `sales_order_item` no longer appears on any line are dropped. Each remaining one takes `uom` and `rate` from the sales order row, `fg_item_qty` equal to the line qty, `qty` equal to line qty times sales order `qty` / `fg_item_qty` rounded to its precision, and `amount` from the unrounded quantity times rate, rounded. A line without a service row is not refused here.

**Formula**

qty = item.qty * so.qty / so.fg_item_qty; amount = qty * rate

**Evidence** [subcontracting_inward_order.py L202–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L202-L225) `SubcontractingInwardOrder.validate_service_items`

---

<a id="e-subcon-128"></a>

### E-SUBCON-128 · Populating inward lines from service rows

`automation` · trigger `populate_items_table when a sales order is mapped` · applies to Subcontracting Inward Order · confidence high

Every service row must name a finished good. The quantity still open is the sales order row `stock_qty` minus `subcontracted_qty`; rows with exactly zero open are skipped. The finished good quantity is open qty divided by the factor `stock_qty` / `fg_item_qty`, rounded to the sales order quantity precision, and the service `qty` is open qty times sales order `qty` / `stock_qty`, with `amount` equal to qty times rate.

**Refused when**

- A service row has no finished good item.

**Formula**

fg_item_qty = available_qty / (stock_qty / fg_item_qty)

**Evidence** [subcontracting_inward_order.py L227–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L227-L273) `SubcontractingInwardOrder.populate_items_table`

---

<a id="e-subcon-129"></a>

### E-SUBCON-129 · Caller of the inward line population

`integration` · trigger `sales order to inward order mapping` · applies to Subcontracting Inward Order · confidence high

Mapping a sales order into an inward order calls `populate_items_table` after copying the service rows.

**Evidence** [sales_order.py L2590–2598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2590-L2598) `<module>`; [subcontracting_inward_order.py L227–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L227-L229) `SubcontractingInwardOrder.populate_items_table`

---

<a id="e-subcon-130"></a>

### E-SUBCON-130 · Inward order submit and cancel effects

`state` · trigger `on_submit, on_cancel` · applies to Subcontracting Inward Order · confidence high

Submitting and cancelling recompute progress and status and refresh the subcontracted quantity on the sales order. Cancelling also cancels the stock reservation entries of the order.

**Evidence** [subcontracting_inward_order.py L89–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L89-L91) `SubcontractingInwardOrder.on_submit`; [subcontracting_inward_order.py L93–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L93-L96) `SubcontractingInwardOrder.on_cancel`

---

<a id="e-subcon-131"></a>

### E-SUBCON-131 · Inward order progress percentages

`calculation` · trigger `update_status` · applies to Subcontracting Inward Order · confidence high

Material figures count only customer provided rows; usable received per row is capped at `required_qty`. `per_raw_material_received` = usable / required, `per_raw_material_returned` = returned / received, `per_produced` and `per_delivered` = produced or delivered over ordered qty, `per_process_loss` = loss over produced, `per_returned` = returned over delivered; all times 100 and rounded to 2 decimals. Returned, loss and return ratios are 0 when their denominator is zero; the other three are not guarded. All are stored directly.

**Formula**

per = round(numerator / denominator * 100, 2)

**Evidence** [subcontracting_inward_order.py L103–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L103-L137) `SubcontractingInwardOrder.update_status`

---

<a id="e-subcon-132"></a>

### E-SUBCON-132 · Inward order status derivation

`state` · trigger `update_status, called on submit, cancel, stock entry updates and manual close` · applies to Subcontracting Inward Order · confidence high

Without an explicit status: a cancelled order is Cancelled. A submitted order still in Draft becomes Open; otherwise Returned when `per_returned` is at least 100, else Delivered when `per_delivered` is, else Produced when `per_produced` is, else Ongoing when any customer material was received, else Open. A Closed order recomputed this way can leave Closed. The status is written only when it differs, and changing a Closed order first requires the sales order not to be Closed or On Hold.

**Refused when**

- The sales order is Closed or On Hold while a Closed order changes status.

**Evidence** [subcontracting_inward_order.py L98–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L98-L102) `SubcontractingInwardOrder.update_status`; [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `check_on_hold_or_closed_status`; [subcontracting_inward_controller.py L1330–1339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1330-L1339) `<module>`; [subcontracting_inward_order.py L128–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L128-L150) `SubcontractingInwardOrder.update_status`

---

<a id="e-subcon-133"></a>

### E-SUBCON-133 · Subcontracted quantity written back to the sales order

`posting` · trigger `on_submit and on_cancel` · applies to Subcontracting Inward Order · confidence high

For each line sales order row, the `qty` of all submitted inward order lines is summed and converted to stock units by the row `stock_qty` / `fg_item_qty`, stored as its `subcontracted_qty` by saving the sales order row. No submitted lines gives zero.

**Formula**

subcontracted_qty = sum(qty) * stock_qty / fg_item_qty

**Evidence** [subcontracting_inward_order.py L152–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L152-L166) `SubcontractingInwardOrder.update_subcontracted_quantity_in_so`

---

<a id="e-subcon-134"></a>

### E-SUBCON-134 · Work order creation from an inward order

`automation` · trigger `whitelisted make_work_order from the form` · applies to Subcontracting Inward Order · confidence high

A work order is created for each eligible production item; the names are listed in a message, and a notice says when none was created.

**Evidence** [subcontracting_inward_order.py L292–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L292-L307) `SubcontractingInwardOrder.make_work_order`; [subcontracting_inward_order.js L207–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.js#L207-L265) `<module>`

---

<a id="e-subcon-135"></a>

### E-SUBCON-135 · Production items and producible quantity

`calculation` · trigger `make_work_order` · applies to Subcontracting Inward Order · confidence high

Lines with `produced_qty` not below `qty` are skipped. For each other line the producible qty is the smallest, over its customer provided material rows with a required quantity, of (`received_qty` - `returned_qty` - `work_order_qty`) times line qty / `required_qty`, rounded to qty precision; floored to an integer for whole number units; and capped at `qty` - `produced_qty` - quantity pending on open work orders. The data carries the finished good, BOM, exploded items flag, customer warehouse as source, delivery warehouse as target, sales order project and `reserve_stock` 1.

**Edge cases**

- A line with no customer provided material row having a required quantity would leave nothing to take the minimum of.

**Formula**

qty = min(min over materials of (received - returned - work_order) * d.qty / required, d.qty - d.produced - pending)

**Evidence** [subcontracting_inward_order.py L309–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L309-L351) `SubcontractingInwardOrder.get_production_items`

---

<a id="e-subcon-136"></a>

### E-SUBCON-136 · Quantity pending on open work orders

`calculation` · trigger `get_production_items` · applies to Subcontracting Inward Order · confidence high

Per inward line the pending quantity is the sum over submitted work orders of this order, other than Completed or Closed ones, of `qty` - `produced_qty` - counted process loss.

**Formula**

pending = sum(qty - produced_qty - counted_process_loss_qty)

**Evidence** [subcontracting_inward_order.py L353–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L353-L371) `SubcontractingInwardOrder.get_pending_work_order_qty`

---

<a id="e-subcon-137"></a>

### E-SUBCON-137 · Work order insertion

`automation` · trigger `create_work_order` · applies to Subcontracting Inward Order · confidence high

Nothing is created when the quantity is not above zero. Otherwise operations and required items are set and the work order is inserted as a draft ignoring mandatory fields and validation. An over production error is swallowed and that item gets no work order.

**Evidence** [subcontracting_inward_order.py L373–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L373-L391) `SubcontractingInwardOrder.create_work_order`

---

<a id="e-subcon-138"></a>

### E-SUBCON-138 · Creation message lists documents

`report` · trigger `show_list_created_message` · applies to Subcontracting Inward Order · confidence high

Nothing is shown for an empty list; otherwise messages are unmuted and the created documents are listed as links.

**Evidence** [subcontracting_inward_order.py L393–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L393-L400) `SubcontractingInwardOrder.show_list_created_message`

---

<a id="e-subcon-139"></a>

### E-SUBCON-139 · Receiving customer material by stock entry

`integration` · trigger `whitelisted make_rm_stock_entry_inward from the form` · applies to Subcontracting Inward Order · confidence high

A submitted inward order is mapped to a Stock Entry with purpose Receive from Customer, linked to the order, one row per customer provided material with a `required_qty`, carrying `scio_detail`, item, target warehouse and unit. Child tables are not auto mapped; rows already on a supplied target are cleared first. A dictionary is returned when no target was given.

**Evidence** [subcontracting_inward_order.py L403–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L403-L458) `SubcontractingInwardOrder.make_rm_stock_entry_inward`

---

<a id="e-subcon-140"></a>

### E-SUBCON-140 · Quantity to receive from the customer

`calculation` · trigger `make_rm_stock_entry_inward` · applies to Subcontracting Inward Order · confidence high

The row quantity is `required_qty` - `received_qty` + `returned_qty` plus a process loss share, rounded to the required quantity precision and not below zero. The share is required qty times the line `process_loss_qty` divided by line `qty` times `conversion_factor`.

**Formula**

max(required - received + returned + required * process_loss / (qty * conversion_factor), 0)

**Evidence** [subcontracting_inward_order.py L404–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L404-L416) `SubcontractingInwardOrder.make_rm_stock_entry_inward.calculate_qty_as_per_bom`

---

<a id="e-subcon-141"></a>

### E-SUBCON-141 · Rows mapped when receiving material

`automation` · trigger `make_rm_stock_entry_inward postprocess` · applies to Subcontracting Inward Order · confidence high

Rows without a required quantity or not customer provided are skipped; a row is still added when the computed quantity is zero. The entry type is set from the purpose.

**Evidence** [subcontracting_inward_order.py L418–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L418-L437) `SubcontractingInwardOrder.make_rm_stock_entry_inward.postprocess`

---

<a id="e-subcon-142"></a>

### E-SUBCON-142 · Returning unused material to the customer

`integration` · trigger `whitelisted make_rm_return from the form` · applies to Subcontracting Inward Order · confidence high

A submitted order is mapped to a Stock Entry with purpose Return Raw Material to Customer, clearing any rows on a supplied target; a dictionary is returned when none was given.

**Evidence** [subcontracting_inward_order.py L461–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L461-L505) `SubcontractingInwardOrder.make_rm_return`

---

<a id="e-subcon-143"></a>

### E-SUBCON-143 · Material quantity available to return

`calculation` · trigger `make_rm_return postprocess` · applies to Subcontracting Inward Order · confidence high

For customer provided rows the quantity is `received_qty` - `work_order_qty` - `returned_qty`; rows at zero or below are skipped, and the row warehouse becomes the source warehouse.

**Formula**

qty = received_qty - work_order_qty - returned_qty

**Evidence** [subcontracting_inward_order.py L465–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L465-L484) `SubcontractingInwardOrder.make_rm_return.postprocess`

---

<a id="e-subcon-144"></a>

### E-SUBCON-144 · Delivery stock entry for an inward order

`integration` · trigger `whitelisted make_subcontracting_delivery from the form` · applies to Subcontracting Inward Order · confidence high

A submitted order is mapped to a Stock Entry with purpose Subcontracting Delivery, clearing rows of a supplied target first; without a target a dictionary is returned.

**Evidence** [subcontracting_inward_order.py L507–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L507-L582) `SubcontractingInwardOrder.make_subcontracting_delivery`

---

<a id="e-subcon-145"></a>

### E-SUBCON-145 · Finished goods quantity delivered

`calculation` · trigger `make_subcontracting_delivery postprocess` · applies to Subcontracting Inward Order · confidence high

Deliverable qty is `produced_qty` when Selling Settings `allow_delivery_of_overproduced_qty` is on, else the lower of `qty` and `produced_qty`, less `delivered_qty`. Negative lines are excluded entirely; positive ones are added from the line delivery warehouse, flagged as finished item.

**Settings**

- Selling Settings allow_delivery_of_overproduced_qty

**Formula**

qty = (allow_over ? produced : min(ordered, produced)) - delivered

**Evidence** [subcontracting_inward_order.py L512–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L512-L540) `SubcontractingInwardOrder.make_subcontracting_delivery.postprocess`

---

<a id="e-subcon-146"></a>

### E-SUBCON-146 · Secondary items added to a delivery

`calculation` · trigger `make_subcontracting_delivery postprocess` · applies to Subcontracting Inward Order · confidence high

When Selling Settings `deliver_secondary_items` is on, secondary rows whose `reference_name` is a line not excluded above (including lines with zero deliverable) are added with `produced_qty` - `delivered_qty` when positive, from their warehouse, with their secondary item type.

**Settings**

- Selling Settings deliver_secondary_items

**Evidence** [subcontracting_inward_order.py L519–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L519-L561) `SubcontractingInwardOrder.make_subcontracting_delivery.postprocess`

---

<a id="e-subcon-147"></a>

### E-SUBCON-147 · Return of delivered finished goods

`integration` · trigger `whitelisted make_subcontracting_return from the form` · applies to Subcontracting Inward Order · confidence high

A submitted order is mapped to a Stock Entry with purpose Subcontracting Return, mapping the order name into `subcontracting_inward_order`; rows of a supplied target are cleared and a dictionary is returned without a target.

**Evidence** [subcontracting_inward_order.py L584–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L584-L631) `SubcontractingInwardOrder.make_subcontracting_return`

---

<a id="e-subcon-148"></a>

### E-SUBCON-148 · Returnable finished goods and their account

`calculation` · trigger `make_subcontracting_return postprocess` · applies to Subcontracting Inward Order · confidence high

Each line with `delivered_qty` - `returned_qty` above zero is added as a finished item, with the expense account taken from its deliveries when they all used one.

**Formula**

qty = delivered_qty - returned_qty

**Evidence** [subcontracting_inward_order.py L589–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L589-L609) `SubcontractingInwardOrder.make_subcontracting_return.postprocess`

---

<a id="e-subcon-149"></a>

### E-SUBCON-149 · Difference account of past deliveries

`defaulting` · trigger `get_delivery_accounts during return mapping` · applies to Subcontracting Inward Order · confidence high

From submitted Subcontracting Delivery stock entries the distinct `expense_account` per line is collected; a line gets an account only when exactly one was used.

**Evidence** [subcontracting_inward_order.py L633–648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L633-L648) `SubcontractingInwardOrder.get_delivery_accounts`

---

<a id="e-subcon-150"></a>

### E-SUBCON-150 · Internal status update for inward orders

`integration` · trigger `set_subcontracting_inward_order_status from stock entries, sales order closing and the whitelisted method` · applies to Subcontracting Inward Order · confidence high

The order may be given by name and is loaded, then `update_status` runs with the given status, with no permission check here.

**Edge cases**

- Closing a sales order sets each of its submitted inward orders to Closed.

**Evidence** [subcontracting_inward_order.py L651–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L651-L655) `set_subcontracting_inward_order_status`; [sales_order.py L738–750](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L738-L750) `<module>`

---

<a id="e-subcon-151"></a>

### E-SUBCON-151 · Manual close and re-open of an inward order

`permission` · trigger `whitelisted update_subcontracting_inward_order_status` · applies to Subcontracting Inward Order · confidence high

The caller needs write permission, the order must be submitted, and the only status that may be set by hand is Closed; an empty status re-derives it.

**Refused when**

- The order is not submitted.
- A status other than Closed was given.

**Evidence** [subcontracting_inward_order.py L658–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L658-L670) `update_subcontracting_inward_order_status`

---

<a id="e-subcon-152"></a>

### E-SUBCON-152 · Inward order related documents

`report` · trigger `dashboard` · applies to Subcontracting Inward Order · confidence high

The dashboard links Stock Entry and Work Order records by `subcontracting_inward_order`.

**Evidence** [subcontracting_inward_order_dashboard.py L4–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order_dashboard.py#L4-L17) `get_data`

---

<a id="e-subcon-153"></a>

### E-SUBCON-153 · Produced and loss quantities on an inward line

`calculation` · trigger `update_manufacturing_qty_fields from the inward stock controller` · applies to Subcontracting Inward Order · confidence high

The line `produced_qty` and `process_loss_qty` are replaced by the sums over submitted work orders linked to it, written directly; with no such work order the sums are empty.

**Evidence** [subcontracting_inward_order_item.py L39–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_item/subcontracting_inward_order_item.py#L39-L52) `SubcontractingInwardOrderItem.update_manufacturing_qty_fields`; [subcontracting_inward_controller.py L753–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L753-L753) `<module>`

---

<a id="e-subcon-154"></a>

### E-SUBCON-154 · Subcontracting order settings passed to the form

`defaulting` · trigger `onload` · applies to Subcontracting Order · confidence high

Loading passes Buying Settings `over_transfer_allowance` and `backflush_raw_materials_of_subcontract_based_on`, and Stock Settings `over_delivery_receipt_allowance`. With `reserve_stock` on, it also passes the unreserved quantities when there are any and a flag when stock is still reserved.

**Settings**

- Buying Settings over_transfer_allowance
- Stock Settings over_delivery_receipt_allowance

**Evidence** [subcontracting_order.py L101–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L101-L120) `SubcontractingOrder.onload`; [stock_reservation_entry.py L1411–1420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1411-L1420) `has_reserved_stock`

---

<a id="e-subcon-155"></a>

### E-SUBCON-155 · Order conversion factor from the purchase order

`calculation` · trigger `before_validate` · applies to Subcontracting Order · confidence high

Before validation each line `subcontracting_conversion_factor` becomes its purchase order row `qty` / `fg_item_qty`; rows with zero finished good qty are not set.

**Formula**

factor = po.qty / po.fg_item_qty

**Evidence** [subcontracting_order.py L122–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L122-L124) `SubcontractingOrder.before_validate`; [subcontracting_order.py L161–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L161-L169) `SubcontractingOrder.get_purchase_order_items`; [subcontracting_order.py L171–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L171-L179) `SubcontractingOrder.set_subcontracting_conversion_factor`

---

<a id="e-subcon-156"></a>

### E-SUBCON-156 · Subcontracting order validation sequence

`validation` · trigger `validate` · applies to Subcontracting Order · confidence high

After the shared checks: stock quantities in whole number units must be whole, the purchase order, service rows, header and rows against the purchase order, supplied warehouses and additional cost accounts are checked, values are computed, rows are checked against the purchase order rows, the header default warehouse is re-derived, and `reserve_stock` is cleared if reservation is disabled.

**Settings**

- Stock Settings enable_stock_reservation

**Evidence** [subcontracting_order.py L126–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L126-L139) `SubcontractingOrder.validate`; [stock_reservation_entry.py L889–892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L889-L892) `clear_reserve_stock_if_disabled`

---

<a id="e-subcon-157"></a>

### E-SUBCON-157 · Order lines must keep the project of the purchase order row

`validation` · trigger `validate` · applies to Subcontracting Order · confidence high

Lines linked through `purchase_order_item` must match the `project` of that Purchase Order Item.

**Evidence** [subcontracting_order.py L150–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L150-L159) `SubcontractingOrder.validate_with_previous_doc`

---

<a id="e-subcon-158"></a>

### E-SUBCON-158 · Source purchase order must be usable

`validation` · trigger `validate` · applies to Subcontracting Order · confidence high

A purchase order is mandatory; when missing, the three row tables are cleared and it is refused. It must be subcontracted, not of the old flow, submitted, not Closed or On Hold, and `per_received` must not be exactly 100.

**Refused when**

- The purchase order is not configured for subcontracting.
- The purchase order has no service items (old flow).
- The purchase order is not submitted.
- The purchase order is Closed or On Hold.
- No more orders can be created because it is fully received.
- No purchase order selected.

**Evidence** [subcontracting_order.py L181–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L181-L207) `SubcontractingOrder.validate_purchase_order_for_subcontracting`

---

<a id="e-subcon-159"></a>

### E-SUBCON-159 · Service rows tied to finished good rows

`calculation` · trigger `validate` · applies to Subcontracting Order · confidence high

Service rows with no matching line by `purchase_order_item` are dropped. Every line needs a service row, service items must be non-stock, and each service row takes `qty` = line qty times `subcontracting_conversion_factor`, `fg_item_qty` = line qty, `amount` = qty times `rate`.

**Refused when**

- A finished good line has no service row.
- A service item is a stock item.

**Formula**

qty = item.qty * factor; amount = qty * rate

**Evidence** [subcontracting_order.py L209–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L209-L235) `SubcontractingOrder.validate_service_items`

---

<a id="e-subcon-160"></a>

### E-SUBCON-160 · Header must agree with the purchase order

`validation` · trigger `validate` · applies to Subcontracting Order · confidence high

`supplier` and `company` must equal those of the purchase order.

**Refused when**

- Supplier or company differs from the purchase order.

**Evidence** [subcontracting_order.py L237–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L237-L245) `SubcontractingOrder.validate_header_with_purchase_order`

---

<a id="e-subcon-161"></a>

### E-SUBCON-161 · Rows must agree with the purchase order

`validation` · trigger `validate` · applies to Subcontracting Order · confidence high

Each line must reference a purchase order row whose `fg_item` is the line item. Each service row must reference a row with the same item and the same `rate` at the rate precision.

**Refused when**

- A line item is not the finished good of the purchase order row.
- A service item or its rate differs from the purchase order.

**Evidence** [subcontracting_order.py L247–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L247-L270) `SubcontractingOrder.validate_rows_with_purchase_order`

---

<a id="e-subcon-162"></a>

### E-SUBCON-162 · Reserve warehouse cannot be the supplier warehouse

`validation` · trigger `validate` · applies to Subcontracting Order · confidence high

When a supplier warehouse is set, no supplied row may use it as `reserve_warehouse`.

**Refused when**

- Reserve warehouse equals supplier warehouse.

**Evidence** [subcontracting_order.py L272–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L272-L277) `SubcontractingOrder.validate_supplied_items`

---

<a id="e-subcon-163"></a>

### E-SUBCON-163 · Order costing sequence

`calculation` · trigger `set_missing_values from validate and line population` · applies to Subcontracting Order · confidence high

Service cost per unit is computed, then raw material cost per unit, then a provisional line `amount` of `qty` times raw material plus service cost per unit (used to apportion additional costs by amount), then additional costs, then final rates and totals.

**Evidence** [subcontracting_order.py L279–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L279-L287) `SubcontractingOrder.set_missing_values`

---

<a id="e-subcon-164"></a>

### E-SUBCON-164 · Service amounts in company currency

`calculation` · trigger `calculate_service_costs` · applies to Subcontracting Order · confidence high

Service rows are priced in the purchase order currency, so `base_rate` and `base_amount` are `rate` and `amount` times `conversion_rate` (1 when empty), rounded to field precision.

**Formula**

base = value * (conversion_rate or 1)

**Evidence** [subcontracting_order.py L289–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L289-L294) `SubcontractingOrder.set_service_item_base_amounts`

---

<a id="e-subcon-165"></a>

### E-SUBCON-165 · Service cost per finished unit

`calculation` · trigger `calculate_service_costs` · applies to Subcontracting Order · confidence high

Each line takes the `base_amount` of the service row with the same `purchase_order_item` (matched by key, not position) divided by line `qty`; zero quantity gives zero. When two service rows share the key only the last counts.

**Formula**

service_cost_per_qty = base_amount / qty

**Evidence** [subcontracting_order.py L296–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L296-L306) `SubcontractingOrder.calculate_service_costs`

---

<a id="e-subcon-166"></a>

### E-SUBCON-166 · Raw material cost per finished unit from the BOM

`calculation` · trigger `calculate_supplied_items_qty_and_amount` · applies to Subcontracting Order · confidence high

For each line, the sum of BOM item `base_rate` times `qty` is divided by the BOM `quantity` and rounded to the field precision.

**Formula**

rm_cost_per_qty = sum(base_rate * qty) / bom.quantity

**Evidence** [subcontracting_order.py L308–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L308-L312) `SubcontractingOrder.calculate_supplied_items_qty_and_amount`

---

<a id="e-subcon-167"></a>

### E-SUBCON-167 · Order line rate, amount and totals

`calculation` · trigger `calculate_items_qty_and_amount` · applies to Subcontracting Order · confidence high

Line `rate` = raw material + service + additional cost per unit (empty additional counts as zero), `amount` = `qty` times rate. `total_qty` and `total` sum the lines.

**Formula**

rate = rm_cost_per_qty + service_cost_per_qty + additional_cost_per_qty

**Evidence** [subcontracting_order.py L314–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L314-L323) `SubcontractingOrder.calculate_items_qty_and_amount`

---

<a id="e-subcon-168"></a>

### E-SUBCON-168 · Ordered quantity in stock bins

`posting` · trigger `update_ordered_qty_for_subcontracting from status updates and stock movements` · applies to Subcontracting Order · confidence high

For each distinct item and warehouse among the lines (optionally only given rows), stock items with a warehouse get the bin `ordered_qty` recalculated.

**Evidence** [subcontracting_order.py L325–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L325-L336) `SubcontractingOrder.update_ordered_qty_for_subcontracting`; [subcontracting_controller.py L1755–1756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1755-L1756) `<module>`

---

<a id="e-subcon-169"></a>

### E-SUBCON-169 · Reserved quantity for subcontracting in bins

`posting` · trigger `update_reserved_qty_for_subcontracting from status updates and stock movements` · applies to Subcontracting Order · confidence high

For each supplied row (optionally only those whose `reference_name` is a given line) with a raw material, the bin at `reserve_warehouse` recomputes its subcontracting reserved quantity.

**Evidence** [subcontracting_order.py L338–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L338-L345) `SubcontractingOrder.update_reserved_qty_for_subcontracting`

---

<a id="e-subcon-170"></a>

### E-SUBCON-170 · Work orders updated through job cards

`integration` · trigger `update_subcontracted_qty_in_work_orders from status updates` · applies to Subcontracting Order · confidence high

Lines with a `job_card` lead to the distinct work orders of those cards, each of which gets its subcontracted quantities recomputed.

**Evidence** [subcontracting_order.py L347–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L347-L355) `SubcontractingOrder.update_subcontracted_qty_in_work_orders`

---

<a id="e-subcon-171"></a>

### E-SUBCON-171 · Populating order lines from service rows

`automation` · trigger `populate_items_table when a purchase order is mapped` · applies to Subcontracting Order · confidence high

Each service row must name a finished good. Open qty is purchase order row `qty` less `subcontracted_qty`; zero is skipped. The service row takes that qty, the factor is `qty` / `fg_item_qty`, the line qty is open qty / factor rounded to purchase order precision, `amount` is open qty times `rate`. Lines carry the BOM, schedule date, material request links, sub assembly item and project, and values are then computed.

**Refused when**

- A service row has no finished good item.

**Formula**

line qty = (qty - subcontracted_qty) / (qty / fg_item_qty)

**Evidence** [subcontracting_order.py L357–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L357-L421) `SubcontractingOrder.populate_items_table`; [purchase_order.py L1150–1160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1150-L1160) `<module>`

---

<a id="e-subcon-172"></a>

### E-SUBCON-172 · Order status derivation

`state` · trigger `update_status on submit, cancel, stock entries, receipts and close` · applies to Subcontracting Order · confidence high

Without a given status: cancelled gives Cancelled; a submitted Draft becomes Open; else `per_received` at least 100 is Completed, above 0 Partially Received, otherwise the transfer status. A Closed order recomputed without status can leave Closed. Changing a Closed order requires the purchase order not to be Closed or On Hold.

**Refused when**

- The purchase order is Closed or On Hold while a Closed order changes status.

**Evidence** [subcontracting_order.py L423–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L423-L441) `SubcontractingOrder.update_status`; [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `check_on_hold_or_closed_status`; [stock_entry.py L6130–6143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6130-L6143) `<module>`

---

<a id="e-subcon-173"></a>

### E-SUBCON-173 · Side effects of an order status update

`posting` · trigger `update_status` · applies to Subcontracting Order · confidence high

The status is stored when changed. Setting Closed releases stock reservations. Requested quantities on linked material requests are always updated; unless bin updates are switched off (receipts do so), ordered and reserved bin quantities and work orders are also refreshed.

**Refused when**

- A linked material request is stopped or cancelled while submitting.

**Evidence** [subcontracting_order.py L438–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L438-L450) `SubcontractingOrder.update_status`; [subcontracting_receipt.py L294–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L294-L294) `SubcontractingReceipt.on_submit`; [subcontracting_controller.py L1961–1979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1961-L1979) `SubcontractingController.update_requested_qty`

---

<a id="e-subcon-174"></a>

### E-SUBCON-174 · Material transfer status across rows

`state` · trigger `get_transfer_status` · applies to Subcontracting Order · confidence high

Required and supplied quantities are totalled per raw material. Nothing supplied gives Open; if any material total supplied is below required at the supplied quantity precision, Partial Material Transferred; otherwise Material Transferred.

**Evidence** [subcontracting_order.py L452–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L452-L467) `SubcontractingOrder.get_transfer_status`

---

<a id="e-subcon-175"></a>

### E-SUBCON-175 · Order submit and cancel effects

`state` · trigger `on_submit, on_cancel` · applies to Subcontracting Order · confidence high

Both update status and the subcontracted quantity on the purchase order; submitting also makes raw material reservations.

**Evidence** [subcontracting_order.py L141–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L141-L148) `SubcontractingOrder.on_submit`

---

<a id="e-subcon-176"></a>

### E-SUBCON-176 · Subcontracted quantity written to the purchase order

`posting` · trigger `on_submit and on_cancel` · applies to Subcontracting Order · confidence high

For each linked purchase order row, service `qty` and `fg_item_qty` are summed over submitted orders. If the finished good sum reaches a positive purchase order `fg_item_qty` at its precision, `subcontracted_qty` is set to the full row `qty` to avoid rounding residue; otherwise to the summed qty (zero when none).

**Evidence** [subcontracting_order.py L469–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L469-L506) `SubcontractingOrder.update_subcontracted_quantity_in_po`

---

<a id="e-subcon-177"></a>

### E-SUBCON-177 · Raw material still at the supplier

`calculation` · trigger `get_raw_material_qty_at_supplier for return of components validation` · applies to Subcontracting Order · confidence high

Available material for this order alone is computed by the shared material ledger and totalled per raw material.

**Evidence** [subcontracting_order.py L508–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L508-L518) `SubcontractingOrder.get_raw_material_qty_at_supplier`; [stock_entry.py L1560–1570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1560-L1570) `<module>`

---

<a id="e-subcon-178"></a>

### E-SUBCON-178 · Reserving raw materials from the form

`permission` · trigger `whitelisted reserve_raw_materials` · applies to Subcontracting Order · confidence high

Write permission on the order is required before reservations are made.

**Evidence** [subcontracting_order.py L520–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L520-L523) `SubcontractingOrder.reserve_raw_materials`

---

<a id="e-subcon-179"></a>

### E-SUBCON-179 · Raw material reservation entries

`posting` · trigger `on_submit, reserve_raw_materials, stock entries` · applies to Subcontracting Order · confidence high

Only when `reserve_stock` is on. With an explicit list only those supplied rows are used, each with its `qty_to_reserve` and warehouse, otherwise all rows with `required_qty` from `reserve_warehouse`. A transfer stock entry adds source voucher and bundle details. A notice is shown when entries are created.

**Evidence** [subcontracting_order.py L525–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L525-L558) `SubcontractingOrder.make_raw_material_reservations`; [subcontracting_order.py L583–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L583-L591) `SubcontractingOrder.make_raw_material_reservations`; [stock_entry.py L3925–3945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3925-L3945) `<module>`

---

<a id="e-subcon-180"></a>

### E-SUBCON-180 · Reservation moved from a production plan

`posting` · trigger `make_raw_material_reservations for orders with a production plan` · applies to Subcontracting Order · confidence high

Without a stock entry source, when the line has a sub assembly item and the submitted plan item for that material and warehouse holds more reserved stock than the supplied row, the reservation is transferred from the Production Plan to the order instead of newly created.

**Evidence** [subcontracting_order.py L556–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L556-L586) `SubcontractingOrder.make_raw_material_reservations`

---

<a id="e-subcon-181"></a>

### E-SUBCON-181 · Unreserved quantity per supplied row

`calculation` · trigger `get_unreserved_qty on load` · applies to Subcontracting Order · confidence high

Held quantity is `reserved_qty` less delivered, transferred and consumed over the order reservations, ignoring ones created from a Stock Entry. Unreserved = `required_qty` - `total_supplied_qty` - held, rounded; only positive rows are reported.

**Formula**

unreserved = required_qty - total_supplied_qty - held

**Evidence** [subcontracting_order.py L593–623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L593-L623) `SubcontractingOrder.get_unreserved_qty`

---

<a id="e-subcon-182"></a>

### E-SUBCON-182 · Releasing reservations on close

`automation` · trigger `update_status to Closed` · applies to Subcontracting Order · confidence high

Reservations with transferred or consumed quantity are trimmed; all others are cancelled without notice.

**Evidence** [subcontracting_order.py L625–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L625-L636) `SubcontractingOrder.release_stock_reservations`

---

<a id="e-subcon-183"></a>

### E-SUBCON-183 · Trimming a partly used reservation

`posting` · trigger `release_unused_reserved_qty` · applies to Subcontracting Order · confidence high

`reserved_qty` is cut to delivered plus transferred plus consumed, batch and serial entry quantities are cut to their delivered quantity, and status, voucher reserved quantity, source reservation and bin are refreshed.

**Formula**

reserved_qty = delivered + transferred + consumed

**Evidence** [subcontracting_order.py L638–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L638-L653) `SubcontractingOrder.release_unused_reserved_qty`

---

<a id="e-subcon-184"></a>

### E-SUBCON-184 · Cancelling reservations from the form

`permission` · trigger `whitelisted cancel_stock_reservation_entries` · applies to Subcontracting Order · confidence high

Write permission is required, since method calls on a document only need read; then the reservations of the order, optionally a chosen list, are cancelled.

**Evidence** [subcontracting_order.py L655–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L655-L666) `SubcontractingOrder.cancel_stock_reservation_entries`

---

<a id="e-subcon-185"></a>

### E-SUBCON-185 · Subcontracted quantity on work order materials

`calculation` · trigger `update_subcontracted_qty, also a data patch` · applies to Subcontracting Order · confidence high

Over submitted orders linked by job card to the work order, each operation row and material totals `required_qty`, or `total_supplied_qty` for Closed orders. Work order rows sharing the operation and item split it in proportion to their `required_qty`; changed values are stored, then reserved production quantity and status are refreshed.

**Formula**

row = subcontracted * row.required_qty / sum(required_qty)

**Evidence** [subcontracting_order.py L669–708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L669-L708) `update_subcontracted_qty`

---

<a id="e-subcon-186"></a>

### E-SUBCON-186 · Receipt creation entry point

`integration` · trigger `whitelisted make_subcontracting_receipt from order and receipt forms` · applies to Subcontracting Order, Subcontracting Receipt · confidence high

Chosen lines with quantities are read from the request arguments and passed to the receipt mapping.

**Evidence** [subcontracting_order.py L711–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L711-L714) `make_subcontracting_receipt`; [subcontracting_order.js L700–710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L700-L710) `<module>`

---

<a id="e-subcon-187"></a>

### E-SUBCON-187 · Receipt mapping from an order

`automation` · trigger `get_mapped_subcontracting_receipt` · applies to Subcontracting Order, Subcontracting Receipt · confidence high

A submitted order is mapped to a receipt with its warehouses, lines (`subcontracting_order_item` links) and additional costs (`subcontracting_order_cost`), then additional costs are set. Without chosen lines only lines whose received quantity magnitude is below ordered are mapped; with chosen lines exactly those.

**Evidence** [subcontracting_order.py L729–779](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L729-L779) `get_mapped_subcontracting_receipt`

---

<a id="e-subcon-188"></a>

### E-SUBCON-188 · Receipt line quantities from the order line

`calculation` · trigger `update_item during mapping` · applies to Subcontracting Order, Subcontracting Receipt · confidence high

Qty is the chosen quantity, else order `qty` - `received_qty`; `received_qty` of the receipt equals it. When the BOM has a process loss percentage, loss is deducted from accepted qty. `amount` is the whole outstanding quantity times `rate`, not the chosen or net quantity.

**Formula**

qty = chosen or (ordered - received) - process_loss; amount = (ordered - received) * rate

**Evidence** [subcontracting_order.py L730–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L730-L741) `get_mapped_subcontracting_receipt.update_item`

---

<a id="e-subcon-189"></a>

### E-SUBCON-189 · Process loss quantity on a mapped receipt

`calculation` · trigger `get_mapped_process_loss_qty` · applies to Subcontracting Order, Subcontracting Receipt · confidence high

For units that may be fractional, loss = qty times percentage / 100 at field precision. For whole number units it is the rounded loss on the cumulative received quantity after this receipt less the rounded loss before it, so partial receipts together lose the BOM percentage.

**Formula**

round0((before + qty) * p / 100) - round0(before * p / 100)

**Evidence** [subcontracting_order.py L717–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L717-L726) `get_mapped_process_loss_qty`; [subcontracting_order.py L723–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L723-L724) `get_mapped_process_loss_qty.whole_loss_on`

---

<a id="e-subcon-190"></a>

### E-SUBCON-190 · Internal status update for subcontracting orders

`integration` · trigger `set_subcontracting_order_status from receipts, stock entries, purchase order closing and the whitelisted method` · applies to Subcontracting Order · confidence high

The order is loaded when given by name and `update_status` runs without a permission check, so stock users need no write access.

**Edge cases**

- Closing a purchase order sets its submitted subcontracting orders to Closed.

**Evidence** [subcontracting_order.py L782–786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L782-L786) `set_subcontracting_order_status`; [purchase_order.py L832–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L832-L845) `<module>`

---

<a id="e-subcon-191"></a>

### E-SUBCON-191 · Manual close and re-open of a subcontracting order

`permission` · trigger `whitelisted update_subcontracting_order_status` · applies to Subcontracting Order · confidence high

Only Closed (or empty, to re-derive) may be set; write permission is needed and the order must be submitted.

**Refused when**

- A status other than Closed was given.
- The order is not submitted.

**Evidence** [subcontracting_order.py L789–802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L789-L802) `update_subcontracting_order_status`

---

<a id="e-subcon-192"></a>

### E-SUBCON-192 · Subcontracting order related documents

`report` · trigger `dashboard` · applies to Subcontracting Order · confidence high

The dashboard links Subcontracting Receipt and Stock Entry by `subcontracting_order` and Stock Reservation Entry by `voucher_no`.

**Evidence** [subcontracting_order_dashboard.py L4–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order_dashboard.py#L4-L18) `get_data`

---

<a id="e-subcon-193"></a>

### E-SUBCON-193 · Receipt updates the order received quantity

`integration` · trigger `__init__ status updater, applied on submit and cancel` · applies to Subcontracting Receipt · confidence high

The receipt `received_qty` rolls into the order line `received_qty` against its `qty`, and the order `per_received`, with over receipt treated as a receipt overflow.

**Evidence** [subcontracting_receipt.py L110–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L110-L125) `SubcontractingReceipt.__init__`

---

<a id="e-subcon-194"></a>

### E-SUBCON-194 · Receipt load flags

`defaulting` · trigger `onload` · applies to Subcontracting Receipt · confidence high

The form receives Buying Settings `backflush_raw_materials_of_subcontract_based_on`. For a submitted receipt it also receives whether inspection is allowed afterwards, and for non-returns whether rejected quantity remains to return.

**Settings**

- Stock Settings allow_to_make_quality_inspection_after_purchase_or_delivery

**Evidence** [subcontracting_receipt.py L127–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L127-L141) `SubcontractingReceipt.onload`

---

<a id="e-subcon-195"></a>

### E-SUBCON-195 · Whether rejected quantity is left to return

`calculation` · trigger `has_rejected_qty_to_return` · applies to Subcontracting Receipt · confidence high

For rows with `rejected_qty`, the quantity of submitted returns taken from the rejected warehouse (negative) is added; any row still above zero at its precision answers yes.

**Formula**

rejected_qty + sum(returned qty) &gt; 0

**Evidence** [subcontracting_receipt.py L143–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L143-L164) `SubcontractingReceipt.has_rejected_qty_to_return`

---

<a id="e-subcon-196"></a>

### E-SUBCON-196 · Receipt preparation before validation

`defaulting` · trigger `before_validate` · applies to Subcontracting Receipt · confidence high

Inventory dimension values of supplied rows are remembered, shared preparation runs, item quantities are checked, BOMs and received quantities are set, then accounting defaults.

**Evidence** [subcontracting_receipt.py L166–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L166-L172) `SubcontractingReceipt.before_validate`

---

<a id="e-subcon-197"></a>

### E-SUBCON-197 · Receipt accounting defaults

`defaulting` · trigger `before_validate and after auto secondary items` · applies to Subcontracting Receipt · confidence high

Cost centres are filled; with a company, its `default_expense_account` feeds the service and subcontracted item expense account defaults.

**Evidence** [subcontracting_receipt.py L174–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L174-L182) `SubcontractingReceipt.set_items_accounting_defaults`

---

<a id="e-subcon-198"></a>

### E-SUBCON-198 · Receipt validation: supplied rows, dates and return independent checks

`validation` · trigger `validate` · applies to Subcontracting Receipt · confidence high

Supplied rows are reset first and posting time checked. Non-returns also check inspection, that purchase orders share terms, additional cost accounts and repeated order costs. The posting date may not be in the future.

**Refused when**

- Posting date is in the future.

**Evidence** [subcontracting_receipt.py L184–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L184-L196) `SubcontractingReceipt.validate`

---

<a id="e-subcon-199"></a>

### E-SUBCON-199 · Receipt validation: secondary items and submit checks

`automation` · trigger `validate` · applies to Subcontracting Receipt · confidence high

Rows other than secondary ones must have whole stock quantities where the unit requires. Values are computed; a new document being saved or submitted outside tests then gets secondary items with rates, with defaults and item checks re-run. Previous document, return and return warehouse checks follow. On submit, returned materials, secondary items and accepted and rejected warehouses are checked; header warehouses are re-derived, current stock fetched, supplied row defaults set, mandatory inventory dimensions and putaway capacity checked.

**Evidence** [subcontracting_receipt.py L197–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L197-L239) `SubcontractingReceipt.validate`

---

<a id="e-subcon-200"></a>

### E-SUBCON-200 · Stock movements implied by a receipt

`calculation` · trigger `get_stock_movements` · applies to Subcontracting Receipt · confidence high

Supplied materials leave the supplier warehouse as negative `consumed_qty`; each line adds `qty` to its warehouse and `rejected_qty` to the rejected warehouse, multiplied by `conversion_factor`.

**Evidence** [subcontracting_receipt.py L241–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L241-L250) `SubcontractingReceipt.get_stock_movements`

---

<a id="e-subcon-201"></a>

### E-SUBCON-201 · Orders on one receipt must share commercial terms

`validation` · trigger `validate for non-returns` · applies to Subcontracting Receipt · confidence high

With two or more purchase orders, their currency, tax terms and header discount must be identical, because one purchase receipt carries one set.

**Refused when**

- Purchase orders with different terms cannot be combined.

**Evidence** [subcontracting_receipt.py L252–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L252-L254) `SubcontractingReceipt.validate_purchase_orders_share_terms`; [subcontracting_receipt.py L2029–2031](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L2029-L2031) `can_combine_purchase_orders`; [subcontracting_receipt.py L2034–2050](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L2034-L2050) `get_purchase_order_terms`

---

<a id="e-subcon-202"></a>

### E-SUBCON-202 · Return uses the original supplier warehouse

`validation` · trigger `validate` · applies to Subcontracting Receipt · confidence high

A return against another receipt must have the same `supplier_warehouse` as that receipt.

**Refused when**

- Supplier warehouse differs from the original receipt.

**Evidence** [subcontracting_receipt.py L256–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L256-L269) `SubcontractingReceipt.validate_return_supplier_warehouse`

---

<a id="e-subcon-203"></a>

### E-SUBCON-203 · Receipt lines checked against order and purchase order rows

`validation` · trigger `validate` · applies to Subcontracting Receipt · confidence high

Lines must match the `project` of their Subcontracting Order Item and Purchase Order Item; several lines may point at the same source row.

**Evidence** [subcontracting_receipt.py L271–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L271-L287) `SubcontractingReceipt.validate_with_previous_doc`

---

<a id="e-subcon-204"></a>

### E-SUBCON-204 · Receipt submission sequence

`posting` · trigger `on_submit` · applies to Subcontracting Receipt · confidence high

Closed or on hold orders are refused for non-returns, BOM quantities checked, order received quantities and status updated (without bin refresh), return and legacy serial or batch bundles made, returned serials validated, reservations updated, stock ledger posted, then consumed quantities set on the order, consumed batches validated, general ledger entries made, reposting queued, status updated, purchase receipt auto created, job cards and production plan updated.

**Evidence** [subcontracting_receipt.py L289–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L289-L311) `SubcontractingReceipt.on_submit`

---

<a id="e-subcon-205"></a>

### E-SUBCON-205 · Consumed batches validated after posting

`validation` · trigger `on_submit` · applies to Subcontracting Receipt · confidence high

Supplied rows pick up bundles stored by the ledger, then the outward batches are checked on `consumed_qty`, without an expiry check.

**Evidence** [subcontracting_receipt.py L313–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L313-L327) `SubcontractingReceipt.validate_consumed_batches`

---

<a id="e-subcon-206"></a>

### E-SUBCON-206 · Bundles built on save

`automation` · trigger `on_update` · applies to Subcontracting Receipt · confidence high

For item and supplied tables that have rows, serial and batch bundles are set.

**Evidence** [subcontracting_receipt.py L329–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L329-L332) `SubcontractingReceipt.on_update`

---

<a id="e-subcon-207"></a>

### E-SUBCON-207 · Receipt cancellation sequence

`posting` · trigger `on_cancel` · applies to Subcontracting Receipt · confidence high

Linked ledger, repost, bundle and inspection records are ignored for link checks. Closed orders block non-returns; order quantities, consumption and status are recomputed, stock ledger and reservations reversed, ledger entries cancelled and reposted, status set, auto batches deleted, job cards and production plan updated.

**Evidence** [subcontracting_receipt.py L334–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L334-L354) `SubcontractingReceipt.on_cancel`

---

<a id="e-subcon-208"></a>

### E-SUBCON-208 · Resetting raw materials

`automation` · trigger `whitelisted reset_raw_materials from the form` · applies to Subcontracting Receipt · confidence high

Supplied rows are emptied, a reset flag is set and raw materials are rebuilt.

**Evidence** [subcontracting_receipt.py L356–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L356-L360) `SubcontractingReceipt.reset_raw_materials`; [subcontracting_receipt.js L381–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L381-L398) `<module>`

---

<a id="e-subcon-209"></a>

### E-SUBCON-209 · Closed order blocks receipt submit and cancel

`validation` · trigger `on_submit, on_cancel` · applies to Subcontracting Receipt · confidence high

Unless it is a return, any linked Subcontracting Order that is Closed or On Hold refuses the action.

**Refused when**

- A linked order is Closed or On Hold.

**Evidence** [subcontracting_receipt.py L362–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L362-L366) `SubcontractingReceipt.validate_closed_subcontracting_order`; [stock_controller.py L2859–2884](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2859-L2884) `StockController.check_for_on_hold_or_closed_status`

---

<a id="e-subcon-210"></a>

### E-SUBCON-210 · Production plan received quantity

`integration` · trigger `on_submit, on_cancel` · applies to Subcontracting Receipt · confidence high

The distinct order lines of the receipt are passed to the production plan to refresh subcontracted received quantities.

**Evidence** [subcontracting_receipt.py L368–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L368-L375) `SubcontractingReceipt.update_production_plan_received_qty`

---

<a id="e-subcon-211"></a>

### E-SUBCON-211 · Job card manufactured quantity

`integration` · trigger `on_submit, on_cancel` · applies to Subcontracting Receipt · confidence high

Each line with a `job_card` makes that card recompute its manufactured quantity, which for subcontracted cards sums submitted receipt line quantities.

**Evidence** [subcontracting_receipt.py L377–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L377-L381) `SubcontractingReceipt.update_job_card`; [job_card.py L325–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L325-L345) `JobCard.set_manufactured_qty`

---

<a id="e-subcon-212"></a>

### E-SUBCON-212 · Service expense account default

`defaulting` · trigger `set_items_accounting_defaults` · applies to Subcontracting Receipt · confidence high

A row without `service_expense_account` takes the expense account of the purchase order service item from item, item group or brand defaults (the first of those that exists), else the company default.

**Evidence** [subcontracting_receipt.py L383–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L383-L400) `SubcontractingReceipt.set_service_expense_account`

---

<a id="e-subcon-213"></a>

### E-SUBCON-213 · Finished good expense account default

`defaulting` · trigger `set_items_accounting_defaults` · applies to Subcontracting Receipt · confidence high

A row without `expense_account` takes it from the first existing item, item group or brand default of its item, else the company default.

**Evidence** [subcontracting_receipt.py L402–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L402-L414) `SubcontractingReceipt.set_expense_account_for_subcontracted_items`

---

<a id="e-subcon-214"></a>

### E-SUBCON-214 · Received quantity of a job card

`calculation` · trigger `get_manufactured_qty` · applies to Subcontracting Receipt · confidence high

Sums `qty` of submitted receipt lines of a job card, zero when none; no caller was found in the application.

**Evidence** [subcontracting_receipt.py L416–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L416-L425) `SubcontractingReceipt.get_manufactured_qty`

---

<a id="e-subcon-215"></a>

### E-SUBCON-215 · A receipt line needs accepted or rejected quantity

`validation` · trigger `before_validate` · applies to Subcontracting Receipt · confidence high

Except secondary rows, a line cannot have both `qty` and `rejected_qty` empty.

**Refused when**

- Accepted and rejected quantity are both zero.

**Evidence** [subcontracting_receipt.py L427–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L427-L438) `SubcontractingReceipt.validate_items_qty`

---

<a id="e-subcon-216"></a>

### E-SUBCON-216 · BOM copied onto receipt lines

`defaulting` · trigger `before_validate` · applies to Subcontracting Receipt · confidence high

A line without `bom` takes it from the original receipt row for returns, otherwise from its subcontracting order line.

**Evidence** [subcontracting_receipt.py L440–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L440-L456) `SubcontractingReceipt.set_items_bom`

---

<a id="e-subcon-217"></a>

### E-SUBCON-217 · Received quantity includes rejects and loss

`calculation` · trigger `before_validate` · applies to Subcontracting Receipt · confidence high

For lines with a BOM, `received_qty` is set to `qty` + `rejected_qty` + `process_loss_qty`, before materials are built from it.

**Formula**

received_qty = qty + rejected_qty + process_loss_qty

**Evidence** [subcontracting_receipt.py L458–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L458-L462) `SubcontractingReceipt.set_items_received_qty`; [subcontracting_controller.py L1929–1931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1929-L1931) `SubcontractingController.get_qty_for_costing`

---

<a id="e-subcon-218"></a>

### E-SUBCON-218 · Cost centre of receipt lines

`defaulting` · trigger `set_items_accounting_defaults` · applies to Subcontracting Receipt · confidence high

With a company, lines without a cost centre take the company `cost_center`.

**Evidence** [subcontracting_receipt.py L464–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L464-L470) `SubcontractingReceipt.set_items_cost_center`

---

<a id="e-subcon-219"></a>

### E-SUBCON-219 · Cost centre and expense account of consumed materials

`defaulting` · trigger `validate` · applies to Subcontracting Receipt · confidence high

Supplied rows without a cost centre take the default from project and item, item group and brand defaults; rows without an expense account take the account from those defaults with the company default expense account as the base.

**Evidence** [subcontracting_receipt.py L472–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L472-L481) `SubcontractingReceipt.set_supplied_items_cost_center`; [subcontracting_receipt.py L499–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L499-L513) `SubcontractingReceipt.set_supplied_items_expense_account`

---

<a id="e-subcon-220"></a>

### E-SUBCON-220 · Inventory dimensions survive rebuilding of materials

`automation` · trigger `before_validate and validate` · applies to Subcontracting Receipt · confidence high

Before rows are rebuilt, each inventory dimension value is stored keyed by line, material, finished item, batch and serial; afterwards matching supplied rows get the value back.

**Evidence** [subcontracting_receipt.py L515–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L515-L526) `SubcontractingReceipt.save_inventory_dimensions`; [subcontracting_receipt.py L483–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L483-L497) `SubcontractingReceipt.set_supplied_items_inventory_dimensions`

---

<a id="e-subcon-221"></a>

### E-SUBCON-221 · Supplied rows rebuilt under BOM consumption

`automation` · trigger `validate` · applies to Subcontracting Receipt · confidence high

When Buying Settings consumption basis is BOM and rows exist, rows without any bundle, batch or serial are cleared for rebuilding; if any has one, the rows are kept and only their rates refreshed.

**Settings**

- Buying Settings backflush_raw_materials_of_subcontract_based_on

**Evidence** [subcontracting_receipt.py L528–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L528-L540) `SubcontractingReceipt.reset_supplied_items`

---

<a id="e-subcon-222"></a>

### E-SUBCON-222 · Building secondary item rows

`automation` · trigger `get_secondary_items from the form button and automatic save` · applies to Subcontracting Receipt · confidence high

Existing secondary rows are removed. For each line with a BOM, except returns of rejected quantity, secondary rows are added considering finished goods already returned. A return then links them to the original rows, gives the last finished goods the remainder and removes rows that round to nothing; with rate recalculation, additional costs and amounts are recomputed.

**Evidence** [subcontracting_receipt.py L542–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L542-L560) `SubcontractingReceipt.get_secondary_items`; [subcontracting_receipt.py L851–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L851-L856) `SubcontractingReceipt.remove_secondary_items`; [subcontracting_receipt.js L182–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L182-L198) `<module>`

---

<a id="e-subcon-223"></a>

### E-SUBCON-223 · Original rows of a returned receipt

`data-model` · trigger `get_returned_receipt_rows` · applies to Subcontracting Receipt · confidence high

Only returns with `return_against` load the original lines with quantities, process loss, references, secondary markers and `returned_qty`; otherwise nothing.

**Evidence** [subcontracting_receipt.py L562–585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L562-L585) `SubcontractingReceipt.get_returned_receipt_rows`

---

<a id="e-subcon-224"></a>

### E-SUBCON-224 · Linking rebuilt secondary rows of a return

`automation` · trigger `link_returned_secondary_items` · applies to Subcontracting Receipt · confidence high

Original secondary rows are indexed by finished good row and BOM secondary row; older ones lacking the BOM reference are paired separately. Each rebuilt row takes the matching original row in `subcontracting_receipt_item`, and rows with no match are removed.

**Evidence** [subcontracting_receipt.py L587–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L587-L617) `SubcontractingReceipt.link_returned_secondary_items`

---

<a id="e-subcon-225"></a>

### E-SUBCON-225 · Pairing secondary rows made before version 16

`calculation` · trigger `pair_legacy_secondary_rows` · applies to Subcontracting Receipt · confidence high

Per item code, receipt rows sorted by qty are matched to BOM secondary rows sorted by stock qty; when the receipt has fewer, the combination with the smallest total absolute difference from finished qty times BOM stock qty / BOM quantity is chosen.

**Formula**

minimise sum(abs(fg_qty * stock_qty / quantity - receipt qty))

**Evidence** [subcontracting_receipt.py L619–644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L619-L644) `SubcontractingReceipt.pair_legacy_secondary_rows`

---

<a id="e-subcon-226"></a>

### E-SUBCON-226 · Return of the last finished goods takes the remainder

`calculation` · trigger `set_remaining_secondary_qty` · applies to Subcontracting Receipt · confidence high

For finished rows that return the last goods of their original row, linked secondary rows get `received_qty` and `qty` equal to already returned less original (negative), and process loss as their difference.

**Formula**

qty = returned - original

**Evidence** [subcontracting_receipt.py L646–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L646-L666) `SubcontractingReceipt.set_remaining_secondary_qty`

---

<a id="e-subcon-227"></a>

### E-SUBCON-227 · Detecting the last finished goods of a row

`calculation` · trigger `returns_last_finished_goods` · applies to Subcontracting Receipt · confidence high

A BOM line is last when the original `returned_qty` minus this return received qty reaches original `received_qty` less process loss, at quantity precision.

**Evidence** [subcontracting_receipt.py L678–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L678-L687) `SubcontractingReceipt.returns_last_finished_goods`

---

<a id="e-subcon-228"></a>

### E-SUBCON-228 · Empty secondary rows removed from returns

`automation` · trigger `remove_returned_secondary_rows_without_qty` · applies to Subcontracting Receipt · confidence high

On returns, BOM secondary rows whose `received_qty` less process loss rounds to zero are removed, to be returned later.

**Evidence** [subcontracting_receipt.py L668–676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L668-L676) `SubcontractingReceipt.remove_returned_secondary_rows_without_qty`

---

<a id="e-subcon-229"></a>

### E-SUBCON-229 · Percentage priced secondary rows

`calculation` · trigger `calculate_percentage_secondary_rows during rate calculation` · applies to Subcontracting Receipt · confidence high

For rows with a quantity net of loss, a known finished row and a cost allocation percentage on the BOM secondary row, the percentage is accumulated per finished row and the rate set to the allocated share of the finished cost less own cost rows, per unit. Every row `amount` is net qty times `rate`. The accumulated percentages are returned.

**Formula**

rate = ((rm + additional + lcv/received + service) * received - own_cost) * pct/100 / qty

**Evidence** [subcontracting_receipt.py L689–707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L689-L707) `SubcontractingReceipt.calculate_percentage_secondary_rows`; [subcontracting_receipt.py L840–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L840-L849) `SubcontractingReceipt.get_percentage_secondary_rate`

---

<a id="e-subcon-230"></a>

### E-SUBCON-230 · Cost allocation share of a return comes from the returned receipt

`calculation` · trigger `called-by:calculate_items_qty_and_amount (return against a receipt)` · applies to Subcontracting Receipt · confidence high

On a return against a receipt, the percentage of cost that is moved away from each finished good row is taken from the returned receipt, not from the return rows. Of the returned receipt rows, only rows whose `qty` is non-zero and whose `valuation_type` is neither `Valuation Rate` nor `Manual` count. The `cost_allocation_per` of the BOM secondary row of each such row is added up per finished good row (`reference_name`). Every return row that has a `bom` receives the total of the receipt row it returns (`subcontracting_receipt_item`), or 0 when that receipt row had none. A secondary product that was on the receipt but is not on the return therefore still reduces the finished good share.

**Conditions**

- `is_return` with `return_against` (imposed by the caller).

**Evidence** [subcontracting_receipt.py L709–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L709-L721) `SubcontractingReceipt.get_returned_allocated_per`; [subcontracting_receipt.py L1248–1277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1248-L1277) `SubcontractingReceipt.calculate_items_qty_and_amount`; [subcontracting_receipt.py L724–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L724-L737) `SubcontractingReceipt.get_cost_allocation_map`

**Tests cited** `TestSubcontractingReceipt.test_return_of_a_receipt_without_the_co_product_keeps_the_receipt_rate`, `TestSubcontractingReceipt.test_finished_good_takes_the_share_of_a_co_product_not_received`

---

<a id="e-subcon-231"></a>

### E-SUBCON-231 · BOM cost allocation percentages are read live

`calculation` · trigger `called-by:calculate_percentage_secondary_rows, get_returned_allocated_per` · applies to Subcontracting Receipt · confidence high

The cost allocation percentages of secondary rows are read from the `BOM Secondary Item` records named by the rows (`bom_secondary_item`), taking the field `cost_allocation_per`. Rows without a `bom_secondary_item` are ignored, and when none of the rows has one the result is empty without any query. The value is the one stored on the BOM record at calculation time, not a copy kept on the receipt.

**Evidence** [subcontracting_receipt.py L724–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L724-L737) `SubcontractingReceipt.get_cost_allocation_map`

---

<a id="e-subcon-232"></a>

### E-SUBCON-232 · Valuation rate used for a secondary row

`calculation` · trigger `called-by:calculate_items_qty_and_amount, get_secondary_item_rate` · applies to Subcontracting Receipt · confidence high

A secondary row valued by `Valuation Rate` takes the valuation rate of its item in the row warehouse, falling back to the header warehouse (`set_warehouse`) when the row has none. The lookup is the shared `get_valuation_rate` routine, asked in company currency as of the posting date and time of the receipt, with this document identified as the voucher and `first_sle_creation` as the creation cut-off. When no rate is found during recalculation the rate already stored on the row is kept.

**Evidence** [subcontracting_receipt.py L739–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L739-L744) `SubcontractingReceipt.get_secondary_item_valuation_rate`; [subcontracting_receipt.py L746–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L746-L756) `SubcontractingReceipt.get_valuation_rate_at_posting`

**Tests cited** `TestSubcontractingReceipt.test_backdated_receipt_values_valuation_rate_secondary_items_at_its_posting_date`

---

<a id="e-subcon-233"></a>

### E-SUBCON-233 · Order in which secondary rows of a finished good are built

`calculation` · trigger `called-by:get_secondary_items` · applies to Subcontracting Receipt · confidence high

Secondary rows for one finished good row are built from the secondary items of the BOM named on that row. The rows go to the header warehouse (`set_warehouse`), or to the finished good row warehouse when the header has none. BOM entries valued by `Valuation Rate` or `Manual` are appended first and their `qty` times `rate` is accumulated as the own cost. All other entries are appended afterwards and are priced from the finished good cost net of that own cost.

**Evidence** [subcontracting_receipt.py L758–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L758-L773) `SubcontractingReceipt.add_secondary_items_of_fg_row`

---

<a id="e-subcon-234"></a>

### E-SUBCON-234 · Secondary row quantities are rounded on the running finished good total

`calculation` · trigger `called-by:append_secondary_item` · applies to Subcontracting Receipt · confidence high

The quantity of a secondary item is the difference of two rounded cumulative figures: (finished good quantity handled before plus this row `received_qty`) times the per unit quantity, rounded, minus the quantity handled before times the per unit quantity, rounded; the difference is rounded again to the precision of the field being filled. The quantity handled before is zero on a receipt and minus the already returned finished good quantity on a return, so that successive returns add up exactly to the secondary quantity received.

**Formula**

qty = round(round((B + R) * u) - round(B * u)), with B quantity handled before, R row received_qty, u per unit quantity

**Evidence** [subcontracting_receipt.py L816–822](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L816-L822) `SubcontractingReceipt.get_secondary_qty`; [subcontracting_receipt.py L543–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L543-L560) `SubcontractingReceipt.get_secondary_items`

**Tests cited** `TestSubcontractingReceipt.test_partial_returns_add_up_to_the_received_secondary_qty`, `TestSubcontractingReceipt.test_fractional_secondary_qty_in_whole_number_uom`

---

<a id="e-subcon-235"></a>

### E-SUBCON-235 · Content of an appended secondary row

`defaulting` · trigger `called-by:add_secondary_items_of_fg_row` · applies to Subcontracting Receipt · confidence high

For a BOM secondary entry the per unit quantity is `stock_qty` divided by the BOM `quantity`. `received_qty` is the rounded quantity on that basis, the good quantity is the rounded quantity on the basis net of `process_loss_qty` per unit, and the row `process_loss_qty` is their difference. The row `qty` is set to `received_qty` for percentage valued entries and to the finished good row `qty` times the per unit quantity for `Valuation Rate` and `Manual` entries (the later amount calculation replaces it with received less loss). The row records the item, its type and valuation type, the BOM entry (`bom_secondary_item`), the finished good row (`reference_name`), `conversion_factor` 1, zero material, service, additional and secondary cost per unit, the rate, an `amount` of good quantity times rate, the warehouse chosen by the caller and the header `rejected_warehouse`. On a return whose good quantity is zero the rate is set to 0 without any price lookup.

**Evidence** [subcontracting_receipt.py L775–813](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L775-L813) `SubcontractingReceipt.append_secondary_item`

---

<a id="e-subcon-236"></a>

### E-SUBCON-236 · Rate of a manually valued secondary item

`calculation` · trigger `called-by:append_secondary_item` · applies to Subcontracting Receipt · confidence high

A BOM secondary entry with valuation type `Manual` is priced at its `base_cost` divided by its `stock_qty`, and at 0 when `stock_qty` is zero.

**Formula**

rate = base_cost / stock_qty

**Evidence** [subcontracting_receipt.py L824–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L824-L828) `SubcontractingReceipt.get_secondary_item_rate`

**Tests cited** `TestSubcontractingReceipt.test_manual_secondary_item_of_foreign_currency_bom_uses_company_currency_cost`

---

<a id="e-subcon-237"></a>

### E-SUBCON-237 · Rate of a new valuation-rate secondary item with BOM fallback

`calculation` · trigger `called-by:append_secondary_item` · applies to Subcontracting Receipt · confidence high

A BOM secondary entry with valuation type `Valuation Rate` is priced at the valuation rate of its item in the chosen warehouse at posting time. When no rate is found and `stock_qty` minus `process_loss_qty` of the BOM entry is non-zero, the rate is the BOM entry `base_cost` divided by that net quantity; otherwise it stays zero or empty.

**Formula**

rate = base_cost / (stock_qty - process_loss_qty) when no valuation rate exists

**Evidence** [subcontracting_receipt.py L829–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L829-L836) `SubcontractingReceipt.get_secondary_item_rate`

---

<a id="e-subcon-238"></a>

### E-SUBCON-238 · Rate of a percentage-allocated secondary item

`calculation` · trigger `called-by:append_secondary_item, calculate_percentage_secondary_rows` · applies to Subcontracting Receipt · confidence high

A secondary item without a `Manual` or `Valuation Rate` valuation takes a percentage of the finished good cost. The finished good cost is the sum of its material, additional, landed and service cost per unit (the landed cost per unit being `landed_cost_voucher_amount` divided by `received_qty`, or by `qty` when that is zero), multiplied by `received_qty`, minus the value of the own-cost secondary rows of that finished good. The rate is that cost times `cost_allocation_per` divided by 100, divided by the secondary good quantity; it is 0 when that quantity is zero. No rounding is applied.

**Formula**

rate = ((rm + additional + landed + service) * received_qty - own_cost) * pct / 100 / qty

**Evidence** [subcontracting_receipt.py L840–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L840-L849) `SubcontractingReceipt.get_percentage_secondary_rate`

**Tests cited** `TestSubcontractingReceipt.test_secondary_items_for_subcontracting_receipt`

---

<a id="e-subcon-239"></a>

### E-SUBCON-239 · Removing secondary rows before they are rebuilt

`automation` · trigger `called-by:get_secondary_items` · applies to Subcontracting Receipt · confidence high

Before secondary rows are rebuilt, every item row that has a `secondary_item_type` or a `valuation_type` is removed, and `secondary_items_cost_per_qty` of each remaining row is reset to 0. Any manual change made to a removed secondary row is lost.

**Evidence** [subcontracting_receipt.py L851–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L851-L856) `SubcontractingReceipt.remove_secondary_items`

---

<a id="e-subcon-240"></a>

### E-SUBCON-240 · Recalculation entry point for quantities and costs

`integration` · trigger `api:erpnext.subcontracting.doctype.subcontracting_receipt.subcontracting_receipt.SubcontractingReceipt.set_missing_values` · applies to Subcontracting Receipt · confidence high

The callable `set_missing_values` first refreshes the raw material quantity available for consumption and then recomputes additional costs and row amounts. It runs during validation of the receipt, and the form calls it whenever a user changes an item code, accepted, rejected or process loss quantity, rate or consumed quantity, removes an item row, or changes or removes an additional cost. It saves nothing by itself.

**Evidence** [subcontracting_receipt.py L859–861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L859-L861) `SubcontractingReceipt.set_missing_values`; [subcontracting_receipt.py L206–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L206-L208) `SubcontractingReceipt.validate`; [subcontracting_receipt.js L567–575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L567-L575) `<module>`; [subcontracting_receipt.js L398–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L398-L449) `<module>`

---
