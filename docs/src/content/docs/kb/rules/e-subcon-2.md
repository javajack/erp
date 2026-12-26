---
title: "E-SUBCON: rules 121 to 245"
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

Before validation, after the shared pre-validation, each line `subcontracting_conversion_factor` is set to the sales order row `stock_qty` divided by its `fg_item_qty`. Rows where either is zero keep their current value. The shared pre-validation that runs first removes rows of `service_items`, `items`, `supplied_items` and `received_items` that have neither `item_code` nor `main_item_code`, renumbers the rest and sets an empty line `conversion_factor` to 1.

**Formula**

factor = stock_qty / fg_item_qty

**Evidence** [subcontracting_inward_order.py L75–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L75-L77) `SubcontractingInwardOrder.before_validate`; [subcontracting_inward_order.py L168–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L168-L181) `SubcontractingInwardOrder.set_subcontracting_conversion_factor`; [subcontracting_controller.py L72–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L72-L79) `SubcontractingController.before_validate`; [subcontracting_controller.py L555–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L555-L569) `SubcontractingController.remove_empty_rows`

---

<a id="e-subcon-122"></a>

### E-SUBCON-122 · Inward order validation sequence

`validation` · trigger `validate` · applies to Subcontracting Inward Order · confidence high

Validating an inward order first runs the shared subcontracting validation (item checks, rebuilding of the received material rows and the warehouse company check; see the stock controller rules [E-CTL-STOCK-192](/kb/rules/e-ctl-stock-2/#e-ctl-stock-192) and following). It is then refused when its `sales_order` is Closed or On Hold. After that the customer provided flags are set, at least one customer provided material per finished good is required, the customer warehouse, the link to sales order rows and the service rows are checked, and finally the inherited `set_missing_values` step runs, which outside the test environment changes nothing.

**Refused when**

- The sales order is Closed or On Hold.

**Evidence** [subcontracting_inward_order.py L79–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L79-L87) `SubcontractingInwardOrder.validate`; [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `check_on_hold_or_closed_status`; [subcontracting_controller.py L81–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L90) `SubcontractingController.validate`; [accounts_controller.py L1010–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1010-L1015) `AccountsController.set_missing_values`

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

For every line, at least one received material row whose `main_item_code` is the line item must be customer provided. Materials are matched to the line by item code (`main_item_code`), not by line, so two lines of the same finished good are satisfied by the same material rows.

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

Each inward line linked by `sales_order_item` is checked through the shared previous document validation. Two lines pointing to the same Sales Order Item are refused, and a link to a Sales Order Item that does not exist is refused. No field values are compared.

**Refused when**

- Two lines reference the same sales order row.
- A referenced sales order row does not exist.

**Evidence** [subcontracting_inward_order.py L191–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L191-L200) `SubcontractingInwardOrder.validate_with_previous_doc`; [transaction_base.py L108–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L136) `TransactionBase.validate_with_previous_doc`; [transaction_base.py L146–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L146-L155) `TransactionBase.compare_prev_doc_values`

---

<a id="e-subcon-127"></a>

### E-SUBCON-127 · Inward service lines rebuilt from order lines and sales order

`calculation` · trigger `validate` · applies to Subcontracting Inward Order · confidence high

Service rows whose `sales_order_item` no longer appears on any line are dropped. Each remaining one takes `uom` and `rate` from the sales order row, `fg_item_qty` equal to the line qty, `qty` equal to line qty times sales order `qty` / `fg_item_qty` rounded to its precision, and `amount` from the unrounded quantity times rate, rounded. A line without a service row is not refused here. A matching line is the first one with the same `sales_order_item`. A sales order row with a zero `fg_item_qty` would make the division fail.

**Formula**

qty = item.qty * so.qty / so.fg_item_qty; amount = qty * rate

**Evidence** [subcontracting_inward_order.py L202–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L202-L225) `SubcontractingInwardOrder.validate_service_items`

---

<a id="e-subcon-128"></a>

### E-SUBCON-128 · Populating inward lines from service rows

`automation` · trigger `populate_items_table when a sales order is mapped` · applies to Subcontracting Inward Order · confidence high

Every service row must name a finished good. The quantity still open is the sales order row `stock_qty` minus `subcontracted_qty`; rows with exactly zero open are skipped. The finished good quantity is open qty divided by the factor `stock_qty` / `fg_item_qty`, rounded to the sales order quantity precision, and the service `qty` is open qty times sales order `qty` / `stock_qty`, with `amount` equal to qty times rate. A negative open quantity is not skipped. The appended line takes the item code and name, the item description, `qty` equal to the finished good quantity, the `subcontracting_conversion_factor`, the item `stock_uom`, the BOM (see [E-SUBCON-113](/kb/rules/e-subcon-1/#e-subcon-113)), the `sales_order_item` link and, as `expected_delivery_date`, the sales order row `delivery_date`. Lines are appended to any already present. The open quantity is not rounded.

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

Material figures count only customer provided rows; usable received per row is capped at `required_qty`. `per_raw_material_received` = usable / required, `per_raw_material_returned` = returned / received, `per_produced` and `per_delivered` = produced or delivered over ordered qty, `per_process_loss` = loss over produced, `per_returned` = returned over delivered; all times 100 and rounded to 2 decimals. Returned, loss and return ratios are 0 when their denominator is zero; the other three are not guarded. All are stored directly. `per_raw_material_received` fails on a zero denominator, that is when no customer provided row has a required quantity, and so do `per_produced` and `per_delivered` when the lines total zero.

**Formula**

per = round(numerator / denominator * 100, 2)

**Evidence** [subcontracting_inward_order.py L103–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L103-L137) `SubcontractingInwardOrder.update_status`

**Audit** round 3 (after the re-read): faithful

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

`automation` · trigger `api:make_work_order (from the form)` · applies to Subcontracting Inward Order, Work Order · confidence high

`make_work_order` tries to create a work order for every entry returned by `get_production_items` and collects the names of those that were created. The created names are listed in a message. When none was created, a notice tells the user so; this is a message only, not a refusal. The method returns the list of created names, which may be empty. Which rows are eligible and how each order is built are owned by other rules of this package.

**Evidence** [subcontracting_inward_order.py L292–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L292-L307) `SubcontractingInwardOrder.make_work_order`; [subcontracting_inward_order.js L207–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.js#L207-L265) `<module>`; [subcontracting_inward_order.py L393–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L393-L400) `SubcontractingInwardOrder.show_list_created_message`

---

<a id="e-subcon-135"></a>

### E-SUBCON-135 · Production items and producible quantity

`calculation` · trigger `make_work_order` · applies to Subcontracting Inward Order · confidence high

Lines with `produced_qty` not below `qty` are skipped. For each other line the producible qty is the smallest, over its customer provided material rows with a required quantity, of (`received_qty` - `returned_qty` - `work_order_qty`) times line qty / `required_qty`, rounded to qty precision; floored to an integer for whole number units; and capped at `qty` - `produced_qty` - quantity pending on open work orders. The data carries the finished good, BOM, exploded items flag, customer warehouse as source, delivery warehouse as target, sales order project and `reserve_stock` 1. Materials are matched to the line through `reference_name`. The whole number conversion truncates the fraction, and it is applied before the cap. The same figure is passed as `max_producible_qty`.

**Edge cases**

- A line with no matching customer provided material that has a `required_qty` leaves an empty set for the minimum, and the whole call fails with an error.

**Formula**

qty = min(min over materials of (received - returned - work_order) * d.qty / required, d.qty - d.produced - pending)

**Evidence** [subcontracting_inward_order.py L309–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L309-L351) `SubcontractingInwardOrder.get_production_items`

---

<a id="e-subcon-136"></a>

### E-SUBCON-136 · Quantity pending on open work orders

`calculation` · trigger `get_production_items` · applies to Subcontracting Inward Order · confidence high

Per inward line the pending quantity is the sum over submitted work orders of this order, other than Completed or Closed ones, of `qty` - `produced_qty` - counted process loss. The counted process loss is zero for a work order whose `complete_work_order_based_on` is Manufactured Qty, and its `process_loss_qty` otherwise.

**Formula**

pending = sum(qty - produced_qty - counted_process_loss_qty)

**Evidence** [subcontracting_inward_order.py L353–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L353-L371) `SubcontractingInwardOrder.get_pending_work_order_qty`; [work_order.py L3978–3979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3978-L3979) `counted_process_loss_qty`

---

<a id="e-subcon-137"></a>

### E-SUBCON-137 · Work order insertion

`automation` · trigger `create_work_order` · applies to Subcontracting Inward Order · confidence high

Nothing is created when the quantity is not above zero. Otherwise operations and required items are set and the work order is inserted as a draft ignoring mandatory fields and validation. An over production error is swallowed and that item gets no work order. No explicit permission check is made in these two methods.

**Evidence** [subcontracting_inward_order.py L373–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L373-L391) `SubcontractingInwardOrder.create_work_order`; [subcontracting_inward_order.py L292–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L292-L300) `SubcontractingInwardOrder.make_work_order`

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

A submitted inward order is mapped to a Stock Entry with purpose Receive from Customer, linked to the order, one row per customer provided material with a `required_qty`, carrying `scio_detail`, item, target warehouse and unit. Child tables are not auto mapped; rows already on a supplied target are cleared first. A dictionary is returned when no target was given. The mapping requires `docstatus` 1, and it checks read permission on the inward order and create permission on the Stock Entry.

**Evidence** [subcontracting_inward_order.py L403–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L403-L458) `SubcontractingInwardOrder.make_rm_stock_entry_inward`; [mapper.py L90–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L90-L101) `get_mapped_doc`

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

A submitted order is mapped to a Stock Entry with purpose Return Raw Material to Customer, clearing any rows on a supplied target; a dictionary is returned when none was given. The mapping behind it requires `docstatus` 1, and it checks read permission on the inward order and create permission on the Stock Entry.

**Evidence** [subcontracting_inward_order.py L461–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L461-L505) `SubcontractingInwardOrder.make_rm_return`; [mapper.py L90–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L90-L101) `get_mapped_doc`; [subcontracting_inward_order.py L493–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L493-L493) `SubcontractingInwardOrder.make_rm_return`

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

A submitted order is mapped to a Stock Entry with purpose Subcontracting Delivery, clearing rows of a supplied target first; without a target a dictionary is returned. The mapping requires `docstatus` 1 and writes the order name into `subcontracting_inward_order` of the entry. Which rows are added is stated in [E-SUBCON-145](/kb/rules/e-subcon-2/#e-subcon-145) and [E-SUBCON-146](/kb/rules/e-subcon-2/#e-subcon-146).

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

A submitted order is mapped to a Stock Entry with purpose Subcontracting Return, mapping the order name into `subcontracting_inward_order`; rows of a supplied target are cleared and a dictionary is returned without a target. The mapping requires `docstatus` 1. The rows are stated in [E-SUBCON-148](/kb/rules/e-subcon-2/#e-subcon-148).

**Evidence** [subcontracting_inward_order.py L584–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L584-L631) `SubcontractingInwardOrder.make_subcontracting_return`

---

<a id="e-subcon-148"></a>

### E-SUBCON-148 · Returnable finished goods and their account

`calculation` · trigger `make_subcontracting_return postprocess` · applies to Subcontracting Inward Order · confidence high

Each line with `delivered_qty` - `returned_qty` above zero is added as a finished item, with the expense account taken from its deliveries when they all used one. The mapping behind it requires `docstatus` 1, and it checks read permission on the inward order and create permission on the Stock Entry.

**Formula**

qty = delivered_qty - returned_qty

**Evidence** [subcontracting_inward_order.py L589–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L589-L609) `SubcontractingInwardOrder.make_subcontracting_return.postprocess`; [mapper.py L90–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L90-L101) `get_mapped_doc`; [subcontracting_inward_order.py L611–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L611-L625) `SubcontractingInwardOrder.make_subcontracting_return`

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

Loading passes Buying Settings `over_transfer_allowance` and `backflush_raw_materials_of_subcontract_based_on`, and Stock Settings `over_delivery_receipt_allowance`. With `reserve_stock` on, it also passes the unreserved quantities when there are any and a flag when stock is still reserved. `has_reserved_stock` is set only for submitted reservations whose delivered, transferred and consumed quantities together are still below the reserved quantity.

**Settings**

- Buying Settings over_transfer_allowance
- Stock Settings over_delivery_receipt_allowance

**Evidence** [subcontracting_order.py L101–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L101-L120) `SubcontractingOrder.onload`; [stock_reservation_entry.py L1411–1420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1411-L1420) `has_reserved_stock`; [stock_reservation_entry.py L2331–2332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2331-L2332) `_get_stock_reservation_entries_for_voucher`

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

Validating a subcontracting order runs these steps in order: the shared subcontracting validation (see [E-CTL-STOCK-192](/kb/rules/e-ctl-stock-2/#e-ctl-stock-192) and following); whole number checks on `qty` of the order lines, first by the row `stock_uom` and then by the item stock unit, which also refuse disabled units; the purchase order checks; the service row rebuild; header and row agreement with the purchase order; the reserve warehouse check; the additional cost account currency check ([E-CTL-STOCK-193](/kb/rules/e-ctl-stock-2/#e-ctl-stock-193)); value computation; the previous document check; the default warehouse re-derivation ([E-SUBCON-303](/kb/rules/e-subcon-3/#e-subcon-303)); and finally `reserve_stock` is set to 0 when Stock Settings `enable_stock_reservation` is off.

**Settings**

- Stock Settings `enable_stock_reservation`: off clears `reserve_stock` on every validation.

**Refused when**

- A quantity in a unit that must be a whole number has a fraction at the field precision.
- A unit used on the document is disabled.

**Evidence** [subcontracting_order.py L126–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L126-L139) `SubcontractingOrder.validate`; [stock_reservation_entry.py L889–892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L889-L892) `clear_reserve_stock_if_disabled`; [transaction_base.py L781–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L781-L795) `validate_uom_is_integer`; [transaction_base.py L798–822](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L798-L822) `validate_item_stock_uom_is_integer`; [transaction_base.py L825–840](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L840) `validate_qty_is_integer`; [stock_reservation_entry.py L889–892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L889-L892) `clear_reserve_stock_if_disabled`

---

<a id="e-subcon-157"></a>

### E-SUBCON-157 · Order lines must keep the project of the purchase order row

`validation` · trigger `validate` · applies to Subcontracting Order · confidence high

Each order line linked through `purchase_order_item` is checked against that Purchase Order Item: its `project` must be equal when the purchase order row has a project, and an empty project there is not compared. Two lines pointing to the same purchase order row are refused, as is a link to a row that does not exist.

**Refused when**

- The project differs from the purchase order row.
- Two lines reference the same purchase order row.
- A referenced purchase order row does not exist.

**Evidence** [subcontracting_order.py L150–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L150-L159) `SubcontractingOrder.validate_with_previous_doc`; [transaction_base.py L108–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L136) `TransactionBase.validate_with_previous_doc`; [transaction_base.py L146–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L146-L155) `TransactionBase.compare_prev_doc_values`

---

<a id="e-subcon-158"></a>

### E-SUBCON-158 · Source purchase order must be usable

`validation` · trigger `validate` · applies to Subcontracting Order · confidence high

A purchase order is mandatory; when missing, the three row tables are cleared and it is refused. It must be subcontracted, not of the old flow, submitted, not Closed or On Hold, and `per_received` must not be exactly 100. The test is equality with 100, so a purchase order received above 100 percent is not refused by this check.

**Refused when**

- The purchase order is not configured for subcontracting.
- The purchase order has no service items (old flow).
- The purchase order is not submitted.
- The purchase order is Closed or On Hold.
- No more orders can be created because it is fully received.
- No purchase order selected.

**Evidence** [subcontracting_order.py L181–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L181-L207) `SubcontractingOrder.validate_purchase_order_for_subcontracting`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-159"></a>

### E-SUBCON-159 · Service rows tied to finished good rows

`calculation` · trigger `validate` · applies to Subcontracting Order · confidence high

Service rows with no matching line by `purchase_order_item` are dropped. Every line needs a service row, service items must be non-stock, and each service row takes `qty` = line qty times `subcontracting_conversion_factor`, `fg_item_qty` = line qty, `amount` = qty times `rate`. No rounding is applied to the service quantity or amount in this step.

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

**Audit** round 3 (after the re-read): faithful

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

For each line, the sum of BOM item `base_rate` times `qty` is divided by the BOM `quantity` and rounded to the field precision. The rows of the BOM item table (`bom.items`) are used with their `qty`, whatever `include_exploded_items` says on the line.

**Formula**

rm_cost_per_qty = sum(base_rate * qty) / bom.quantity

**Evidence** [subcontracting_order.py L308–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L308-L312) `SubcontractingOrder.calculate_supplied_items_qty_and_amount`; [subcontracting_order_item.json L267–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_item/subcontracting_order_item.json#L267-L273) `<module>`

---

<a id="e-subcon-167"></a>

### E-SUBCON-167 · Order line rate, amount and totals

`calculation` · trigger `calculate_items_qty_and_amount` · applies to Subcontracting Order · confidence high

Line `rate` = raw material + service + additional cost per unit (empty additional counts as zero), `amount` = `qty` times rate. `total_qty` and `total` sum the lines. Neither the rate nor the amount is rounded in this step.

**Formula**

rate = rm_cost_per_qty + service_cost_per_qty + additional_cost_per_qty

**Evidence** [subcontracting_order.py L314–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L314-L323) `SubcontractingOrder.calculate_items_qty_and_amount`

---

<a id="e-subcon-168"></a>

### E-SUBCON-168 · Ordered quantity in stock bins

`posting` · trigger `update_ordered_qty_for_subcontracting from status updates and stock movements` · applies to Subcontracting Order · confidence high

For each distinct item and warehouse among the lines (optionally only given rows), stock items with a warehouse get the bin `ordered_qty` recalculated. The recalculated figure is the open purchase order quantity plus the open subcontracting order quantity for the item and warehouse. The subcontracting part sums (`qty` - `received_qty`) times `conversion_factor` over submitted orders whose status is neither Closed nor Completed, for lines received less than ordered; each row is rounded to the bin precision when the stock unit must be a whole number.

**Evidence** [subcontracting_order.py L325–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L325-L336) `SubcontractingOrder.update_ordered_qty_for_subcontracting`; [subcontracting_controller.py L1755–1756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1755-L1756) `<module>`; [stock_balance.py L184–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L184-L199) `get_ordered_qty`; [stock_balance.py L230–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L230-L255) `get_subcontracting_order_qty`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-169"></a>

### E-SUBCON-169 · Reserved quantity for subcontracting in bins

`posting` · trigger `update_reserved_qty_for_subcontracting from status updates and stock movements` · applies to Subcontracting Order · confidence high

For each supplied row (optionally only those whose `reference_name` is a given line) with a raw material, the bin at `reserve_warehouse` recomputes its subcontracting reserved quantity. The bin sums, per submitted order that is not Closed and has `per_received` below 100, the total `required_qty` less total `total_supplied_qty` of supplied rows for this item and `reserve_warehouse`, floors each order at zero, stores the total as `reserved_qty_for_sub_contract` and recomputes `projected_qty`.

**Evidence** [subcontracting_order.py L338–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L338-L345) `SubcontractingOrder.update_reserved_qty_for_subcontracting`; [bin.py L174–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L174-L205) `Bin.update_reserved_qty_for_sub_contracting`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-170"></a>

### E-SUBCON-170 · Work orders updated through job cards

`integration` · trigger `update_subcontracted_qty_in_work_orders from status updates` · applies to Subcontracting Order · confidence high

Lines with a `job_card` lead to the distinct work orders of those cards, each of which gets its subcontracted quantities recomputed. What is recomputed is stated in [E-SUBCON-185](/kb/rules/e-subcon-2/#e-subcon-185).

**Evidence** [subcontracting_order.py L347–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L347-L355) `SubcontractingOrder.update_subcontracted_qty_in_work_orders`

---

<a id="e-subcon-171"></a>

### E-SUBCON-171 · Populating order lines from service rows

`automation` · trigger `populate_items_table when a purchase order is mapped` · applies to Subcontracting Order · confidence high

Each service row must name a finished good. Open qty is purchase order row `qty` less `subcontracted_qty`; zero is skipped. The service row takes that qty, the factor is `qty` / `fg_item_qty`, the line qty is open qty / factor rounded to purchase order precision, `amount` is open qty times `rate`. Lines carry the BOM, schedule date, material request links, sub assembly item and project, and values are then computed. A negative open quantity is not skipped. Each line also takes the item code, name, description and stock unit, the order `schedule_date`, and `project` and the sub assembly reference from the purchase order row; no warehouse is set here.

**Refused when**

- A service row has no finished good item.

**Formula**

line qty = (qty - subcontracted_qty) / (qty / fg_item_qty)

**Evidence** [subcontracting_order.py L357–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L357-L421) `SubcontractingOrder.populate_items_table`; [purchase_order.py L1150–1160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1150-L1160) `<module>`

---

<a id="e-subcon-172"></a>

### E-SUBCON-172 · Order status derivation

`state` · trigger `on_submit, on_cancel, stock entry submit and cancel, subcontracting receipt submit and cancel, manual close, closing of the purchase order` · applies to Subcontracting Order · confidence high

Without a given status: cancelled gives Cancelled; a submitted Draft becomes Open; else `per_received` at least 100 is Completed, above 0 Partially Received, otherwise the transfer status. A Closed order recomputed without status can leave Closed. Changing a Closed order requires the purchase order not to be Closed or On Hold. Stock entries trigger it only for the purposes Send to Subcontractor and Material Transfer. Closing a Purchase Order of the current subcontracting flow sets each of its submitted subcontracting orders to Closed.

**Refused when**

- The purchase order is Closed or On Hold while a Closed order changes status.

**Evidence** [subcontracting_order.py L423–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L423-L441) `SubcontractingOrder.update_status`; [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `check_on_hold_or_closed_status`; [stock_entry.py L6130–6143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6130-L6143) `<module>`; [stock_entry.py L6135–6143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6135-L6143) `StockEntry.update_subcontracting_order_status`; [purchase_order.py L832–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L832-L841) `PurchaseOrder.close_subcontracting_orders`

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

Required and supplied quantities are totalled per raw material. Nothing supplied gives Open; if any material total supplied is below required at the supplied quantity precision, Partial Material Transferred; otherwise Material Transferred. Returned quantities are not subtracted from the supplied total in this test.

**Evidence** [subcontracting_order.py L452–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L452-L467) `SubcontractingOrder.get_transfer_status`

---

<a id="e-subcon-175"></a>

### E-SUBCON-175 · Order submit and cancel effects

`state` · trigger `on_submit, on_cancel` · applies to Subcontracting Order · confidence high

Both update status and the subcontracted quantity on the purchase order; submitting also makes raw material reservations. Cancelling does not itself cancel the reservation entries of the order.

**Open questions**

- What the framework or the shared controller does with reservation entries still linked to a cancelled subcontracting order is not shown by these methods.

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

<a id="e-subcon-179"></a>

### E-SUBCON-179 · Raw material reservation entries

`posting` · trigger `on_submit, reserve_raw_materials, stock entries` · applies to Subcontracting Order · confidence high

Reservations are made only when the order has `reserve_stock` on. When a list is given, only the supplied rows named in it are used, each taking `warehouse` and `qty_to_reserve` from its list entry and otherwise its `reserve_warehouse` and `required_qty`. A list that names none of the order supplied rows leaves an empty selection, and then all supplied rows are processed. Without a list every supplied row is requested with its full `required_qty`. When a stock entry is the source, the request records that entry, its row (`reference_voucher_detail_no`) and its serial and batch bundles. A notice is shown when entries are created. Submitting a stock entry to send material to the subcontractor, or to return reserved components, calls this once per target warehouse.

**Evidence** [subcontracting_order.py L525–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L525-L558) `SubcontractingOrder.make_raw_material_reservations`; [subcontracting_order.py L583–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L583-L591) `SubcontractingOrder.make_raw_material_reservations`; [stock_entry.py L3925–3945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3925-L3945) `<module>`; [stock_entry.py L3921–3940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3921-L3940) `StockEntry.reserve_stock_for_subcontracting`

---

<a id="e-subcon-180"></a>

### E-SUBCON-180 · Reservation moved from a production plan

`posting` · trigger `make_raw_material_reservations for orders with a production plan` · applies to Subcontracting Order · confidence high

Without a stock entry source, when the line has a sub assembly item and the submitted plan item for that material and warehouse holds more reserved stock than the supplied row, the reservation is transferred from the Production Plan to the order instead of newly created. The comparison is strictly less than, between the supplied row `stock_reserved_qty` and the plan row `stock_reserved_qty`. The plan row is matched on the order `production_plan`, the raw material, the `reserve_warehouse` and the sub assembly reference of the finished good line.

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

Reservations with transferred or consumed quantity are trimmed; all others are cancelled without notice. Only entries whose delivered, transferred and consumed total is below the reserved quantity are considered, and they are read with the user record permissions applied. Cancellation goes through `cancel_stock_reservation_entries` of the order, which requires write permission on it, also when the closing was triggered by closing the purchase order.

**Evidence** [subcontracting_order.py L625–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L625-L636) `SubcontractingOrder.release_stock_reservations`; [stock_reservation_entry.py L2284–2295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2284-L2295) `get_stock_reservation_entries_for_voucher`; [stock_reservation_entry.py L2331–2332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2331-L2332) `_get_stock_reservation_entries_for_voucher`; [subcontracting_order.py L655–658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L655-L658) `SubcontractingOrder.cancel_stock_reservation_entries`

---

<a id="e-subcon-183"></a>

### E-SUBCON-183 · Trimming a partly used reservation

`posting` · trigger `release_unused_reserved_qty` · applies to Subcontracting Order · confidence high

`reserved_qty` is cut to delivered plus transferred plus consumed, batch and serial entry quantities are cut to their delivered quantity, and status, voucher reserved quantity, source reservation and bin are refreshed. Serial and batch entry quantities are lowered only where they exceed their delivered quantity.

**Formula**

reserved_qty = delivered + transferred + consumed

**Evidence** [subcontracting_order.py L638–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L638-L653) `SubcontractingOrder.release_unused_reserved_qty`

---

<a id="e-subcon-185"></a>

### E-SUBCON-185 · Subcontracted quantity on work order materials

`calculation` · trigger `called-by:SubcontractingOrder.update_subcontracted_qty_in_work_orders (from update_status when bins are updated, for orders whose items carry a job_card); also a v16 data patch` · applies to Subcontracting Order · confidence high

For one Work Order, the system sets `subcontracted_qty` on each required item row from the submitted Subcontracting Orders (`docstatus` 1) whose order item names a Job Card of that Work Order. For each order raw material row the quantity taken is `total_supplied_qty` when the order `status` is `Closed` and `required_qty` otherwise, totalled by the Job Card `operation_row_id` and raw material item. Work Order rows with the same operation and item share that total in proportion to their `required_qty`; a row whose group requires zero, or that has no matching order quantity, gets 0. Only rows whose stored value differs are written, without a save of the Work Order, and then the Work Order reserved quantity for production and its status are refreshed.

**Conditions**

- Only orders with `docstatus` 1 count; draft and cancelled orders are ignored, so cancelling an order lowers the figure when this runs again.

**Formula**

row = subcontracted * row.required_qty / sum(required_qty)

**Evidence** [subcontracting_order.py L669–708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L669-L708) `update_subcontracted_qty`; [subcontracting_order.py L347–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L347-L355) `SubcontractingOrder.update_subcontracted_qty_in_work_orders`; [subcontracting_order.py L447–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L447-L450) `SubcontractingOrder.update_status`

---

<a id="e-subcon-186"></a>

### E-SUBCON-186 · Receipt creation entry point

`integration` · trigger `whitelisted make_subcontracting_receipt from order and receipt forms` · applies to Subcontracting Order, Subcontracting Receipt · confidence high

Chosen lines with quantities are read from the request arguments and passed to the receipt mapping.

**Evidence** [subcontracting_order.py L711–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L711-L714) `make_subcontracting_receipt`; [subcontracting_order.js L700–710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L700-L710) `<module>`

---

<a id="e-subcon-187"></a>

### E-SUBCON-187 · Receipt mapping from an order

`automation` · trigger `called-by:make_subcontracting_receipt (order form action and the receipt form 'Get Items From')` · applies to Subcontracting Order, Subcontracting Receipt · confidence high

A receipt is built from a Subcontracting Order by copying the order header (including `supplier_warehouse` and `set_warehouse`), order item lines (linked by `subcontracting_order_item` and `subcontracting_order`, with their `bom`) and the order additional cost rows (each remembering its source row in `subcontracting_order_cost`). The order must be submitted. Without a chosen list only lines whose absolute `received_qty` is below their absolute `qty` are copied; with a chosen list exactly the named lines are copied, whatever their received quantity. Afterwards the additional cost rows are recalculated on the new receipt; it is returned unsaved and may be an existing draft passed as the target.

**Refused when**

- The Subcontracting Order is not submitted.

**Edge cases**

- The mapping itself does not test whether the order is Closed; a closed order is refused later, when the receipt is submitted.

**Evidence** [subcontracting_order.py L743–779](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L743-L779) `get_mapped_subcontracting_receipt`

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

When the stock unit (`stock_uom`) of the line is not marked `must_be_whole_number`, the process loss quantity of a mapped receipt line is the line quantity before loss (chosen or outstanding) times the BOM process loss percentage divided by 100, rounded to the precision of `process_loss_qty`. When the unit must be a whole number, it is the loss on the cumulative quantity after this receipt minus the loss on the quantity already received on the order line, each rounded to 0 decimals with the framework rounding method, so that partial receipts together lose the BOM percentage.

**Formula**

loss = round0((before + qty) * p / 100) - round0(before * p / 100), with before = order line received_qty; otherwise loss = round(qty * p / 100)

**Evidence** [subcontracting_order.py L717–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L717-L726) `get_mapped_process_loss_qty`; [subcontracting_order.py L723–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L723-L724) `get_mapped_process_loss_qty.whole_loss_on`

---

<a id="e-subcon-190"></a>

### E-SUBCON-190 · Internal status update for subcontracting orders

`integration` · trigger `called-by:update_subcontracting_order_status, Stock Entry.update_subcontracting_order_status, PurchaseOrder.close_subcontracting_orders` · applies to Subcontracting Order · confidence high

The internal status routine loads the Subcontracting Order when it is given by name and calls its `update_status` with the status passed in (or none, to derive it). It checks no permission and no document status itself. It is used by the permission-checked callable method ([E-SUBCON-318](/kb/rules/e-subcon-3/#e-subcon-318)), by a Stock Entry that names a `subcontracting_order` and has purpose `Send to Subcontractor` or `Material Transfer`, and by the closing of a subcontracted Purchase Order. Subcontracting Receipts do not go through it; they have their own routine.

**Edge cases**

- Closing a Purchase Order sets each of its submitted Subcontracting Orders to `Closed`, only when the Purchase Order `is_subcontracted` and not `is_old_subcontracting_flow`.

**Evidence** [subcontracting_order.py L782–786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L782-L786) `set_subcontracting_order_status`; [stock_entry.py L6135–6143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6135-L6143) `StockEntry.update_subcontracting_order_status`; [purchase_order.py L832–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L832-L841) `PurchaseOrder.close_subcontracting_orders`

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

On submit and cancel of a receipt, the `received_qty` of all receipt item rows of submitted receipts (including this one on submit, excluding it on cancel, and including negative return rows) is summed per `subcontracting_order_item` and written to the order line `received_qty`. The order `per_received` is then the sum over order lines of the smaller of absolute received and absolute `qty`, divided by the sum of absolute `qty`, times 100, rounded to 6 decimals (0 when the ordered total is zero) and shown as 100 from 99.999999 upward. A line received above its ordered quantity by more than the allowance (in percent, with a tolerance of 0.01) is refused unless the user holds the role named in Stock Settings, in which case only a warning is shown. Item rows of a normal receipt must not have a negative `qty` and those of a return must not have a positive `qty`.

**Conditions**

- The over-receipt test is skipped for a line whose ordered quantity is zero.

**Settings**

- Item `over_delivery_receipt_allowance`, else Stock Settings `over_delivery_receipt_allowance`: percentage allowed above the ordered quantity.
- Stock Settings `role_allowed_to_over_deliver_receive`: role that may exceed it.

**Refused when**

- A normal receipt has an item row with a negative quantity.
- A return has an item row with a positive quantity.
- An order line is over-received beyond the allowance and the user lacks the override role.

**Edge cases**

- The extra updaters a return adds for returned quantities are set up by `update_status_updater_args`, not here.

**Formula**

overflow% = (received_qty - qty) / qty * 100; refuse when overflow% - allowance &gt; 0.01

**Evidence** [subcontracting_receipt.py L110–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L110-L125) `SubcontractingReceipt.__init__`; [status_updater.py L639–648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L639-L648) `StatusUpdater.update_qty`; [status_updater.py L691–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L691-L726) `StatusUpdater._update_children`; [status_updater.py L741–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L741-L753) `StatusUpdater._calculate_target_parent_percentage`; [status_updater.py L755–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L755-L758) `StatusUpdater.snap_full_percentage`; [status_updater.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L12-L12) `<module>`; [status_updater.py L307–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L307-L312) `StatusUpdater.validate_qty`; [status_updater.py L416–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L416-L417) `StatusUpdater.validate_qty`; [status_updater.py L480–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L480-L520) `StatusUpdater.check_overflow_with_allowance`; [status_updater.py L943–952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L943-L952) `get_allowance_for`; [status_updater.py L907–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L907-L909) `get_allowance_for`; [subcontracting_receipt.py L1486–1494](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1486-L1494) `SubcontractingReceipt.update_status_updater_args`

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

Before validation of a receipt, the inventory dimension values of the supplied rows are remembered. The shared subcontracting preparation then removes rows of the child tables that have neither `item_code` nor `main_item_code`, renumbers the remaining rows from 1, and sets an empty `conversion_factor` on item rows to 1. After that the accepted and rejected quantities are checked, missing BOMs are filled, received quantities are computed and accounting defaults are applied, in that order.

**Evidence** [subcontracting_receipt.py L166–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L166-L172) `SubcontractingReceipt.before_validate`; [subcontracting_controller.py L72–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L72-L79) `SubcontractingController.before_validate`; [subcontracting_controller.py L555–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L555-L564) `SubcontractingController.remove_empty_rows`; [subcontracting_controller.py L566–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L566-L569) `SubcontractingController.set_items_conversion_factor`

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

Validation of a receipt first rebuilds or refreshes the supplied raw material rows and then applies the posting time rule: unless `set_posting_time` is set (it is forced on during import or restore), the posting date and time are replaced by the current ones. For a receipt that is not a return it then checks quality inspection, that its Purchase Orders share terms, that every additional cost row with an `expense_account` uses an account in the company currency, and that no order cost row is repeated. For every receipt, returns included, the posting date may not be after today.

**Refused when**

- The posting date is after the current date.
- A posting time the user entered cannot be read as a time.
- On a non-return receipt, an additional cost account is not in the company currency.

**Evidence** [subcontracting_receipt.py L184–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L184-L195) `SubcontractingReceipt.validate`; [transaction_base.py L37–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L37-L50) `TransactionBase.validate_posting_time`; [subcontracting_controller.py L94–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L94-L104) `SubcontractingController.validate_additional_cost_accounts`

---

<a id="e-subcon-199"></a>

### E-SUBCON-199 · Receipt validation: secondary items and submit checks

`automation` · trigger `validate` · applies to Subcontracting Receipt · confidence high

After the date checks, validation runs the shared subcontracting checks: item checks, building of the raw material rows, company check of all warehouses and valuation of the raw materials. Stock units that require whole numbers then refuse fractions in `qty`, `received_qty` and `rejected_qty` of rows that are not secondary rows (zero values are skipped), and amounts and costs are recalculated. A new document being saved or submitted, outside automated tests, then has its secondary item rows rebuilt with rates, followed by the accounting defaults and item checks again. Previous document, return and return supplier warehouse checks follow. On submit only, returned raw materials, secondary items, accepted warehouses and rejected warehouses are checked; an item row with rejected quantity and no rejected warehouse takes the header one.

**Conditions**

- The secondary rows are rebuilt only when the document is new, the action is `save` or `submit` and the system is not running tests; returns are included.
- The four final checks run only when the action is `submit`.

**Refused when**

- A quantity on a non-secondary row is a fraction although its stock unit requires whole numbers.
- On submit, a row has rejected quantity and neither the row nor the header has a rejected warehouse.
- On submit, the accepted and rejected warehouse of a row are the same.

**Evidence** [subcontracting_receipt.py L197–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L197-L224) `SubcontractingReceipt.validate`; [subcontracting_controller.py L81–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L90) `SubcontractingController.validate`; [transaction_base.py L818–822](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L818-L822) `validate_item_stock_uom_is_integer`; [transaction_base.py L825–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L830) `validate_qty_is_integer`; [subcontracting_controller.py L538–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L538-L553) `SubcontractingController.validate_rejected_warehouse`

---

<a id="e-subcon-200"></a>

### E-SUBCON-200 · Stock movements implied by a receipt

`calculation` · trigger `validate (through validate_putaway_capacity)` · applies to Subcontracting Receipt · confidence high

The receipt describes its stock movements as follows: each supplied raw material leaves the supplier warehouse as minus its `consumed_qty` (not multiplied by a conversion factor), and each item row adds `qty` to its `warehouse` and `rejected_qty` to its `rejected_warehouse`, both times `conversion_factor`. These movements feed the putaway capacity check run at the end of validation. When any Putaway Rule is enabled, movements with a warehouse are netted per item and warehouse, rounded to the precision of `stock_capacity`, and a positive net quantity larger than the free space of an enabled rule for that pair refuses the save.

**Conditions**

- The capacity check does nothing when no Putaway Rule is enabled.

**Refused when**

- The net quantity entering a warehouse exceeds the free capacity of its Putaway Rule.

**Evidence** [subcontracting_receipt.py L241–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L241-L250) `SubcontractingReceipt.get_stock_movements`; [subcontracting_receipt.py L239–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L239-L239) `SubcontractingReceipt.validate`; [putaway_rule.py L533–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L533-L551) `validate_putaway_capacity`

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

For each receipt line that names a `subcontracting_order_item` or a `purchase_order_item`, the line `project` must equal the `project` of that source row. The comparison is skipped when the source value is empty, and several lines may point at the same source row. A reference to a source row that cannot be found is refused.

**Refused when**

- The project of a line differs from the non-empty project of its Subcontracting Order or Purchase Order row.
- A line refers to a source row that does not exist.

**Evidence** [subcontracting_receipt.py L271–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L271-L287) `SubcontractingReceipt.validate_with_previous_doc`; [transaction_base.py L149–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L149-L155) `TransactionBase.compare_prev_doc_values`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-204"></a>

### E-SUBCON-204 · Receipt submission sequence

`posting` · trigger `on_submit` · applies to Subcontracting Receipt · confidence high

Closed or on hold orders are refused for non-returns, BOM quantities checked, order received quantities and status updated (without bin refresh), return and legacy serial or batch bundles made, returned serials validated, reservations updated, stock ledger posted, then consumed quantities set on the order, consumed batches validated, general ledger entries made, reposting queued, status updated, purchase receipt auto created, job cards and production plan updated.

**Refused when**

- On a non-return receipt, a linked Subcontracting Order is Closed or On Hold.
- The consumed raw materials do not cover the BOM requirement (see [E-SUBCON-270](/kb/rules/e-subcon-3/#e-subcon-270)).

**Evidence** [subcontracting_receipt.py L289–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L289-L311) `SubcontractingReceipt.on_submit`

---

<a id="e-subcon-205"></a>

### E-SUBCON-205 · Consumed batches validated after posting

`validation` · trigger `on_submit` · applies to Subcontracting Receipt · confidence high

After the stock ledger is posted on submit, each supplied row takes the `serial_and_batch_bundle` now stored in the database for it. The bundles of rows with `consumed_qty` above zero are then checked: an outward bundle containing a disabled batch refuses the submission. Batch expiry is not checked, and the check is skipped for returns, when there is no posting date and for cancelled documents.

**Refused when**

- A consumed batch is disabled.

**Evidence** [subcontracting_receipt.py L313–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L313-L327) `SubcontractingReceipt.validate_consumed_batches`; [stock_controller.py L471–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L471-L492) `StockController.validate_outward_bundle_batches`; [stock_controller.py L3764–3768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3764-L3768) `get_unusable_outward_bundle_batches`; [stock_controller.py L3773–3777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3773-L3777) `unusable_batch_condition`; [stock_controller.py L456–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L456-L460) `StockController.validate_batch_is_usable`

---

<a id="e-subcon-206"></a>

### E-SUBCON-206 · Bundles built on save

`automation` · trigger `on_update` · applies to Subcontracting Receipt · confidence high

After each save, for the item table and the supplied table when they have rows, every linked serial and batch bundle (accepted and rejected) is rewritten to match its row: it is marked not cancelled and given the voucher type and number, the row name, the posting date and time when both are set, and a recalculated total quantity. The save is refused when the bundle already belongs to a different voucher that is still a draft.

**Refused when**

- A row uses a serial and batch bundle that belongs to another draft voucher.

**Evidence** [subcontracting_receipt.py L329–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L329-L332) `SubcontractingReceipt.on_update`; [stock_controller.py L1405–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1405-L1416) `StockController.set_serial_and_batch_bundle`; [serial_and_batch_bundle.py L1121–1160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1121-L1160) `SerialandBatchBundle.set_serial_and_batch_values`; [serial_and_batch_bundle.py L1174–1183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1174-L1183) `SerialandBatchBundle.validate_not_linked_to_another_draft`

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

On submit and cancel of a receipt, the distinct `subcontracting_order_item` values of its lines are used to refresh Production Plan figures. The Production Plan sub-assembly rows reached through the Purchase Order Item of those order lines are found, and for each the accepted quantity of all submitted receipt rows of all its submitted Purchase Order Items is summed, leaving out returns taken from the rejected warehouse. The sum is rounded to the precision of the sub-assembly `received_qty` and written there.

**Conditions**

- Nothing is written when no order line leads to a Purchase Order Item with `production_plan_sub_assembly_item`.

**Evidence** [subcontracting_receipt.py L368–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L368-L375) `SubcontractingReceipt.update_production_plan_received_qty`; [production_plan.py L3356–3389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3356-L3389) `update_subcontracted_received_qty`; [production_plan.py L3333–3351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3333-L3351) `get_subcontracted_received_qty`

---

<a id="e-subcon-211"></a>

### E-SUBCON-211 · Job card manufactured quantity

`integration` · trigger `on_submit, on_cancel` · applies to Subcontracting Receipt · confidence high

On submit and cancel of a receipt, every line with a `job_card` makes that Job Card recompute `manufactured_qty`. For a subcontracted card this is the sum of `qty` over all submitted receipt lines naming the card, so negative return lines reduce it, and 0 when there are none. The value is written to the card, after which its semi-finished good details and status are updated.

**Evidence** [subcontracting_receipt.py L377–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L377-L381) `SubcontractingReceipt.update_job_card`; [job_card.py L328–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L328-L350) `JobCard.set_manufactured_qty`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-212"></a>

### E-SUBCON-212 · Service expense account default

`defaulting` · trigger `set_items_accounting_defaults` · applies to Subcontracting Receipt · confidence high

For each item row without `service_expense_account` that names a `purchase_order_item`, the Purchase Order line's service item is looked up and the `expense_account` of that item's company default row is used. Item group and brand defaults are in fact never reached: the item lookup returns the whole item record overlaid with the company row, which is never empty, so the later alternatives are not tried. Any row still without the account, including rows without a Purchase Order line, takes the company `default_expense_account`.

**Conditions**

- Runs only when the receipt has a company.

**Edge cases**

- An account already on the row is never replaced.
- The company default may itself be empty, leaving the row without an account.

**Evidence** [subcontracting_receipt.py L383–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L383-L400) `SubcontractingReceipt.set_service_expense_account`; [item.py L1721–1730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1721-L1730) `get_item_defaults`; [subcontracting_receipt.py L177–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L177-L181) `SubcontractingReceipt.set_items_accounting_defaults`

---

<a id="e-subcon-213"></a>

### E-SUBCON-213 · Item expense account default

`defaulting` · trigger `set_items_accounting_defaults` · applies to Subcontracting Receipt · confidence high

Each item row without `expense_account`, secondary rows included, takes the `expense_account` of its item's default row for the company. Item group and brand defaults are not consulted in practice, because the item lookup always returns a non-empty record. A row still without an account takes the company `default_expense_account`.

**Conditions**

- Runs only when the receipt has a company.

**Edge cases**

- An account already on the row is never replaced.

**Evidence** [subcontracting_receipt.py L402–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L402-L414) `SubcontractingReceipt.set_expense_account_for_subcontracted_items`; [item.py L1721–1730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1721-L1730) `get_item_defaults`; [subcontracting_receipt.py L177–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L177-L182) `SubcontractingReceipt.set_items_accounting_defaults`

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

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-216"></a>

### E-SUBCON-216 · BOM copied onto receipt lines

`defaulting` · trigger `before_validate` · applies to Subcontracting Receipt · confidence high

A line without `bom` takes it from the original receipt row for returns, otherwise from its subcontracting order line.

**Evidence** [subcontracting_receipt.py L440–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L440-L456) `SubcontractingReceipt.set_items_bom`

**Audit** round 3 (after the re-read): faithful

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

### E-SUBCON-219 · Expense account of consumed materials

`defaulting` · trigger `validate` · applies to Subcontracting Receipt · confidence high

During validation, each supplied raw material row without `expense_account` takes the first non-empty of: the `expense_account` in the raw material item's company default row, that of its item group's company default row, that of its brand's company default row, and the company `default_expense_account`.

**Evidence** [subcontracting_receipt.py L499–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L499-L513) `SubcontractingReceipt.set_supplied_items_expense_account`; [get_item_details.py L1199–1204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1199-L1204) `get_default_expense_account`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-220"></a>

### E-SUBCON-220 · Inventory dimensions survive rebuilding of materials

`automation` · trigger `before_validate and validate` · applies to Subcontracting Receipt · confidence high

Before validation, when inventory dimensions are configured, the value of each dimension field on each supplied row is stored under the key of `reference_name`, raw material, `main_item_code`, `batch_no` and `serial_no`. Near the end of validation, a supplied row whose key is found gets the stored value back, which also overwrites it with an empty value if that was stored. A rebuilt row whose key differs, for example because another batch was picked, does not get the earlier value.

**Conditions**

- Nothing happens when no inventory dimensions are configured.

**Evidence** [subcontracting_receipt.py L515–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L515-L526) `SubcontractingReceipt.save_inventory_dimensions`; [subcontracting_receipt.py L483–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L483-L497) `SubcontractingReceipt.set_supplied_items_inventory_dimensions`

---

<a id="e-subcon-221"></a>

### E-SUBCON-221 · Supplied rows rebuilt under BOM consumption

`automation` · trigger `validate` · applies to Subcontracting Receipt · confidence high

When the Buying Settings consumption basis is `BOM` and the receipt already has supplied rows, validation looks for any row with a serial and batch bundle, batch or serial number. If none has one, all supplied rows are dropped so that they are rebuilt. If any has one, all rows are kept and, on a receipt that is not a return, the rate of each row linked to an existing item row is fetched again as of the posting date and time from the supplier warehouse.

**Conditions**

- Buying Settings `backflush_raw_materials_of_subcontract_based_on` equals `BOM` and `supplied_items` is not empty; otherwise nothing is done here.

**Settings**

- Buying Settings backflush_raw_materials_of_subcontract_based_on

**Evidence** [subcontracting_receipt.py L528–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L528-L540) `SubcontractingReceipt.reset_supplied_items`; [subcontracting_controller.py L1350–1358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1350-L1358) `SubcontractingController.update_rate_for_supplied_items`; [subcontracting_controller.py L1366–1393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1366-L1393) `SubcontractingController.set_rate_for_supplied_items`

---

<a id="e-subcon-222"></a>

### E-SUBCON-222 · Building secondary item rows

`automation` · trigger `api:get_secondary_items (form button, shown on a saved draft, with rate recalculation) and validate of a new document` · applies to Subcontracting Receipt · confidence high

Rebuilding secondary items first removes all existing secondary rows. For every item row with a `bom`, except rows of a return that send back rejected goods (flagged as returned from the rejected warehouse and placed in the original row's rejected warehouse), secondary rows are added, counting the finished quantity already returned (`returned_qty` of the returned receipt row) as handled before. A return then links the new rows to the original ones, gives the remainder to the last return of a finished good and removes rows that come to nothing. When rate recalculation is asked for, additional costs and row amounts are recomputed; otherwise they are left as they are.

**Evidence** [subcontracting_receipt.py L542–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L542-L560) `SubcontractingReceipt.get_secondary_items`; [subcontracting_controller.py L519–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L519-L536) `SubcontractingController.get_rejected_return_rows`; [sales_and_purchase_return.py L1446–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1446-L1450) `is_rejected_subcontracting_return`; [subcontracting_receipt.js L182–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L182-L197) `get_secondary_items`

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

On a return against a receipt, original secondary rows are indexed by their finished good row and BOM secondary row (`bom_secondary_item`); original secondary rows without that reference are paired separately ([E-SUBCON-225](/kb/rules/e-subcon-2/#e-subcon-225)). Every rebuilt row that has a `bom_secondary_item` gets as `subcontracting_receipt_item` the original row found for the original finished good of its new finished good row, and a row for which none is found is removed. When there are no original rows, nothing is changed.

**Evidence** [subcontracting_receipt.py L587–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L587-L617) `SubcontractingReceipt.link_returned_secondary_items`

---

<a id="e-subcon-225"></a>

### E-SUBCON-225 · Pairing secondary rows made before version 16

`calculation` · trigger `pair_legacy_secondary_rows` · applies to Subcontracting Receipt · confidence high

Per item code, receipt rows sorted by qty are matched to BOM secondary rows sorted by stock qty; when the receipt has fewer, the combination with the smallest total absolute difference from finished qty times BOM stock qty / BOM quantity is chosen. When the receipt has more rows of an item than the BOM, the BOM rows are paired in ascending order with the smallest receipt rows and the surplus receipt rows stay unpaired.

**Formula**

minimise sum(abs(fg_qty * stock_qty / quantity - receipt qty))

**Evidence** [subcontracting_receipt.py L619–644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L619-L644) `SubcontractingReceipt.pair_legacy_secondary_rows`

---

<a id="e-subcon-226"></a>

### E-SUBCON-226 · Return of the last finished goods takes the remainder

`calculation` · trigger `set_remaining_secondary_qty` · applies to Subcontracting Receipt · confidence high

On a return, for every finished good row that returns the last of its original row ([E-SUBCON-315](/kb/rules/e-subcon-3/#e-subcon-315)), the secondary rows belonging to it (linked by `reference_name` and having a `subcontracting_receipt_item`) take exactly what is left. `received_qty` becomes the absolute received quantity of earlier submitted returns, grouped by item and original row and multiplied by `conversion_factor`, minus the original `received_qty`; `qty` is found the same way from the accepted quantities; and `process_loss_qty` is `received_qty` minus `qty`. Each is rounded to its field precision. The results are negative or zero, and the current draft return is not among the earlier returns.

**Formula**

qty = (accepted quantity already returned) - original qty; received_qty = (received quantity already returned) - original received_qty; process_loss_qty = received_qty - qty

**Evidence** [subcontracting_receipt.py L646–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L646-L666) `SubcontractingReceipt.set_remaining_secondary_qty`; [sales_and_purchase_return.py L591–614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L591-L614) `get_already_returned_items`; [sales_and_purchase_return.py L615–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L615-L619) `get_already_returned_items`

---

<a id="e-subcon-228"></a>

### E-SUBCON-228 · Empty secondary rows removed from returns

`automation` · trigger `remove_returned_secondary_rows_without_qty` · applies to Subcontracting Receipt · confidence high

On returns, BOM secondary rows whose `received_qty` less process loss rounds to zero are removed, to be returned later.

**Evidence** [subcontracting_receipt.py L668–676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L668-L676) `SubcontractingReceipt.remove_returned_secondary_rows_without_qty`

---

<a id="e-subcon-229"></a>

### E-SUBCON-229 · Percentage priced secondary rows

`calculation` · trigger `called-by:calculate_items_qty_and_amount` · applies to Subcontracting Receipt · confidence high

When row amounts are calculated on a receipt that is not a return against another, each percentage-valued secondary row with a non-zero `received_qty` less `process_loss_qty`, a finished good row with a BOM (`reference_name`) and a percentage on its BOM secondary row is repriced by the percentage rate formula ([E-SUBCON-238](/kb/rules/e-subcon-2/#e-subcon-238)), and its percentage is added to the total for that finished good row. A row failing any of these tests keeps its earlier rate. Every percentage row then gets `amount` equal to the net quantity times `rate`, without rounding here, and the percentage totals are returned to the caller.

**Formula**

qty = received_qty - process_loss_qty; amount = qty * rate

**Evidence** [subcontracting_receipt.py L689–707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L689-L707) `SubcontractingReceipt.calculate_percentage_secondary_rows`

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

A secondary row valued by `Valuation Rate` takes the valuation rate of its item in the row warehouse, falling back to the header warehouse (`set_warehouse`) when the row has none. The lookup is the shared `get_valuation_rate` routine, asked in company currency as of the posting date and time of the receipt, with this document identified as the voucher and `first_sle_creation` as the creation cut-off. The lookup takes the rate of the latest earlier stock ledger entry of the item in that warehouse (zero or more, not cancelled, not of this voucher); without one it falls back to the item `valuation_rate`, then `standard_rate`, then a buying price. If all fail and the company uses perpetual inventory, the operation is refused. When the lookup gives nothing or zero, the rate already stored on the row is kept.

**Refused when**

- No ledger rate and no item or price fallback exists for a company with perpetual inventory.

**Evidence** [subcontracting_receipt.py L739–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L739-L744) `SubcontractingReceipt.get_secondary_item_valuation_rate`; [subcontracting_receipt.py L746–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L746-L756) `SubcontractingReceipt.get_valuation_rate_at_posting`; [stock_ledger.py L3116–3139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3116-L3139) `get_valuation_rate`; [stock_ledger.py L3141–3158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3141-L3158) `get_valuation_rate`; [stock_ledger.py L3190–3190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3190-L3190) `get_valuation_rate`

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

**Audit** round 3 (after the re-read): faithful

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

A new secondary row valued by `Valuation Rate` is priced at the valuation rate of its item in the chosen warehouse at posting time, using the latest earlier ledger rate, then the item `valuation_rate`, `standard_rate` or a buying price. If none of these exists and the company uses perpetual inventory, the lookup itself refuses the operation. Only when the lookup returns nothing or zero without refusing, and the BOM entry `stock_qty` minus `process_loss_qty` is non-zero, is the rate taken as `base_cost` divided by that net quantity; otherwise it stays empty or zero.

**Refused when**

- No valuation rate or fallback price exists for the item and the company uses perpetual inventory.

**Formula**

rate = base_cost / (stock_qty - process_loss_qty) when no valuation rate exists

**Evidence** [subcontracting_receipt.py L829–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L829-L836) `SubcontractingReceipt.get_secondary_item_rate`; [subcontracting_receipt.py L746–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L746-L756) `SubcontractingReceipt.get_valuation_rate_at_posting`; [stock_ledger.py L3116–3139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3116-L3139) `get_valuation_rate`; [stock_ledger.py L3141–3158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3141-L3158) `get_valuation_rate`; [stock_ledger.py L3190–3190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3190-L3190) `get_valuation_rate`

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

<a id="e-subcon-241"></a>

### E-SUBCON-241 · Amount-based cost split needs amounts calculated first

`calculation` · trigger `called-by:set_missing_values, get_secondary_items (recalculate_rate)` · applies to Subcontracting Receipt · confidence high

When additional costs are distributed by `Amount` (`distribute_additional_costs_based_on`) and the receipt has additional cost rows, row quantities and amounts are calculated once before the costs are distributed, so that the split uses current quantities and secondary rows. In every case the additional costs are then set and the quantities and amounts are calculated again.

**Evidence** [subcontracting_receipt.py L863–868](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L863-L868) `SubcontractingReceipt.set_additional_costs_and_amounts`

**Tests cited** `TestSubcontractingReceipt.test_amount_based_split_uses_the_qty_saved`, `TestSubcontractingReceipt.test_resave_keeps_amount_based_split_with_a_co_product`

---

<a id="e-subcon-242"></a>

### E-SUBCON-242 · Source of additional costs depends on whether the receipt is a return

`automation` · trigger `called-by:set_additional_costs_and_amounts` · applies to Subcontracting Receipt · confidence high

For a return that names the returned receipt (`return_against`), the additional cost rows are derived from that receipt. Otherwise the steps are, in order: rebuild the Work Order cost rows, share out the Subcontracting Order cost rows, convert each cost row to company currency, and spread the total over the finished good rows.

**Evidence** [subcontracting_receipt.py L870–877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L870-L877) `SubcontractingReceipt.set_additional_costs`

---

<a id="e-subcon-243"></a>

### E-SUBCON-243 · Spreading additional costs over finished good rows

`calculation` · trigger `called-by:set_additional_costs` · applies to Subcontracting Receipt · confidence high

`total_additional_costs` is the sum of the cost row amounts. Cost rows that name an item row (`item_row`) are given wholly to that finished good row; naming a row that is not a finished good is refused. The rest, total less the targeted amounts rounded to the total precision, is spread over the finished good rows by quantity, or, when the distribution basis is `Amount`, by row amount less the cost share it took before ([E-SUBCON-257](/kb/rules/e-subcon-3/#e-subcon-257)), rounding the running total so that shares add up exactly. The cost of a row is divided by its accepted plus rejected plus process loss quantity to give `additional_cost_per_qty`, which is 0 when that quantity is zero.

**Refused when**

- A cost row targets an item row that is not a finished good of the receipt.
- There is a cost to spread but the finished goods have a total quantity (or amount) of zero.

**Evidence** [subcontracting_controller.py L1866–1882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1866-L1882) `SubcontractingController.calculate_additional_costs`; [subcontracting_controller.py L1884–1898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1884-L1898) `SubcontractingController.get_targeted_additional_costs`; [subcontracting_controller.py L1900–1923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1900-L1923) `SubcontractingController.spread_additional_cost`; [subcontracting_controller.py L1929–1931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1929-L1931) `SubcontractingController.get_qty_for_costing`; [subcontracting_receipt.py L870–877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L870-L877) `SubcontractingReceipt.set_additional_costs`

**Tests cited** `TestSubcontractingReceipt.test_targeted_additional_cost_goes_to_its_row_only`, `TestSubcontractingReceipt.test_additional_cost_cannot_target_a_row_outside_the_receipt`

---

<a id="e-subcon-244"></a>

### E-SUBCON-244 · Work Order cost rows are rebuilt and keep the chosen account

`automation` · trigger `called-by:set_additional_costs (receipt, not a return)` · applies to Subcontracting Receipt · confidence high

On each recalculation of a non-return receipt, all additional cost rows that carry a `work_order` are removed and rebuilt from the Work Orders whose subcontracted final operation the receipt delivers. An expense account the user had picked on an old row is kept: old accounts are remembered by Work Order, item row and `has_corrective_cost`, in row order, and each rebuilt row takes the next remembered account for its key, otherwise the default. On a document not yet saved, matching ignores the item row, because rows are renamed on first insert.

**Evidence** [subcontracting_receipt.py L879–898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L879-L898) `SubcontractingReceipt.set_work_order_costs`

---

<a id="e-subcon-245"></a>

### E-SUBCON-245 · Which item rows count as a final operation of a Work Order

`calculation` · trigger `called-by:set_work_order_costs` · applies to Subcontracting Receipt · confidence high

An item row counts for Work Order costs only if it has a `job_card`, has a row name and its `qty` plus `process_loss_qty` is above zero. Its Job Card must have a `work_order` and its `finished_good` must equal its `production_item`, which identifies the final operation. The quantity recorded per Work Order and item row is accepted plus process loss quantity; rejected quantity is not included. The Work Orders are then read with their company, quantity, produced item, `additional_operating_cost` and `corrective_operation_cost`; with no qualifying row nothing is read.

**Evidence** [subcontracting_receipt.py L919–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L919-L944) `SubcontractingReceipt.get_final_operation_qty`; [subcontracting_receipt.py L900–917](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L900-L917) `SubcontractingReceipt.get_final_operation_work_orders`

---
