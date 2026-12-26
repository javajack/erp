---
title: "E-CTL-STOCK: rules 121 to 240"
description: "Rule catalogue for Stock and subcontracting controllers, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Stock and subcontracting controllers](/kb/inventory/e-ctl-stock/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-stock-121"></a>

### E-CTL-STOCK-121 · Lock bins first

`automation` · trigger `called-by:StockController.run_before_save_methods` · applies to Stock transactions · confidence high

Lock bins for the collected item and warehouse pairs before inherited pre-save processing. Other actions still run inherited processing without this lock. Find existing bins for sorted pairs and take update locks ordered by bin name. No pairs or no existing bins means no lock.

**Conditions**

- The action is submission or cancellation and the document affects stock.

**Steps**

1. Find existing bins for the affected inventory pairs.
2. Lock the selected records in name order before inherited processing.

**Settings**

- MariaDB uses `bin_lock_wait_timeout` or 600 when its integer value is falsy. Other databases get no timeout clause here.

**Porting notes**

- The unlocked bin-name lookup precedes locking existing rows. A missing bin is not locked by this query.

**Evidence** [stock_controller.py L2404–2410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2404-L2410) `StockController.run_before_save_methods`; [utils.py L331–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L331-L348) `lock_bins`; [utils.py L351–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L351-L356) `get_bin_lock_wait_clause`; [utils.py L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L23-L23) `<module>`

---

<a id="e-ctl-stock-122"></a>

### E-CTL-STOCK-122 · Stock update predicate

`validation` · trigger `called-by:StockController.has_stock_update` · applies to Stock transactions · confidence high

Always exclude POS Invoice. Otherwise qualify if the schema lacks `update_stock` or its value is true. An existing false flag prevents qualification.

**Conditions**

- POS Invoice never qualifies. Other types require a missing stock-update field or an enabled value.

**Evidence** [stock_controller.py L2413–2417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2413-L2417) `StockController.has_stock_update`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-123"></a>

### E-CTL-STOCK-123 · Bin lock scope

`data-model` · trigger `called-by:StockController.get_item_warehouses` · applies to Stock transactions · confidence high

Scan items, packed items, supplied items and stock items using raw material code before ordinary code. Pair each code with every populated header warehouse (`set_warehouse`, `set_target_warehouse`, `set_from_warehouse`, rejected, supplier, from and to) and that row's ordinary, source, destination, rejected, target and from warehouses. Drop blanks and duplicates.

**Conditions**

- Pair construction requires both a material code and a populated warehouse.

**Evidence** [stock_controller.py L2419–2430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2419-L2430) `StockController.get_item_warehouses`; [stock_controller.py L115–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L115-L132) `<module>`

---

<a id="e-ctl-stock-124"></a>

### E-CTL-STOCK-124 · Decide future reposting

`automation` · trigger `called-by:StockController.repost_future_sle_and_gle` · applies to Stock transactions · confidence high

Use posting date and time, voucher identity, company and landed cost option with unchanged entries skipped. Force repost on cancellation with ledger history. Otherwise proceed only when forced, a future entry exists under an update check or queue logic requires it.

**Conditions**

- Cancellation requires any stock ledger record for this voucher, even when forced.

**Steps**

1. Assemble voucher and posting arguments.
2. For cancellation skip vouchers without ledger history and force the rest.
3. Test the force flag, future movements and queue requirement in order.

**Evidence** [stock_controller.py L2432–2453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2432-L2453) `StockController.repost_future_sle_and_gle`

---

<a id="e-ctl-stock-125"></a>

### E-CTL-STOCK-125 · Dispatch valuation work

`automation` · trigger `called-by:StockController.repost_future_sle_and_gle` · applies to Stock transactions · confidence high

In item mode create item reposts with the landed cost flag and unchanged entries skipped. Only if forced, submitted and no item repost results, create an accounting repost. Otherwise in voucher mode create one valuation request with the original arguments. Item-based reposting defaults on.

**Conditions**

- Reposting is forced, the locked future check succeeds or queue logic requests it.

**Steps**

1. Select item or voucher processing.
2. In item mode submit eligible pairs, then consider accounting alone for a forced submitted voucher without any resulting requests.

**Settings**

- Stock Reposting Settings `item_based_reposting` selects item mode.

**Evidence** [stock_controller.py L2453–2465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2453-L2465) `StockController.repost_future_sle_and_gle`; [stock_reposting_settings.json L63–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.json#L63-L66) `<module>`

---

<a id="e-ctl-stock-126"></a>

### E-CTL-STOCK-126 · Refresh project material costs

`state` · trigger `called-by:StockController.update_project_consumed_material_cost` · applies to Stock transactions · confidence high

Collect the distinct project values on the header and main items. Remove null and empty strings, then send the remaining set to project cost updating even if empty. Lock each project for update. Negate and sum uncancelled project stock value differences for Stock Entry, Delivery Note and Sales Invoice, excluding Material Receipt but retaining null purposes. Add additional and landed costs of project details on submitted Stock Entries other than Material Receipt. Deduct costing, purchases and this material cost from billed value to get gross margin. Persist material cost, margin and its percentage of billed value (zero on falsy billing) without changing modification time.

**Conditions**

- Only nonempty header and main item projects are retained.

**Evidence** [stock_controller.py L2467–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2467-L2471) `StockController.update_project_consumed_material_cost`; [project.py L1063–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1063-L1067) `update_consumed_material_cost`; [project.py L213–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L213-L214) `Project.set_consumed_material_cost`; [project.py L393–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L393-L404) `Project.calculate_gross_margin`; [project.py L406–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L406-L415) `Project.db_set_cost`; [queries.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L12-L12) `<module>`; [queries.py L59–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L59-L61) `ProjectCostQueries.material_cost`; [queries.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L154-L157) `ProjectCostQueries.stock_value_consumed`; [queries.py L159–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L159-L174) `ProjectCostQueries.stock_consumption_entries`; [queries.py L176–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L176-L190) `ProjectCostQueries.stock_entry_capitalised_cost`; [queries.py L259–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L259-L265) `combine`

---

<a id="e-ctl-stock-127"></a>

### E-CTL-STOCK-127 · Append a general ledger leg

`posting` · trigger `called-by:StockController.add_gl_entry` · applies to Stock transactions · confidence high

Initialize account, cost center, debit, credit, counteraccount and remarks. Include project, voucher detail, each account currency amount and posting date only if truthy. Merge supplied dimensions last, allowing overrides. Append the normalized ledger row using the item. The separate account currency argument is unused. The builder defaults project to the header, overlays scalar accounting dimensions from item then header before explicit values and resolves account currency independently. See [E-CTL-STOCK-423](/kb/rules/e-ctl-stock-4/#e-ctl-stock-423) for conversion.

**Conditions**

- Optional fields and dimension overrides are applied only when truthy.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Caller debit role | Caller credit role | Caller amounts including nonzero account currency overrides | This helper only appends a leg. |

**Evidence** [stock_controller.py L2473–2518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2473-L2518) `StockController.add_gl_entry`; [accounts_controller.py L1717–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1717-L1766) `AccountsController.get_gl_dict`

---

<a id="e-ctl-stock-128"></a>

### E-CTL-STOCK-128 · Find reservations in allocation order

`data-model` · trigger `called-by:StockController.update_stock_reservation_entries.get_sre_list` · applies to Stock Reservation Entry, Stock Entry, Subcontracting Receipt · confidence high

Read submitted reservations of the mapped voucher type, ordered by reservation basis descending then creation ascending. The voucher number comes from the mapping. Only the Subcontracting Receipt mapping has none, so it uses the subcontracting order on the row. Cancelling a component return matches item and source warehouse across details. Otherwise, when the mapping names a detail field, match that detail, excluding the configured warehouse field or requiring it. Without a detail field require the raw material and the supplier warehouse.

**Conditions**

- The reservation is submitted and matches the mapped voucher type and voucher number.

**Evidence** [stock_controller.py L2523–2560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2523-L2560) `StockController.update_stock_reservation_entries.get_sre_list`

---

<a id="e-ctl-stock-129"></a>

### E-CTL-STOCK-129 · Reservation replay key

`data-model` · trigger `called-by:StockController.update_stock_reservation_entries.get_row_key` · applies to Stock Reservation Entry, Stock Entry, Subcontracting Receipt · confidence high

Component returns use header order, item and source warehouse. Otherwise use the mapped detail when configured, then row order, raw material and supplier warehouse when an order exists. With neither mapping nor order there is no key.

**Conditions**

- Return of Components takes precedence over a configured detail key, then a populated row order.

**Evidence** [stock_controller.py L2562–2569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2562-L2569) `StockController.update_stock_reservation_entries.get_row_key`

---

<a id="e-ctl-stock-130"></a>

### E-CTL-STOCK-130 · Route subcontracting usage

`data-model` · trigger `called-by:StockController.update_stock_reservation_entries.get_data_map` · applies to Stock Reservation Entry, Stock Entry, Subcontracting Receipt · confidence high

Subcontracting Delivery uses main rows, inward order and `scio_detail` for `delivered_qty`. Send to Subcontractor and Return of Components use main rows, subcontracting order and `sco_rm_detail` for `transferred_qty`, excluding target warehouse on send and requiring source warehouse on return. Subcontracting Receipt uses supplied rows and order reservations for `consumed_qty`.

**Conditions**

- Use the mapping for the selected transfer purpose or Subcontracting Receipt.

**Evidence** [stock_controller.py L2571–2601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2571-L2601) `StockController.update_stock_reservation_entries.get_data_map`

---

<a id="e-ctl-stock-131"></a>

### E-CTL-STOCK-131 · Reservation update eligibility

`validation` · trigger `called-by:StockController.update_stock_reservation_entries` · applies to Stock Reservation Entry, Stock Entry, Subcontracting Receipt · confidence high

Treat a Stock Entry marked as reserved component return as Return of Components. Process that purpose and Subcontracting Delivery directly, Send to Subcontractor only when its order reserves stock, and Subcontracting Receipt only when reserved and not a return. Skip other cases. For a receipt any supplied row whose order has reservation details satisfies the reserved stock test. The special Stock Entry classification requires a Material Transfer return linked to a Subcontracting Order with stock reservation enabled. Order reservation defaults off. For each supplied order in turn look for submitted Stock Reservation Entries by Subcontracting Order type and order number with delivery below reserved quantity, oldest first. The first nonempty result suffices regardless of material or detail.

**Conditions**

- Subcontracting Delivery and component returns qualify directly. Sending requires order reservation. Receipt requires reserved stock and no return.

**Settings**

- Subcontracting Order `reserve_stock` gates sends.
- The purpose on Stock Entry selects which order reference and reservation balance are used.

**Edge cases**

- Selling documents replace this method with their own version, which skips returns.

**Evidence** [stock_controller.py L2603–2615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2603-L2615) `StockController.update_stock_reservation_entries`; [subcontracting_receipt.py L1818–1827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1818-L1827) `SubcontractingReceipt.has_reserved_stock`; [stock_entry.py L3912–3919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3912-L3919) `StockEntry.is_reserved_components_return`; [subcontracting_order.json L488–491](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L488-L491) `<module>`; [stock_reservation_entry.py L1281–1306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1281-L1306) `get_sre_details_for_voucher`; [selling_controller.py L1222–1232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1222-L1232) `SellingController.update_stock_reservation_entries`

---

<a id="e-ctl-stock-132"></a>

### E-CTL-STOCK-132 · Cancellation rebuild scope

`state` · trigger `on_cancel` · applies to Stock Reservation Entry, Stock Entry, Subcontracting Receipt · confidence high

Index mapped rows by replay key, keeping the last per key and removing the null key. Rebuild the affected usage field with the matching reservation lists and exit without incremental allocation.

**Conditions**

- The eligible reservation update action is cancel.

**Evidence** [stock_controller.py L2615–2623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2615-L2623) `StockController.update_stock_reservation_entries`

---

<a id="e-ctl-stock-133"></a>

### E-CTL-STOCK-133 · Allocate tracked serials

`state` · trigger `called-by:StockController.update_stock_reservation_entries` · applies to Stock Reservation Entry, Stock Entry, Subcontracting Receipt · confidence high

Read delivered serials and batches once per row. For each matching reserved serial, require quantity above delivered on submission or existing delivery otherwise. Set delivered to one on submit or zero otherwise, persist, count one unit and remove that serial from the shared collection. Stop before another reservation when the remaining quantity is nonpositive. Prefer the main bundle. Gather populated serials and sum absolute numeric child quantities per batch. Without it parse direct serials and assign the direct batch the absolute stock quantity or, if falsy, absolute ordinary quantity.

**Conditions**

- An eligible noncancel row has reservations, a positive remaining transfer quantity (consumption if absent) and a serial-tracked Serial and Batch reservation.

**Edge cases**

- The remainder is tested only before each reservation, so every matching serial of one reservation is taken even when that exceeds the row remainder.

**Evidence** [stock_controller.py L2625–2653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2625-L2653) `StockController.update_stock_reservation_entries`; [selling_controller.py L1659–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1659-L1684) `get_delivered_serial_batch_for_reservation`

---

<a id="e-ctl-stock-134"></a>

### E-CTL-STOCK-134 · Allocate tracked batches

`calculation` · trigger `called-by:StockController.update_stock_reservation_entries` · applies to Stock Reservation Entry, Stock Entry, Subcontracting Receipt · confidence high

Take the smaller of shared batch quantity and the entry's undelivered amount on submission or delivered amount otherwise. Add the take on submission and subtract otherwise at delivered field precision. Persist each entry, add the take to working quantity and reduce shared batch availability.

**Conditions**

- A positive remainder reaches a Serial and Batch reservation without serial tracking. The entry batch occurs in shared row usage.

**Edge cases**

- A batch take is limited by the entry and the delivered batch quantity but not by the row remainder within one reservation.

**Formula**

Take = min(batch remaining, quantity − delivered on submit or delivered otherwise).

**Evidence** [stock_controller.py L2631–2642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2631-L2642) `StockController.update_stock_reservation_entries`; [stock_controller.py L2654–2674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2654-L2674) `StockController.update_stock_reservation_entries`

---

<a id="e-ctl-stock-135"></a>

### E-CTL-STOCK-135 · Persist reservation usage

`state` · trigger `called-by:StockController.update_stock_reservation_entries` · applies to Stock Reservation Entry, Stock Entry, Subcontracting Receipt · confidence high

On cancellation replay usage and exit. Otherwise skip rows without reservations and start each matched row with the transfer quantity if the field exists, otherwise the consumed quantity. Read delivered serials and batches once per row, share them across the matching reservations and stop before the next reservation at a nonpositive remainder. Open quantity is reserved less delivered, transferred and consumed. A tracked reservation uses the matched total under [E-CTL-STOCK-133](/kb/rules/e-ctl-stock-2/#e-ctl-stock-133) and [E-CTL-STOCK-134](/kb/rules/e-ctl-stock-2/#e-ctl-stock-134). A quantity reservation caps the remainder by the open quantity on submit and by the existing usage otherwise. Add on submit and subtract otherwise at the mapped field precision, save even a zero change, refresh the voucher totals, status and bin in that order under [E-CTL-STOCK-431](/kb/rules/e-ctl-stock-4/#e-ctl-stock-431) and [E-CTL-STOCK-432](/kb/rules/e-ctl-stock-4/#e-ctl-stock-432) and take the working quantity off the remainder.

**Conditions**

- Incremental allocation requires a matching reservation and positive row remainder.
- Apply [E-CTL-STOCK-131](/kb/rules/e-ctl-stock-2/#e-ctl-stock-131) eligibility. Cancellation takes the replay path, all other actions use incremental allocation.

**Formula**

New usage = round(old usage ± working quantity, field precision).

**Evidence** [stock_controller.py L2631–2642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2631-L2642) `StockController.update_stock_reservation_entries`; [stock_controller.py L2675–2696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2675-L2696) `StockController.update_stock_reservation_entries`; [stock_controller.py L2603–2635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2603-L2635) `StockController.update_stock_reservation_entries`; [stock_controller.py L2643–2674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2643-L2674) `StockController.update_stock_reservation_entries`; [stock_controller.py L3629–3636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3629-L3636) `get_reservation_open_qty`; [selling_controller.py L1659–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1659-L1684) `get_delivered_serial_batch_for_reservation`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-stock-136"></a>

### E-CTL-STOCK-136 · Rebuild reservation history

`state` · trigger `called-by:StockController.rebuild_reservation_usage` · applies to Stock Reservation Entry, Stock Entry, Subcontracting Receipt · confidence high

Group usage, recover current tracking then earlier cancelled tracking. For each key load reservations and zero every usage field present including the requested field and every child delivery. Replay all usage, giving back the cancelling shares returned by replay. Persist children before parents and refresh each voucher, status and bin. Reservation status and balance writes follow [E-CTL-STOCK-431](/kb/rules/e-ctl-stock-4/#e-ctl-stock-431) and [E-CTL-STOCK-432](/kb/rules/e-ctl-stock-4/#e-ctl-stock-432).

**Conditions**

- Cancellation supplied reservation lists by key.

**Steps**

1. Group historical usage and restore missing tracking identities.
2. Clear parent usage fields and child deliveries for the affected reservations.
3. Replay chronologically, then release only shares of the current voucher.
4. Persist children and parents before refreshing voucher balances, status and bins.

**Evidence** [stock_controller.py L2698–2722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2698-L2722) `StockController.rebuild_reservation_usage`

---

<a id="e-ctl-stock-137"></a>

### E-CTL-STOCK-137 · Recover current voucher tracking

`state` · trigger `called-by:StockController.set_own_serial_batch_usage` · applies to Stock Reservation Entry, Stock Entry, Subcontracting Receipt · confidence high

Index supplied items for Subcontracting Receipt or ordinary items otherwise by name. Replace that usage's serials with a set and batch amounts with a zero-default map from the row delivery helper. Leave other vouchers alone. Prefer the main bundle. Gather populated serials and sum absolute numeric child quantities per batch. Without it parse direct serials and assign the direct batch the absolute stock quantity or, if falsy, absolute ordinary quantity.

**Conditions**

- A grouped usage belongs to this voucher.

**Evidence** [stock_controller.py L2724–2733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2724-L2733) `StockController.set_own_serial_batch_usage`; [selling_controller.py L1659–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1659-L1684) `get_delivered_serial_batch_for_reservation`

---

<a id="e-ctl-stock-138"></a>

### E-CTL-STOCK-138 · Recover earlier cancellations

`state` · trigger `called-by:StockController.set_cancelled_serial_batch_usage` · applies to Stock Reservation Entry, Stock Entry, Subcontracting Receipt · confidence high

Index by row and read only cancelled outward Serial and Batch Entries for those details. Accumulate their serials, batches and quantities on the matching usage. Without candidates perform no query.

**Conditions**

- Usage has a cancellation timestamp and belongs to another voucher.

**Evidence** [stock_controller.py L2735–2758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2735-L2758) `StockController.set_cancelled_serial_batch_usage`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-139"></a>

### E-CTL-STOCK-139 · Combine shared reservation histories

`data-model` · trigger `called-by:StockController.get_reservation_usage` · applies to Stock Reservation Entry, Stock Entry, Subcontracting Receipt · confidence high

Merge receipt consumption followed by component returns and sort by submission time. Other vouchers use only the matching stock entry history.

**Conditions**

- The voucher is a Subcontracting Receipt or a reserved component return.

**Evidence** [stock_controller.py L2760–2767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2760-L2767) `StockController.get_reservation_usage`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-140"></a>

### E-CTL-STOCK-140 · Stock transfer history

`data-model` · trigger `called-by:StockController.get_stock_entry_usage` · applies to Stock Reservation Entry, Stock Entry, Subcontracting Receipt · confidence high

Read transfer quantities for matching purpose, order and requested details. Subcontracting Delivery matches the inward order and `scio_detail` and attributes usage to delivery. Other purposes match the subcontracting order and `sco_rm_detail` and attribute it to transfer. Return the detail as key. Include submitted and cancelled parents, left joining tracking entries and sorting by ledger submission time.

**Conditions**

- The stock entry purpose, order and requested reference must match.

**Evidence** [stock_controller.py L2769–2785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2769-L2785) `StockController.get_stock_entry_usage`; [stock_controller.py L2833–2857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2833-L2857) `StockController.get_usage_query`

---

<a id="e-ctl-stock-141"></a>

### E-CTL-STOCK-141 · Supplier consumption history

`data-model` · trigger `called-by:StockController.get_receipt_consumption` · applies to Stock Reservation Entry, Stock Entry, Subcontracting Receipt · confidence high

Include only requested combinations of subcontracting order, raw material and supplier warehouse. Store that tuple as key and count consumed quantity against consumption. Include submitted and cancelled parents, left joining tracking entries and sorting by ledger submission time.

**Conditions**

- The receipt is a nonreturn with strictly positive supplied consumption.

**Evidence** [stock_controller.py L2787–2804](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2787-L2804) `StockController.get_receipt_consumption`; [stock_controller.py L2833–2857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2833-L2857) `StockController.get_usage_query`

---

<a id="e-ctl-stock-142"></a>

### E-CTL-STOCK-142 · Component return usage of reservations

`data-model` · trigger `called-by:StockController.get_reservation_usage` · applies to Stock Reservation Entry, Stock Entry, Subcontracting Receipt · confidence high

For reservation replay, the usage made by returns of subcontracting components is read from Stock Entry rows. A row qualifies when the entry has purpose Material Transfer, `is_return` equal to 1, a row `sco_rm_detail` that is not empty, and the triple of `subcontracting_order`, item code and source warehouse (`s_warehouse`) among the requested keys. The row quantity is `transfer_qty`, it counts against the reservation field `transferred_qty`, and its `sco_rm_detail` is carried as `voucher_detail_no` so that it may only use reservations of that supplied item. When the database default `reserved_components_return_cutoff` is set, only rows submitted strictly after it are kept, because returns submitted before the upgrade did not touch the reservations.

**Conditions**

- The parent Stock Entry has a docstatus above 0 (submitted or cancelled), applied by the shared usage query.
- The reservation replay runs for a Subcontracting Receipt or for a components return against an order that reserves stock.

**Steps**

1. Run the shared usage query on Stock Entry and Stock Entry Detail with `transfer_qty` and `transferred_qty`.
2. Filter by purpose, return flag, supplied item detail and requested key triples.
3. Attach the key triple to each row and drop rows at or before the cutoff when one is configured.

**Settings**

- Database default `reserved_components_return_cutoff`, set once by the upgrade patch to the time it ran, excludes rows submitted at or before it. Without the default every match is kept.

**Edge cases**

- A row with no stock ledger entry has no submission time, and the code adds no guard for comparing it with the cutoff.

**Evidence** [stock_controller.py L2806–2831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2806-L2831) `StockController.get_components_return_usage`; [stock_controller.py L2833–2857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2833-L2857) `StockController.get_usage_query`; [stock_controller.py L2760–2765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2760-L2765) `StockController.get_reservation_usage`; [set_reserved_components_return_cutoff.py L5–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v16_0/set_reserved_components_return_cutoff.py#L5-L7) `execute`

---

<a id="e-ctl-stock-143"></a>

### E-CTL-STOCK-143 · Shared usage query for reservation replay

`data-model` · trigger `called-by:StockController.get_stock_entry_usage, StockController.get_receipt_consumption and StockController.get_components_return_usage` · applies to Stock Reservation Entry, Stock Entry, Subcontracting Receipt · confidence high

Every source of reservation usage is read with one query shape. The voucher child rows are joined to their parent and left joined to the entries of the row serial and batch bundle, so a row without a bundle still appears once. Each result carries the row name, the voucher name, the row quantity, the reservation field it counts against, the submission and cancellation times derived from the stock ledger, and the entry serial number, batch and bundle quantity. Only parents with docstatus above 0 are read, ordered by submission time.

**Conditions**

- Parent document status is positive.

**Porting notes**

- Ordering by submission time alone leaves ties to database retrieval order. Preserve this order during grouping.

**Evidence** [stock_controller.py L2833–2857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2833-L2857) `StockController.get_usage_query`; [stock_controller.py L2791–2793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2791-L2793) `StockController.get_receipt_consumption`; [stock_controller.py L2777–2784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2777-L2784) `StockController.get_stock_entry_usage`

---

<a id="e-ctl-stock-144"></a>

### E-CTL-STOCK-144 · Refuse rows linked to Closed or On Hold source documents

`validation` · trigger `validate, on_submit and on_cancel of the calling documents, through StockController.check_for_on_hold_or_closed_status` · applies to Purchase Order, Material Request, Sales Invoice, Delivery Note, Purchase Receipt, Purchase Invoice, Subcontracting Receipt · confidence high

A transaction refuses to proceed when any item row points to a source document whose status is Closed or On Hold. Only item rows with a value in the reference field are examined, and a row that also has a value in the exclusion field is left out. Statuses are read once for the distinct referenced names, each blocked name is reported once in item order, and all blocked names are reported in a single refusal. A name that is not found, or has another status, passes. The callers are: Purchase Order (Material Request) in validate and cancel; Material Request (Sales Order) in validate; Sales Invoice and Delivery Note (Sales Order) in validate and cancel, skipped for returns; Purchase Receipt and Purchase Invoice (Purchase Order) in validate and cancel, skipped for returns, with Purchase Invoice rows that carry `purchase_receipt` excluded; and Subcontracting Receipt (Subcontracting Order) on submit and cancel, skipped for returns.

**Conditions**

- Include only items with the requested reference and without a populated optional exclusion field.

**Refused when**

- If one or more referenced documents are Closed or On Hold the operation is rejected with an invalid-status error listing each document type, name and status.

**Evidence** [stock_controller.py L2859–2894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2859-L2894) `StockController.check_for_on_hold_or_closed_status`; [stock_controller.py L2862–2863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2862-L2863) `StockController.check_for_on_hold_or_closed_status._include`; [purchase_order.py L218–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L218-L227) `PurchaseOrder.validate`; [purchase_order.py L599–622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L599-L622) `PurchaseOrder.on_cancel`; [material_request.py L188–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L188-L195) `MaterialRequest.validate`; [selling_controller.py L656–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L656-L659) `SellingController.check_sales_order_on_hold_or_close`; [sales_invoice.py L346–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L346-L369) `SalesInvoice.validate`; [sales_invoice.py L732–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L732-L737) `SalesInvoice.on_cancel`; [delivery_note.py L314–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L314-L322) `DeliveryNote.validate`; [delivery_note.py L541–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L541-L544) `DeliveryNote.on_cancel`; [buying_controller.py L1848–1854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1848-L1854) `BuyingController.check_purchase_order_on_hold_or_close`; [purchase_receipt.py L287–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L287-L302) `PurchaseReceipt.validate`; [purchase_receipt.py L422–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L422-L425) `PurchaseReceipt.on_cancel`; [purchase_invoice.py L296–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L296-L322) `PurchaseInvoice.validate`; [purchase_invoice.py L2094–2103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2094-L2103) `PurchaseInvoice.on_cancel`; [subcontracting_receipt.py L289–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L289-L290) `SubcontractingReceipt.on_submit`; [subcontracting_receipt.py L342–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L342-L342) `SubcontractingReceipt.on_cancel`; [subcontracting_receipt.py L362–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L362-L366) `SubcontractingReceipt.validate_closed_subcontracting_order`

---

<a id="e-ctl-stock-145"></a>

### E-CTL-STOCK-145 · Accounting preview access

`permission` · trigger `api:erpnext.controllers.stock_controller.show_accounting_ledger_preview, called by the Accounting Ledger preview button on a saved draft` · applies to Stock transactions, Ledger previews · confidence high

The endpoint takes a company, a document type and a document name and simulates the general ledger entries of that voucher. It loads the voucher lazily, requires read permission on it and on GL Entry, and runs the voucher method `before_gl_preview`. It builds the preview with `include_dimensions` set (see [E-CTL-STOCK-147](/kb/rules/e-ctl-stock-2/#e-ctl-stock-147)), rolls back the database transaction and returns `gl_columns` and `gl_data`. The supplied company goes into the preview filters, where it sets the currency used for the column headings, and it is not compared with the company of the voucher.

**Conditions**

- The caller must be able to read the voucher and GL Entry.
- The browser offers the button only when the form is already saved, its `docstatus` is 0 and the user can read GL Entry; the endpoint itself makes no document status check.

**Steps**

1. Load the requested voucher and check both read permissions.
2. Run `before_gl_preview` on the voucher.
3. Generate the accounting simulation.
4. Roll back the database transaction and return the columns and rows.

**Refused when**

- The preview is refused when the caller has no read permission on the voucher.
- The preview is refused when the caller has no read permission on GL Entry.

**Edge cases**

- The button is added on Sales Invoice, Purchase Invoice, Payment Entry, Delivery Note, Stock Entry and Purchase Receipt forms.
- On a Stock Entry the pre-preview method can write to the database (see [E-STK-ENTRY-162](/kb/rules/e-stk-entry-2/#e-stk-entry-162)); the rollback discards it.

**Porting notes**

- The simulation writes through the real posting routines and relies on an explicit rollback after success; the cited lines have no rollback of their own for a failed run. Posting code reached by the preview must therefore not commit or cause effects outside the database transaction.

**Evidence** [stock_controller.py L2897–2909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2897-L2909) `show_accounting_ledger_preview`; [ledger_preview.js L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/ledger_preview.js#L4-L12) `<module>`; [sales_invoice.js L90–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L90-L90) `<module>`; [purchase_invoice.js L85–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L85-L85) `<module>`; [payment_entry.js L248–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L248-L248) `<module>`; [delivery_note.js L308–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L308-L308) `<module>`; [stock_entry.js L1602–1602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1602-L1602) `<module>`; [purchase_receipt.js L184–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L184-L184) `<module>`; [stock_entry.py L4043–4044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4043-L4044) `StockEntry.before_gl_preview`; [stock_controller.py L2930–2961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2930-L2961) `get_accounting_ledger_preview`

---

<a id="e-ctl-stock-146"></a>

### E-CTL-STOCK-146 · Stock preview access

`permission` · trigger `api:erpnext.controllers.stock_controller.show_stock_ledger_preview, called by the Stock Ledger preview button on a saved draft` · applies to Stock transactions, Ledger previews · confidence high

The endpoint takes a company, a document type and a document name and simulates the stock ledger entries of that voucher. It loads the voucher lazily, requires read permission on it and on Stock Ledger Entry, and runs the voucher method `before_sl_preview`. It builds the preview with `valuation_field_type` set to Currency (see [E-CTL-STOCK-148](/kb/rules/e-ctl-stock-2/#e-ctl-stock-148)), rolls back the database transaction and returns `sl_columns` and `sl_data`. The supplied company goes into the preview filters and is not compared with the company of the voucher.

**Conditions**

- The caller must be able to read the voucher and Stock Ledger Entry.
- The browser offers the button only when the form is already saved, its `docstatus` is 0 and the user can read Stock Ledger Entry; the endpoint itself makes no document status check.

**Steps**

1. Load the requested voucher and check both read permissions.
2. Run `before_sl_preview` on the voucher.
3. Generate the stock simulation.
4. Roll back the database transaction and return the columns and rows.

**Refused when**

- The preview is refused when the caller has no read permission on the voucher.
- The preview is refused when the caller has no read permission on Stock Ledger Entry.

**Edge cases**

- The button is added on Delivery Note, Stock Entry and Purchase Receipt forms, and on Sales Invoice and Purchase Invoice forms only when `update_stock` is set.
- On a Stock Entry the pre-preview method can write to the database (see [E-STK-ENTRY-162](/kb/rules/e-stk-entry-2/#e-stk-entry-162)); the rollback discards it.

**Porting notes**

- The simulation writes through the real posting routines and relies on an explicit rollback after success; the cited lines have no rollback of their own for a failed run. Posting code reached by the preview must therefore not commit or cause effects outside the database transaction.

**Evidence** [stock_controller.py L2912–2927](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2912-L2927) `show_stock_ledger_preview`; [ledger_preview.js L33–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/ledger_preview.js#L33-L43) `<module>`; [sales_invoice.js L92–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L92-L95) `<module>`; [purchase_invoice.js L87–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L87-L90) `<module>`; [delivery_note.js L309–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L309-L309) `<module>`; [stock_entry.js L1603–1603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1603-L1603) `<module>`; [purchase_receipt.js L185–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L185-L185) `<module>`; [stock_entry.py L4040–4041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4040-L4041) `StockEntry.before_sl_preview`

---

<a id="e-ctl-stock-147"></a>

### E-CTL-STOCK-147 · Accounting preview simulation

`report` · trigger `called-by:get_accounting_ledger_preview` · applies to Stock transactions, Ledger previews · confidence high

The accounting preview sets the loaded document to submitted in memory. When the document has `update_stock` set, or is a Purchase Receipt, Delivery Note or Stock Entry, it first prepares bundles and updates the stock ledger. It then always builds the accounting entries and reads every GL Entry with the voucher type and number of the document, without filtering on cancellation or company. Fields masked for GL Entry are masked. The table shows posting date, account, debit, credit, against, party type, party, cost center, against voucher type and against voucher, using the General Ledger report column definitions; debit and credit are labelled and formatted in the default currency of the company passed in the filters. The cost center column exists because the preview filters ask the report to include dimensions.

**Conditions**

- The voucher always simulates accounting. Stock preparation requires stock updating or Purchase Receipt, Delivery Note or Stock Entry.

**Steps**

1. Force submitted status in the simulation.
2. Prepare bundles and update stock if eligible, then generate accounting rows.
3. Read the voucher entries, apply masking and project the preview.

**Edge cases**

- The report definitions are built from the same filters; a column whose field is not in the requested list is dropped even when the report offers it, including any accounting dimension column.

**Evidence** [stock_controller.py L2930–2961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2930-L2961) `get_accounting_ledger_preview`; [stock_controller.py L3038–3039](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3038-L3039) `get_gl_entries_for_preview`; [__init__.py L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L48-L56) `get_company_currency`; [stock_controller.py L2899–2905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2899-L2905) `show_accounting_ledger_preview`; [general_ledger.py L683–690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L683-L690) `get_columns`; [general_ledger.py L812–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L812-L841) `get_columns`

---

<a id="e-ctl-stock-148"></a>

### E-CTL-STOCK-148 · Stock preview simulation

`report` · trigger `called-by:get_stock_ledger_preview` · applies to Stock transactions, Ledger previews · confidence high

The stock preview does nothing and returns empty columns and rows unless the document has `update_stock` set or is a Purchase Receipt, Delivery Note or Stock Entry. For an eligible document it sets it to submitted in memory, prepares bundles, updates the stock ledger, reads the resulting movements by voucher type and number, and masks them. The columns are item, stock unit, in quantity, out quantity, balance quantity, warehouse, incoming rate, outgoing rate, balance value and value change. The valuation rate is read but not shown. Header definitions, masking, movement selection and currency follow [E-CTL-STOCK-416](/kb/rules/e-ctl-stock-4/#e-ctl-stock-416) to [E-CTL-STOCK-419](/kb/rules/e-ctl-stock-4/#e-ctl-stock-419).

**Conditions**

- Stock updating is active or the document is Purchase Receipt, Delivery Note or Stock Entry.

**Steps**

1. Stop with empty results for an ineligible voucher.
2. Simulate submission, prepare bundles and update stock.
3. Retrieve movements, mask sensitive fields and build the stock table.

**Evidence** [stock_controller.py L2964–3008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2964-L3008) `get_stock_ledger_preview`; [stock_controller.py L2992–3008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2992-L3008) `get_stock_ledger_preview`; [stock_controller.py L2964–2965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2964-L2965) `get_stock_ledger_preview`; [stock_controller.py L2913–2915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2913-L2915) `show_stock_ledger_preview`; [stock_controller.py L3042–3061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3042-L3061) `get_columns`; [mask.py L90–104](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/mask.py#L90-L104) `mask_dict_results`; [mask.py L6–42](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/mask.py#L6-L42) `mask_field_value`; [stock_controller.py L2968–2990](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2968-L2990) `get_stock_ledger_preview`; [stock_controller.py L3019–3035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3019-L3035) `get_sl_entries_for_preview`; [stock_controller.py L2913–2920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2913-L2920) `show_stock_ledger_preview`; [__init__.py L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L48-L56) `get_company_currency`

---

<a id="e-ctl-stock-149"></a>

### E-CTL-STOCK-149 · Prepare preview bundles

`automation` · trigger `called-by:make_serial_and_batch_bundles_for_preview` · applies to Stock transactions, Ledger previews · confidence high

Visit main rows before packed rows. For each populated table make return bundles first and then convert legacy serial and batch fields.

**Conditions**

- The items or packed items table is populated.

**Steps**

1. Visit main and then packed items.
2. For each populated table prepare returns before processing direct tracking fields.

**Evidence** [stock_controller.py L3011–3016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3011-L3016) `make_serial_and_batch_bundles_for_preview`

---

<a id="e-ctl-stock-150"></a>

### E-CTL-STOCK-150 · Preview movement split

`calculation` · trigger `called-by:get_sl_entries_for_preview` · applies to Stock transactions, Ledger previews · confidence high

Positive actual quantity becomes inward with outward zero. Otherwise outward is the absolute quantity and inward zero. Only a negative movement also derives an outgoing rate. Zero produces no division.

**Conditions**

- Select Stock Ledger Entries by voucher type and number without a cancellation filter.

**Formula**

Outgoing rate = stock value difference / signed actual quantity.

**Evidence** [stock_controller.py L3019–3035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3019-L3035) `get_sl_entries_for_preview`

---

<a id="e-ctl-stock-151"></a>

### E-CTL-STOCK-151 · Preview headers

`report` · trigger `called-by:get_columns` · applies to Stock transactions, Ledger previews · confidence high

Retain visible requested columns in report order. Use the source label, fixed width 110 and read-only mode. Treat masked fields as Data and otherwise keep the source type. Set currency options only for Currency columns.

**Conditions**

- The report field must be requested and visible. Masking overrides the column type.

**Evidence** [stock_controller.py L3042–3061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3042-L3061) `get_columns`

---

<a id="e-ctl-stock-152"></a>

### E-CTL-STOCK-152 · Preview cells

`report` · trigger `called-by:get_data` · applies to Stock transactions, Ledger previews · confidence high

For each result row emit values in requested field order. Replace every falsy value, including numeric zero, with blank text.

**Evidence** [stock_controller.py L3064–3073](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3064-L3073) `get_data`

---

<a id="e-ctl-stock-153"></a>

### E-CTL-STOCK-153 · Queue repost criterion

`validation` · trigger `called-by:StockController.repost_future_sle_and_gle` · applies to Stock transactions · confidence high

The check asks whether a voucher needs a background repost because it consumes the same item from the same warehouse more than once. It reads the uncancelled ledger rows of the voucher with a negative `actual_qty`. If no item and warehouse pair repeats, the answer is no. If any pair repeats, the answer is yes when any one of those consuming rows has a `stock_queue` other than the empty-list text, even a row whose own pair does not repeat.

**Conditions**

- Inspect only uncancelled negative stock movements for the voucher.

**Edge cases**

- A missing queue value is not equal to the empty-list text and therefore counts as a queue.
- The caller evaluates this only when the voucher is not being force reposted and no later ledger entry exists.

**Evidence** [stock_controller.py L3076–3102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3076-L3102) `repost_required_for_queue`; [stock_controller.py L2453–2453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2453-L2453) `StockController.repost_future_sle_and_gle`

---

<a id="e-ctl-stock-154"></a>

### E-CTL-STOCK-154 · Inspection candidates

`data-model` · trigger `api:erpnext.controllers.stock_controller.check_item_quality_inspection, called by the browser when it builds the inspection selection dialog` · applies to Quality Inspection, Stock transactions, Purchase Receipt, Purchase Invoice, Subcontracting Receipt, Sales Invoice, Delivery Note, Stock Entry · confidence high

The endpoint receives a document type, a document status and item rows, decoding the rows from JSON when they arrive as text, and returns the rows that may be offered for inspection. For a Stock Entry it returns every row, and for any other type outside the five below it returns none. For Purchase Receipt, Purchase Invoice and Subcontracting Receipt the Item flag is `inspection_required_before_purchase`, and for Sales Invoice and Delivery Note it is `inspection_required_before_delivery`. When the document status is 1 and the setting that allows inspection after the transaction is on, every row is returned. Otherwise only rows whose Item has the flag equal to 1 are returned, in their original order and with duplicates kept.

**Conditions**

- The Item filter applies to the five mapped document types unless `docstatus` equals 1 as an integer and `allow_to_make_quality_inspection_after_purchase_or_delivery` is on.

**Settings**

- Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery` (a check box with no default, so off) removes the Item filter on submitted documents of the five mapped types.

**Edge cases**

- A row without an `item_code`, or whose Item lacks the flag, is dropped when the filter applies.
- The function makes no permission check of its own.
- The browser further removes rows that already have an inspection and, for Stock Entry, rows that fail the purpose test (see [E-CTL-TRADE-298](/kb/rules/e-ctl-trade-3/#e-ctl-trade-298)).

**Evidence** [stock_controller.py L3105–3141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3105-L3141) `check_item_quality_inspection`; [stock_settings.json L487–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L487-L489) `<module>`; [transaction.js L3156–3163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3156-L3163) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-155"></a>

### E-CTL-STOCK-155 · Inspection sample ceiling

`validation` · trigger `api:erpnext.controllers.stock_controller.make_quality_inspections (POST)` · applies to Quality Inspection, Stock transactions · confidence high

Decode text input and compare each numeric sample size to numeric accepted quantity before creating its inspection. Equal values pass and this comparison has no separate lower bound.

**Conditions**

- The caller sends a POST request with items as a list or JSON string.

**Refused when**

- A larger sample stops processing with item name, sample and accepted quantity.

**Edge cases**

- Rows are checked and saved one at a time, so a failing row is reached only after the earlier rows were saved within the same request.
- A missing sample size or quantity is read as zero.

**Evidence** [stock_controller.py L3145–3162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3145-L3162) `make_quality_inspections`; [stock_controller.py L3144–3145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3144-L3145) `<module>`

---

<a id="e-ctl-stock-156"></a>

### E-CTL-STOCK-156 · Create inspections

`state` · trigger `api:erpnext.controllers.stock_controller.make_quality_inspections` · applies to Quality Inspection, Stock transactions · confidence high

Save a Quality Inspection for each input item in order without explicitly submitting it. Assign company, inspection type, session user as inspector, reference type and name, item code, description, numeric sample size, first newline-delimited serial or null, batch and child reference. Return the saved names.

**Conditions**

- The item passes the sample size check.

**Steps**

1. For each eligible input build an inspection using the current user and document links.
2. Save without submitting and collect the generated name.
3. Return the names in input order.

**Edge cases**

- The function performs no permission check of its own and saves without a permission bypass, so the standard create permission of the framework applies.
- The inspection is left in draft.

**Porting notes**

- The inspections of one request are expected to succeed or fail together through the framework request transaction.

**Evidence** [stock_controller.py L3164–3183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3164-L3183) `make_quality_inspections`; [stock_controller.py L3145–3153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3145-L3153) `make_quality_inspections`

---

<a id="e-ctl-stock-157"></a>

### E-CTL-STOCK-157 · Pending valuation work

`data-model` · trigger `called-by:is_reposting_pending` · applies to Stock transactions · confidence high

Test for any submitted Repost Item Valuation in Queued or In Progress status. The existence query does not restrict company or voucher.

**Conditions**

- Only submitted work with Queued or In Progress status qualifies.

**Edge cases**

- No caller of this function was found in the application source tree, so what a caller does with the answer is not established.

**Evidence** [stock_controller.py L3186–3189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3186-L3189) `is_reposting_pending`

---

<a id="e-ctl-stock-158"></a>

### E-CTL-STOCK-158 · Drop cached future information

`state` · trigger `called-by:make_sl_entries` · applies to Stock transactions · confidence high

The cached future-movement information of one voucher is discarded by voucher type and number. Ledger posting does this twice: before it primes the cache for the voucher, and again after all entries of the batch have been posted. A missing cache or key is harmless.

**Conditions**

- The local future ledger cache exists.

**Evidence** [stock_controller.py L3192–3194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3192-L3194) `invalidate_future_sle_cache`; [stock_ledger.py L285–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L285-L287) `make_sl_entries`; [stock_ledger.py L335–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L335-L335) `make_sl_entries`

---

<a id="e-ctl-stock-159"></a>

### E-CTL-STOCK-159 · Future movement lookup: cache and early answers

`data-model` · trigger `called-by:make_sl_entries, repost engine build, get_value_shift_for_future_sle, Bin update_qty and StockController.repost_future_sle_and_gle` · applies to Stock transactions · confidence high

The lookup answers whether later stock movements exist for the items and warehouses of a voucher. It keeps a request-local cache keyed by voucher type and number. A normal read answers no when the cache proves absence and yes when it proves presence; a locking read (`for_update`) neither reads nor fills the cache. When the caller supplies no ledger rows, the rows of the voucher are loaded, and if there are none the function returns nothing, which callers treat as no. A normal query stores the number of later rows for each item and warehouse found. The value returned after a query is the number of item and warehouse groups that have later rows.

**Conditions**

- Use the cache only for ordinary reads. Query the voucher if supplied movements are absent.

**Steps**

1. Check the ordinary read cache unless locking.
2. Load movements when absent and stop when there are none.
3. Execute the future movement query and cache ordinary counts only.

**Edge cases**

- After a normal query that finds nothing, the voucher keeps an empty map in the cache and later calls without rows answer no.
- Only the pairs found are stored, so a pair without later rows is recognised as absent only by its absence from the map.

**Evidence** [stock_controller.py L3197–3217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3197-L3217) `future_sle_exists`; [stock_controller.py L3245–3249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3245-L3249) `future_sle_exists`; [stock_ledger.py L285–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L285-L287) `make_sl_entries`; [stock_ledger.py L989–992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L989-L992) `update_entries_after.build`; [stock_ledger.py L3290–3294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3290-L3294) `get_value_shift_for_future_sle`; [bin.py L275–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L275-L276) `update_qty`; [stock_controller.py L2453–2453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2453-L2453) `StockController.repost_future_sle_and_gle`

---

<a id="e-ctl-stock-160"></a>

### E-CTL-STOCK-160 · Later stock movement ordering

`data-model` · trigger `called-by:future_sle_exists` · applies to Stock transactions · confidence high

Use the combined posting timestamp and store it on the arguments. Count later postings by item and warehouse. For equal posting times also include creations strictly later than the earliest creation for this voucher type and number, including cancelled records in that baseline. Without a baseline require strictly later posting. Only MariaDB locking reads force the item, warehouse, posting timestamp and creation index with an update lock.

**Conditions**

- A ledger row matches an affected item and warehouse, is uncancelled and has a different voucher number.

**Porting notes**

- Only MariaDB locking requests force the composite index and an update lock.

**Evidence** [stock_controller.py L3217–3249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3217-L3249) `future_sle_exists`; [stock_controller.py L3280–3287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3280-L3287) `get_voucher_sle_creation`

---

<a id="e-ctl-stock-161"></a>

### E-CTL-STOCK-161 · Cached absence

`validation` · trigger `called-by:validate_future_sle_not_exists` · applies to Stock transactions · confidence high

A missing voucher key does not establish absence. An existing empty voucher map or a specified item and warehouse pair missing from that map establishes that no future movement exists.

**Conditions**

- No ledger entries were supplied and a local cache exists.

**Evidence** [stock_controller.py L3252–3264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3252-L3264) `validate_future_sle_not_exists`

---

<a id="e-ctl-stock-162"></a>

### E-CTL-STOCK-162 · Cached presence

`data-model` · trigger `called-by:get_cached_data` · applies to Stock transactions · confidence high

Create an empty voucher map on first access. For an item request return true for an existing count including zero and false for an absent count. Without an item return the whole map.

**Conditions**

- An item-specific request tests the item and warehouse pair. A voucher-wide request returns the map.

**Evidence** [stock_controller.py L3267–3277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3267-L3277) `get_cached_data`

---

<a id="e-ctl-stock-163"></a>

### E-CTL-STOCK-163 · Voucher movements for repost

`data-model` · trigger `called-by:get_sle_entries_against_voucher` · applies to Stock transactions · confidence high

Select item and warehouse for all stock ledger rows matching voucher type and number in ascending creation order. Keep cancelled rows and repeated pairs.

**Conditions**

- Include every row for the requested voucher type and number.

**Evidence** [stock_controller.py L3290–3296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3290-L3296) `get_sle_entries_against_voucher`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-164"></a>

### E-CTL-STOCK-164 · Pair-preserving future filters

`data-model` · trigger `called-by:get_conditions_to_validate_future_sle` · applies to Stock transactions · confidence high

Group distinct item codes separately under each warehouse. Build one predicate per warehouse requiring that warehouse and membership in its item set, so cross-warehouse combinations are excluded.

**Evidence** [stock_controller.py L3299–3312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3299-L3312) `get_conditions_to_validate_future_sle`

---

<a id="e-ctl-stock-165"></a>

### E-CTL-STOCK-165 · Create valuation request

`automation` · trigger `called-by:StockController.repost_future_sle_and_gle, repost_actual_qty, stock balance correction and the cancelled-voucher ledger report` · applies to Repost Item Valuation · confidence high

Use an explicit basis if present, otherwise Transaction with a voucher number or Item and Warehouse without one. Copy voucher identity, item, warehouse, posting date and time, company, zero rate, landed cost and unchanged-entry choices. Ignore links and permissions, save and then submit Repost Item Valuation.

**Conditions**

- A supplied basis wins. Otherwise a populated voucher number selects transaction mode.

**Steps**

1. Select a basis and populate voucher and movement context.
2. Bypass link and permission checks, then save and submit.

**Edge cases**

- Only the listed fields are copied. A caller such as `repost_actual_qty` also passes `allow_negative_stock`, which this function does not copy to the request.
- `repost_actual_qty` asks for a repost from 1900-01-01 at 00:01, which covers the whole history of the item and warehouse.

**Evidence** [stock_controller.py L3315–3334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3315-L3334) `create_repost_item_valuation_entry`; [stock_controller.py L2464–2465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2464-L2465) `StockController.repost_future_sle_and_gle`; [stock_balance.py L69–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L69-L79) `repost_actual_qty`

---

<a id="e-ctl-stock-166"></a>

### E-CTL-STOCK-166 · Select item repost targets

`validation` · trigger `called-by:create_item_wise_repost_entries` · applies to Repost Item Valuation · confidence high

Use only the first occurrence of each item and warehouse. Skip Standard Cost when there is no subsequent stock reconciliation, passing voucher number and cancellation status into that lookup. Other valuation methods and affected reconciliations remain eligible. The voucher lookup groups stock entries by item and warehouse in ascending creation order without filtering cancellation. Use Item valuation method then Company method. For Standard Cost find the first uncancelled Stock Reconciliation for this pair under a different voucher number ordered by posting timestamp then creation. Require a strictly later timestamp or later creation on a tie, allowing equal timestamps without a creation baseline. MariaDB forces the chronological pair index and takes an update lock. If the first record is batch tracked or names a batch, retry requiring no batch flag and blank or null batch number because the grouped candidate supplies neither batch nor bundle.

**Conditions**

- Consider ledger candidates for the voucher in supplied order.

**Evidence** [stock_controller.py L3337–3367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3337-L3367) `create_item_wise_repost_entries`; [stock_ledger.py L724–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L724-L742) `get_items_to_be_repost`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [stock_ledger.py L3357–3370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3357-L3370) `get_next_reco_datetime_condition`; [stock_ledger.py L3373–3412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3373-L3412) `get_next_stock_reco`; [stock_ledger.py L3415–3416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3415-L3416) `is_batch_reco`; [stock_ledger.py L3419–3436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3419-L3436) `get_balance_setting_reco_condition`; [stock_ledger.py L3439–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3439-L3450) `get_batches_of_entry`

---

<a id="e-ctl-stock-167"></a>

### E-CTL-STOCK-167 · Submit item reposts

`automation` · trigger `called-by:StockController.repost_future_sle_and_gle when item_based_reposting is enabled in Stock Reposting Settings` · applies to Repost Item Valuation · confidence high

Set Item and Warehouse basis with item, warehouse and posting date and time from the movement. Forward zero rate, landed cost and skip unchanged options, all defaulting false. Bypass link and permission checks, submit and return the resulting document list. The function sets no company itself; the request validation takes it from the warehouse.

**Conditions**

- For each eligible item and warehouse pair, create a Repost Item Valuation.

**Steps**

1. Populate one item and warehouse request with the movement time and caller options.
2. Submit with the indicated bypass flags and collect each resulting document.

**Settings**

- Stock Reposting Settings `item_based_reposting` selects this per item and warehouse route instead of a single voucher request.

**Edge cases**

- The requests are submitted without a voucher type or number.

**Evidence** [stock_controller.py L3337–3343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3337-L3343) `create_item_wise_repost_entries`; [stock_controller.py L3369–3384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3369-L3384) `create_item_wise_repost_entries`; [stock_controller.py L2453–2461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2453-L2461) `StockController.repost_future_sle_and_gle`; [repost_item_valuation.py L108–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L108-L112) `RepostItemValuation.validate`; [repost_item_valuation.py L378–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L378-L381) `RepostItemValuation.set_company`

---

<a id="e-ctl-stock-168"></a>

### E-CTL-STOCK-168 · Submit accounting-only repost

`automation` · trigger `called-by:StockController.repost_future_sle_and_gle` · applies to Repost Item Valuation · confidence high

Create a Transaction valuation request by voucher type and number. Read company, posting date and time from that voucher, set accounting-only reposting and bypass link and permission checks. Submit and return the request.

**Conditions**

- Item based reposting is enabled, the repost is forced, no item and warehouse request was created, and the voucher is submitted (docstatus 1).

**Steps**

1. Load voucher timing and company into a transaction request.
2. Enable accounting alone, bypass links and permissions, submit and return the result.

**Evidence** [stock_controller.py L3387–3401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3387-L3401) `create_accounting_repost_entry`; [stock_controller.py L2455–2463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2455-L2463) `StockController.repost_future_sle_and_gle`

---

<a id="e-ctl-stock-169"></a>

### E-CTL-STOCK-169 · Transfer bundle identity

`defaulting` · trigger `called-by:StockController.make_package_for_transfer and SerialBatchBundle.make_serial_batch_no_bundle_for_material_transfer` · applies to Serial and Batch Bundle · confidence high

Copy the named bundle into draft, clear cancellation and use the specified company or inherited company, destination warehouse and requested direction defaulting to Inward. Clear the detail if voucher type changes. Replace type and set voucher number to blank for new or cancelled vouchers, otherwise to the supplied number.

**Conditions**

- The detail is cleared on a type change and voucher number is suppressed for new or cancelled callers.

**Edge cases**

- The transit case passes `is_new` false, `docstatus` 1, submission enabled, the ledger warehouse and Inward or Outward from the sign of the ledger quantity, then stores the new bundle on the ledger entry.

**Evidence** [stock_controller.py L3404–3423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3404-L3423) `make_bundle_for_material_transfer`; [stock_controller.py L1431–1445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1431-L1445) `StockController.make_package_for_transfer`; [serial_batch_bundle.py L164–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L164-L174) `SerialBatchBundle.make_serial_batch_no_bundle_for_material_transfer`

---

<a id="e-ctl-stock-170"></a>

### E-CTL-STOCK-170 · Select copied entries

`state` · trigger `called-by:make_bundle_for_material_transfer` · applies to Serial and Batch Bundle · confidence high

Append optional second bundle entries without default fields. Remove excluded serials then deduct excluded batch quantities. Only without serial tracking and with a nonzero limit, trim from the requested end. Renumber from one and, only without serial tracking and with a nonzero total, adjust entries to that total.

**Conditions**

- Inclusion and exclusions require the corresponding input. Quantity trimming and total adjustment require nonzero requests and no serial tracking.

**Steps**

1. Combine bundles, then apply serial and batch exclusions.
2. Trim eligible quantities from the selected end.
3. Renumber rows and apply any eligible overall total.

**Evidence** [stock_controller.py L3425–3443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3425-L3443) `make_bundle_for_material_transfer`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-171"></a>

### E-CTL-STOCK-171 · Finalize transfer bundle

`state` · trigger `called-by:make_bundle_for_material_transfer` · applies to Serial and Batch Bundle · confidence high

Normalize child quantities and value changes to absolute values, negating both and setting outward only for Outward. Copy warehouse, posting timestamp, voucher identity and detail, direction and item onto children. Refresh incoming rate then totals, bypass permissions and validation, and save if `do_not_submit` is set. Otherwise submit and check future entries unless the caller voucher is cancelled. Return the bundle name. The recalculation overwrites each entry value change with its signed quantity times its incoming rate, and sets the bundle total quantity, total amount and average rate (total amount divided by total quantity when the quantity is not zero). The rate refresh does nothing for a transaction type other than Inward or Outward or for Installation Note, Job Card, Maintenance Schedule and Pick List vouchers.

**Conditions**

- Only Outward flips signs. Suppression of submission saves a draft. Future checking requires submission and a noncancelled caller.
- The future-entry check itself is skipped for landed cost voucher processing and for adjustment vouchers.

**Steps**

1. Apply direction and copy movement references onto each entry.
2. Refresh the rate and recalculate quantity and amount.
3. Set bypass flags and either save or submit, checking future entries after qualifying submissions.

**Refused when**

- After submitting, when the caller voucher is not cancelled, the bundle future-entry check refuses the operation if later entries use the same serial numbers, or later stock reconciliations or batch movements conflict, and the message asks the user to deal with those later transactions first.

**Evidence** [stock_controller.py L3445–3473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3445-L3473) `make_bundle_for_material_transfer`; [serial_and_batch_bundle.py L1243–1252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1243-L1252) `SerialandBatchBundle.check_future_entries_exists`; [serial_and_batch_bundle.py L1311–1321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1311-L1321) `SerialandBatchBundle.check_future_entries_exists`; [serial_and_batch_bundle.py L1614–1626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1614-L1626) `SerialandBatchBundle.calculate_qty_and_amount`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-172"></a>

### E-CTL-STOCK-172 · Deduct excluded batches

`calculation` · trigger `called-by:remove_batch_qty` · applies to Serial and Batch Bundle · confidence high

Process entries in order against a copy of the exclusions defaulting to zero per batch. Deduct the lesser of absolute row quantity and remaining exclusion from both. Round row remainder at entry quantity precision and retain only positive remainders.

**Formula**

Retained quantity = round(abs(quantity) − min(abs(quantity), exclusion remaining), entry precision).

**Evidence** [stock_controller.py L3476–3490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3476-L3490) `remove_batch_qty`

---

<a id="e-ctl-stock-173"></a>

### E-CTL-STOCK-173 · Limit bundle movement

`calculation` · trigger `called-by:keep_entries_up_to_qty` · applies to Serial and Batch Bundle · confidence high

Start with absolute requested quantity and walk forward unless `from_last_entry` requests reverse traversal. Stop when the balance is nonpositive. Take up to the balance per entry, round the remaining balance at entry quantity precision and restore original order among retained entries. No shortage error is raised here.

**Conditions**

- The absolute request has a positive remainder. The last-entry flag selects reverse traversal.

**Formula**

Take = min(abs(entry quantity), remaining).

**Evidence** [stock_controller.py L3493–3508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3493-L3508) `keep_entries_up_to_qty`

---

<a id="e-ctl-stock-174"></a>

### E-CTL-STOCK-174 · Reconstruct submission and cancellation times

`data-model` · trigger `called-by:get_ledger_entry_times` · applies to Stock Reservation Entry · confidence high

For each voucher detail use minimum stock ledger creation time as submission. Only for cancelled status use maximum creation as cancellation. Both aggregates include all ledger entries matching the detail.

**Conditions**

- Include only matching detail records. Set a cancellation time only for cancelled status.

**Evidence** [stock_controller.py L3511–3527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3511-L3527) `get_ledger_entry_times`; [stock_controller.py L3517–3522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3517-L3522) `get_ledger_entry_times.get_entry_time`

---

<a id="e-ctl-stock-175"></a>

### E-CTL-STOCK-175 · Collapse usage joins

`data-model` · trigger `called-by:group_reservation_usage` · applies to Stock Reservation Entry · confidence high

Keep one record per reservation key and voucher row in first occurrence order. Take numeric quantity, field, optional detail restriction, row, voucher and timestamps once. Start with empty serials, batch totals and shares, adding tracking data from every joined entry.

**Conditions**

- Group by key and detail and initialize a usage only on its first occurrence.

**Evidence** [stock_controller.py L3530–3550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3530-L3550) `group_reservation_usage`

---

<a id="e-ctl-stock-176"></a>

### E-CTL-STOCK-176 · Accumulate replay tracking

`calculation` · trigger `called-by:group_reservation_usage and StockController.set_cancelled_serial_batch_usage` · applies to Stock Reservation Entry · confidence high

Add each populated serial to a set. Independently accumulate absolute numeric quantities by populated batch. Missing identifiers add nothing.

**Conditions**

- The serial and batch fields each contribute only when populated.

**Formula**

Batch usage = sum of absolute quantities for the batch.

**Evidence** [stock_controller.py L3553–3557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3553-L3557) `add_serial_batch_to_usage`; [stock_controller.py L2755–2758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2755-L2758) `StockController.set_cancelled_serial_batch_usage`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-177"></a>

### E-CTL-STOCK-177 · Replay chronology

`state` · trigger `called-by:replay_reservation_usage` · applies to Stock Reservation Entry · confidence high

Create a submission event per usage and cancellation events for dated cancellations except the voucher currently being undone. Sort by timestamp with submissions first on ties. Take shares at submission and release them at cancellation. Return the current voucher's usages still allocated.

**Conditions**

- Every submission participates. A cancellation event requires a timestamp and a different voucher from the one being cancelled.

**Steps**

1. Combine all submissions with previous cancellation events.
2. Apply shares or give them back in event order.
3. Return the usages whose reversal was deferred.

**Evidence** [stock_controller.py L3560–3576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3560-L3576) `replay_reservation_usage`

---

<a id="e-ctl-stock-178"></a>

### E-CTL-STOCK-178 · Apply historically eligible shares

`state` · trigger `called-by:take_reservation_usage` · applies to Stock Reservation Entry · confidence high

In reservation order calculate and apply each eligible share. Record the reservation and share for subsequent reversal. Equal creation and submission times do not qualify.

**Conditions**

- The usage has no detail restriction or matches the reservation detail and the reservation was created strictly before usage submission.

**Edge cases**

- A usage with no detail restriction, which is every usage except component returns, may draw on any reservation of the key.

**Evidence** [stock_controller.py L3579–3588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3579-L3588) `take_reservation_usage`

---

<a id="e-ctl-stock-179"></a>

### E-CTL-STOCK-179 · Give back exact shares

`state` · trigger `called-by:give_back_reservation_usage` · applies to Stock Reservation Entry · confidence high

Reapply every recorded reservation and share with negative sign. This removes its original usage without reallocating to another reservation.

**Evidence** [stock_controller.py L3591–3593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3591-L3593) `give_back_reservation_usage`

---

<a id="e-ctl-stock-180"></a>

### E-CTL-STOCK-180 · Replay share calculation

`calculation` · trigger `called-by:take_reservation_share` · applies to Stock Reservation Entry · confidence high

For ordinary reservations take the lesser of open quantity and remaining usage. For tracked serials take one for each undelivered matching serial and discard it from usage. For batches take the lesser of undelivered child quantity and remaining batch usage, reducing the latter. Record child shares, sum them and reduce remaining usage by the share without a separate tracked quantity cap.

**Conditions**

- Quantity basis uses open quantity. Serial and Batch basis uses serial membership for serialized items and batch availability otherwise.

**Edge cases**

- There is no floor at zero: a reservation or child entry already used beyond its quantity yields a negative share, which increases the remaining usage.
- A serial that is already delivered is left in the usage and may match no later entry.

**Formula**

Remaining usage = prior usage − share quantity.

**Evidence** [stock_controller.py L3596–3616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3596-L3616) `take_reservation_share`

---

<a id="e-ctl-stock-181"></a>

### E-CTL-STOCK-181 · Round replay adjustments

`calculation` · trigger `called-by:apply_reservation_share` · applies to Stock Reservation Entry · confidence high

For each child adjust delivered quantity by its signed share or zero. Adjust the named parent field by the signed total. Round each at its own field precision, using positive sign by default.

**Formula**

Updated field = round(prior value + sign × applicable share, field precision).

**Evidence** [stock_controller.py L3619–3626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3619-L3626) `apply_reservation_share`

---

<a id="e-ctl-stock-182"></a>

### E-CTL-STOCK-182 · Reservation capacity

`calculation` · trigger `called-by:get_reservation_open_qty` · applies to Stock Reservation Entry · confidence high

Subtract delivery, transfer and consumption from reserved quantity as numeric values. Return the signed remainder without flooring or explicit rounding.

**Formula**

Open quantity = `reserved_qty` − `delivered_qty` − `transferred_qty` − `consumed_qty`.

**Evidence** [stock_controller.py L3629–3636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3629-L3636) `get_reservation_open_qty`

---

<a id="e-ctl-stock-183"></a>

### E-CTL-STOCK-183 · Balance last bundle entry

`calculation` · trigger `called-by:set_entries_total_qty` · applies to Stock transactions · confidence high

Set only the final entry to the difference between absolute requested total and the absolute quantities preceding it. There is no floor or rounding. The transfer caller then takes absolute values, so a negative residual will change magnitude totals. An empty collection has no final entry and fails.

**Conditions**

- The operation assumes at least one entry.

**Formula**

Last quantity = abs(total) − sum of preceding absolute quantities.

**Evidence** [stock_controller.py L3639–3641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3639-L3641) `set_entries_total_qty`; [stock_controller.py L3442–3452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3442-L3452) `make_bundle_for_material_transfer`

---

<a id="e-ctl-stock-184"></a>

### E-CTL-STOCK-184 · Inventory account per item

`defaulting` · trigger `called-by:StockController.get_item_wise_inventory_account_map over the items, packed items, supplied items and stock items tables` · applies to Stock transactions · confidence high

When an inventory account is needed per item, each row contributes its raw material code (`rm_item_code`) if it has one, otherwise its `item_code`. Empty codes and codes already resolved are skipped. For the code, the default inventory account of the company is looked up in the item defaults first, then in the item group defaults, then in the brand defaults, and the first non-empty `default_inventory_account` is kept together with its `inventory_account_currency`. An item with no account at any level is left out of the result, and the company itself is not a fallback here.

**Conditions**

- Only populated and still unresolved item codes are considered.

**Settings**

- Company `enable_item_wise_inventory_account` makes the voucher use this map instead of warehouse accounts.

**Evidence** [stock_controller.py L3644–3687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3644-L3687) `get_item_wise_inventory_account_map`; [stock_controller.py L304–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L304-L309) `StockController.get_item_wise_inventory_account_map`; [stock_controller.py L315–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L315-L315) `StockController.use_item_inventory_account`; [item.py L1720–1730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1720-L1730) `get_item_defaults`; [item_group.py L90–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L90-L100) `get_item_group_defaults`; [brand.py L34–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.py#L34-L45) `get_brand_defaults`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-185"></a>

### E-CTL-STOCK-185 · Stock expense defaults

`defaulting` · trigger `called-by:StockController.append_expenses_added_to_stock_pair` · applies to Stock transactions · confidence high

The function resolves the Expenses Added To Stock account and its contra account for an item and company. It starts with both values from the item defaults row of that company. If the expense account is empty it replaces both values with those of the item group defaults row, and if the expense account is still empty it replaces both with the brand defaults row. Each value that is still empty is then filled independently from the Company record. It returns the pair even when a value remains empty; the caller decides whether to refuse (see [E-CTL-STOCK-056](/kb/rules/e-ctl-stock-1/#e-ctl-stock-056)).

**Conditions**

- The move to item group and then brand defaults depends only on whether `expenses_added_to_stock_account` is empty; the contra account alone never triggers it.
- The Company fallback tests each of the two accounts separately.

**Steps**

1. Take both accounts from the item defaults of the company.
2. If the expense account is empty, take both from the item group defaults of the company.
3. If it is still empty, take both from the brand defaults of the company.
4. Fill each empty account from the Company record.

**Settings**

- Company `expenses_added_to_stock_account` and `expenses_added_to_stock_contra_account` supply the final defaults.

**Edge cases**

- An item level contra account without an item level expense account is discarded when the group or brand row is read.
- An expense account set at item level with no contra account takes the contra from the Company, bypassing group and brand contra accounts.
- Only the item's own item group is consulted, not its parent groups; an item without a brand has no brand defaults.

**Porting notes**

- The function is decorated with `request_cache`, so the pair for an item and company is computed once per request.

**Evidence** [stock_controller.py L3690–3714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3690-L3714) `get_expenses_added_to_stock_accounts`; [item.py L1720–1730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1720-L1730) `get_item_defaults`; [item_group.py L90–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L90-L100) `get_item_group_defaults`; [brand.py L34–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.py#L34-L45) `get_brand_defaults`; [stock_controller.py L1190–1191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1190-L1191) `StockController.append_expenses_added_to_stock_pair`

---

<a id="e-ctl-stock-186"></a>

### E-CTL-STOCK-186 · Minimum future batch balance

`calculation` · trigger `called-by:get_lowest_batch_qty_after` · applies to Stock transactions · confidence high

The result is the lowest quantity a batch will have in a warehouse from a given instant onwards. It starts from the batch balance at that instant, with negative balances kept and no check against later batches. That balance adds bundled ledger quantities and direct batch ledger quantities of uncancelled entries up to and including the instant, and counts only batches that have no expiry date or expire on or after that date; bundled quantities of disabled batches are also left out. It then takes uncancelled ledger entries strictly after the instant in the same warehouse, sums the matching bundle entry quantities per posting time, voucher type and voucher number, adds them in time order (earliest creation first on equal times), and keeps the lowest running value including the starting balance. The later movements include only bundled entries and apply no expiry or disabled test.

**Conditions**

- The caller checks reserved batches and passes the later of the voucher posting time and the current time.

**Settings**

- Stock Settings `pick_serial_and_batch_based_on` is passed to the balance routine and only affects ordering there, not the total.

**Edge cases**

- The balance routine also applies point of sale and stock reservation deductions, but both filter on an item code that this call does not supply.
- Direct batch ledger entries after the instant are not counted in the running balance.

**Formula**

Lowest balance = minimum of starting balance and all cumulative balances after voucher groups.

**Evidence** [stock_controller.py L3717–3749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3717-L3749) `get_lowest_batch_qty_after`; [serial_and_batch_bundle.py L3829–3844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3829-L3844) `get_batch_qty_for_stock`; [serial_and_batch_bundle.py L3847–3913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3847-L3913) `get_auto_batch_nos`; [serial_and_batch_bundle.py L4040–4106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4040-L4106) `get_available_batches`; [serial_and_batch_bundle.py L4390–4454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4390-L4454) `get_stock_ledgers_batches`; [serial_and_batch_bundle.py L4582–4584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4582-L4584) `get_expiry_from`; [serial_and_batch_bundle.py L3692–3776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3692-L3776) `get_reserved_batches_for_pos`; [serial_and_batch_bundle.py L3779–3826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3779-L3826) `get_reserved_batches_for_sre`; [stock_controller.py L1883–1892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1883-L1892) `StockController.validate_reserved_batches`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-stock-187"></a>

### E-CTL-STOCK-187 · Unusable outward batches

`data-model` · trigger `called-by:StockController.validate_outward_bundle_batches` · applies to Stock transactions · confidence high

Join entries to their bundle and Batch. Return bundle, batch, expiry and disabled state only for requested outward bundles satisfying the unusable condition. No document status restriction or deduplication is added.

**Conditions**

- The requested bundle is outward, its entry resolves to a Batch and the unusable predicate holds.
- The caller runs only for a voucher that is not a return, has a posting date and is not being cancelled, on rows with a bundle and a quantity above zero, and passes no posting date when expiry is not to be checked.

**Evidence** [stock_controller.py L3752–3770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3752-L3770) `get_unusable_outward_bundle_batches`; [stock_controller.py L471–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L471-L486) `StockController.validate_outward_bundle_batches`

---

<a id="e-ctl-stock-188"></a>

### E-CTL-STOCK-188 · Unusable batch predicate

`validation` · trigger `called-by:unusable_batch_condition` · applies to Stock transactions · confidence high

Without a posting date select disabled batches only. With a date also select expiry strictly earlier than that date. Expiry on the posting date alone does not qualify.

**Conditions**

- Disabling always qualifies. Expiry qualifies only when earlier than a supplied posting date.

**Evidence** [stock_controller.py L3773–3777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3773-L3777) `unusable_batch_condition`

---

<a id="e-ctl-stock-189"></a>

### E-CTL-STOCK-189 · Aggregate signed picks

`calculation` · trigger `called-by:add_picked_batches` · applies to Stock transactions · confidence high

Initialize a record per batch and warehouse with zero quantity when absent. Add each entry's signed quantity to the existing record and ignore entries lacking a batch.

**Conditions**

- An entry has a batch number.

**Formula**

New picked quantity = prior picked quantity + entry quantity.

**Evidence** [stock_controller.py L3780–3787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3780-L3787) `add_picked_batches`

---

<a id="e-ctl-stock-190"></a>

### E-CTL-STOCK-190 · Choose subcontracting model

`data-model` · trigger `called-by:SubcontractingController.__init__` · applies to Subcontracting transactions · confidence high

The old flow flag takes precedence and selects Purchase Order, `purchase_order`, `po_detail` and Purchase Receipt Item Supplied and Purchase Order Item Supplied tables. Otherwise Subcontracting Inward Order uses `subcontracting_inward_order` and `scio_detail` without supplied table mappings. All other cases use Subcontracting Order, `subcontracting_order`, `sco_rm_detail` and Subcontracting Receipt Supplied Item and Subcontracting Order Supplied Item tables.

**Conditions**

- The old flow flag takes priority over inward order type and the ordinary default.

**Evidence** [subcontracting_controller.py L41–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L41-L70) `SubcontractingController.__init__`

---

<a id="e-ctl-stock-191"></a>

### E-CTL-STOCK-191 · Prepare dedicated documents

`automation` · trigger `before_validate` · applies to Subcontracting Receipt, Subcontracting Inward Order, Subcontracting Order · confidence high

For Subcontracting Order, Subcontracting Inward Order and Subcontracting Receipt, before validation the service items, items, supplied items and received items tables drop rows that have neither `item_code` nor `main_item_code` and are renumbered from 1. Then every item row with no conversion factor gets 1. Other document types get neither action here.

**Conditions**

- The document is Subcontracting Order, Subcontracting Inward Order or Subcontracting Receipt.

**Steps**

1. Remove rows without item identity.
2. Set missing conversion factors.

**Evidence** [subcontracting_controller.py L72–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L72-L79) `SubcontractingController.before_validate`; [subcontracting_controller.py L555–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L555-L564) `SubcontractingController.remove_empty_rows`; [subcontracting_controller.py L566–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L566-L569) `SubcontractingController.set_items_conversion_factor`

---

<a id="e-ctl-stock-192"></a>

### E-CTL-STOCK-192 · Dedicated validation path

`automation` · trigger `validate` · applies to Subcontracting Receipt, Subcontracting Inward Order, Subcontracting Order · confidence high

Check items and generate received materials for inward orders or supplied materials otherwise. Then check warehouse companies and refresh raw material valuation. Only other types call inherited validation here.

**Conditions**

- Subcontracting Order, Subcontracting Receipt and Subcontracting Inward Order use dedicated validation.

**Steps**

1. Validate finished items and build the appropriate raw material table.
2. Validate linked warehouse companies.
3. Refresh raw material valuation.

**Evidence** [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`

---

<a id="e-ctl-stock-193"></a>

### E-CTL-STOCK-193 · Additional cost currency

`validation` · trigger `called-by:SubcontractingController.validate_additional_cost_accounts` · applies to Subcontracting transactions · confidence high

Compare the account currency to company currency on each populated account. Empty accounts bypass this comparison. Subcontracting Order invokes this during validation and Subcontracting Receipt only for nonreturns.

**Conditions**

- An additional cost row specifies an expense account.

**Refused when**

- A mismatch stops processing and identifies the row, account and required company currency.

**Evidence** [subcontracting_controller.py L94–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L94-L104) `SubcontractingController.validate_additional_cost_accounts`; [subcontracting_order.py L127–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L127-L136) `SubcontractingOrder.validate`; [subcontracting_receipt.py L184–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L184-L192) `SubcontractingReceipt.validate`

---

<a id="e-ctl-stock-194"></a>

### E-CTL-STOCK-194 · Warehouse company scope

`validation` · trigger `validate` · applies to Subcontracting transactions · confidence high

Gather distinct Warehouse link values from the parent schema and all child table link fields. For each nonempty warehouse call company validation with the document company. Empty links are ignored.

**Conditions**

- Only populated links whose metadata targets Warehouse qualify.

**Refused when**

- When the warehouse has a company different from the document company, refuse and identify the warehouse and expected company.

**Edge cases**

- A warehouse record without a company passes the check.

**Evidence** [subcontracting_controller.py L106–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L106-L118) `SubcontractingController.validate_company_of_warehouses`; [utils.py L644–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L650) `validate_warehouse_company`

---

<a id="e-ctl-stock-195"></a>

### E-CTL-STOCK-195 · Revalue receipt materials

`calculation` · trigger `called-by:SubcontractingController.set_valuation_rate_for_rm` · applies to Subcontracting Receipt · confidence high

During validation of a Subcontracting Receipt the rate of every supplied item row is recalculated. A row is changed only when the new and stored rates differ at the precision of the supplied item `rate` field; it then takes the unrounded new rate and an `amount` of consumed quantity times that rate. If any row changed, the receipt quantities and amounts are recalculated once: every supplied amount is recomputed, the amounts are summed by finished item row, and each finished row with a nonzero accepted `qty` and a sum gets `rm_supp_cost` equal to the sum and `rm_cost_per_qty` equal to the sum divided by `received_qty`, or by `qty` when received is zero. The remaining output costing follows [E-CTL-STOCK-424](/kb/rules/e-ctl-stock-4/#e-ctl-stock-424) and [E-CTL-STOCK-425](/kb/rules/e-ctl-stock-4/#e-ctl-stock-425). Other document types do nothing here.

**Conditions**

- The voucher is a Subcontracting Receipt and a computed rate differs from the stored rate at supplied item rate precision.

**Formula**

Amount = numeric consumed quantity × numeric new rate.

**Evidence** [subcontracting_controller.py L120–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L120-L132) `SubcontractingController.set_valuation_rate_for_rm`; [subcontracting_receipt.py L1228–1243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1228-L1243) `SubcontractingReceipt.calculate_items_qty_and_amount`

---

<a id="e-ctl-stock-196"></a>

### E-CTL-STOCK-196 · Supplied rate precedence

`calculation` · trigger `called-by:SubcontractingController.set_valuation_rate_for_rm, and the repost engine for raw materials brought back by a Subcontracting Receipt return` · applies to Subcontracting Receipt · confidence high

The rate of each supplied item row is chosen in row order. For a return, and unless the raw material uses Standard Cost, the rate the original receipt consumed at is sought: first by the returned serial numbers or batches, then, only if that gives nothing, by the quantity-weighted rate of the original finished row and material. A row belonging to a finished row that returns rejected quantity takes a rate of 0, unless the material uses Standard Cost, because its cost already sits in the accepted quantity. Otherwise the recovered rate is used when there is one, even if it is zero, and in all other cases the incoming valuation rate is used ([E-CTL-STOCK-387](/kb/rules/e-ctl-stock-4/#e-ctl-stock-387) and [E-CTL-STOCK-388](/kb/rules/e-ctl-stock-4/#e-ctl-stock-388)). The valuation method comes from the Item, then the Company.

**Conditions**

- Original cost recovery requires a nonstandard return. A nonstandard rejected reference takes priority over all recovered rates.

**Edge cases**

- A rejected-quantity return row is one flagged `return_qty_from_rejected_warehouse` whose warehouse is set and equals the rejected warehouse of the original receipt row.
- When the repost engine revalues a returned material it calls this for the single supplied row of the ledger entry, for Subcontracting Receipt entries with a positive quantity and a dependant detail number.

**Formula**

Selected rate = zero for nonstandard rejected references, otherwise first available eligible identity, aggregate or incoming rate.

**Evidence** [subcontracting_controller.py L134–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L134-L161) `SubcontractingController.get_supplied_item_rates`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [subcontracting_controller.py L517–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L517-L536) `SubcontractingController.get_rejected_return_rows`; [sales_and_purchase_return.py L1444–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1444-L1450) `is_rejected_subcontracting_return`; [stock_ledger.py L2242–2247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2242-L2247) `update_entries_after.is_returned_supplied_item`; [stock_ledger.py L2250–2253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2250-L2253) `update_entries_after.get_returned_supplied_item_rate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-197"></a>

### E-CTL-STOCK-197 · Identity return valuation

`calculation` · trigger `called-by:SubcontractingController.get_serial_batch_return_rate` · applies to Subcontracting Receipt · confidence high

With a bundle match serial and batch pairs and weight each by absolute entry quantity. Otherwise case-fold parsed serials and match the serial display number case-insensitively, or match a populated batch if no serials were parsed. Give each direct match unit weight. Discard unmatched identities and return no rate if total weight is zero.

**Conditions**

- A bundle takes precedence over direct fields. Direct serials take precedence over batch matching. Only matched identities contribute.

**Formula**

Rate = round(sum of identity rate × weight / sum of weights, row rate precision).

**Evidence** [subcontracting_controller.py L163–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L163-L188) `SubcontractingController.get_serial_batch_return_rate`

---

<a id="e-ctl-stock-198"></a>

### E-CTL-STOCK-198 · Incoming valuation request

`calculation` · trigger `called-by:SubcontractingController.get_supplied_item_rate_args` · applies to Subcontracting Receipt · confidence high

Supply raw material, supplier warehouse, posting date and time, voucher and detail identity, company, bundle, batch, serial and direct field flag. Negate consumed quantity on ordinary receipts and preserve its numeric sign on returns.

**Edge cases**

- Return rows hold negative consumption, so the lookup quantity is negative both for ordinary receipts and for returns.
- The request asks for no zero-rate allowance and carries no creation time.

**Formula**

Lookup quantity = consumed quantity × (1 on returns, −1 otherwise).

**Evidence** [subcontracting_controller.py L190–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L190-L207) `SubcontractingController.get_supplied_item_rate_args`

---

<a id="e-ctl-stock-199"></a>

### E-CTL-STOCK-199 · Original material rate

`calculation` · trigger `called-by:SubcontractingController.get_consumed_rates_for_return` · applies to Subcontracting Receipt · confidence high

Group original supplied rows with nonzero consumption by finished detail reference and raw material. Compute their signed quantity-weighted rate in the database and convert the result to numeric. Without the return and reference return an empty map.

**Conditions**

- A return identifies its original receipt.

**Edge cases**

- There is no explicit guard against a zero sum of nonzero quantities.

**Formula**

Rate = sum(rate × consumed quantity) / sum(consumed quantity).

**Evidence** [subcontracting_controller.py L209–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L209-L228) `SubcontractingController.get_consumed_rates_for_return`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-200"></a>

### E-CTL-STOCK-200 · Returnable material inventory

`data-model` · trigger `called-by:SubcontractingController.get_returnable_raw_materials` · applies to Subcontracting Receipt · confidence high

Read original received quantities by detail and previous returns. Traverse original nonzero supplied consumption by index. Group by reference and raw material, retaining first main code, raw code, name, description, stock unit and bill detail. Sum signed consumption and attach original received quantity and absolute earlier finished and material totals. Missing receipt and prior totals convert to zero. Neither original child query adds a status predicate.

**Conditions**

- A Subcontracting Receipt is a return against an original. Otherwise the result is empty.

**Evidence** [subcontracting_controller.py L233–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L233-L276) `SubcontractingController.get_returnable_raw_materials`; [subcontracting_controller.py L230–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L230-L231) `SubcontractingController.is_subcontracting_receipt_return`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`

---

<a id="e-ctl-stock-201"></a>

### E-CTL-STOCK-201 · Prior receipt returns

`calculation` · trigger `called-by:SubcontractingController.get_qty_taken_back_by_earlier_returns` · applies to Subcontracting Receipt · confidence high

Sum received quantity by original receipt detail. Join supplied consumption to the corresponding return item and sum by original detail and material. Return both maps without an explicit current voucher exclusion.

**Conditions**

- Include submitted return receipts against the same original.

**Formula**

Finished total = sum of received quantities. Material total = sum of consumed quantities.

**Evidence** [subcontracting_controller.py L278–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L278-L311) `SubcontractingController.get_qty_taken_back_by_earlier_returns`

---

<a id="e-ctl-stock-202"></a>

### E-CTL-STOCK-202 · Allocate a rebuilt return row

`state` · trigger `called-by:SubcontractingController.set_materials_for_subcontracted_items rebuild of a Subcontracting Receipt return` · applies to Subcontracting Receipt · confidence high

When a return row is rebuilt, each raw material that the original receipt consumed for that finished row is handled in turn. The absolute received quantity of the return row is first added to the finished quantity already returned, so two return rows of one receipt row cannot take the same material twice. The quantity to take back, which is zero or negative, is computed from that running total ([E-CTL-STOCK-205](/kb/rules/e-ctl-stock-2/#e-ctl-stock-205)) and subtracted from the returned material tally, which increases the tally by its size. A supplied row is added only when the quantity is not zero.

**Conditions**

- There are returnable materials under the linked original receipt detail.

**Evidence** [subcontracting_controller.py L313–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L313-L321) `SubcontractingController.add_returned_raw_materials`; [subcontracting_controller.py L1508–1513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1508-L1513) `SubcontractingController.__set_supplied_or_received_items`

---

<a id="e-ctl-stock-203"></a>

### E-CTL-STOCK-203 · Account for retained rows

`calculation` · trigger `called-by:SubcontractingController.set_materials_for_subcontracted_items rebuild` · applies to Subcontracting Receipt · confidence high

For each raw material add absolute received quantity to cumulative finished returns. Increase returned material by absolute consumption from all supplied rows matching this row name and raw material.

**Conditions**

- A kept row is a row that is not rebuilt: when some rows changed, every row not named as changed; when supplied rows already exist and nothing changed, every row. No row is kept when the document is the order type itself.

**Formula**

Material increment = sum of absolute matching consumption.

**Evidence** [subcontracting_controller.py L323–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L323-L334) `SubcontractingController.count_kept_return_rows`; [subcontracting_controller.py L1497–1507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1497-L1507) `SubcontractingController.__set_supplied_or_received_items`

---

<a id="e-ctl-stock-204"></a>

### E-CTL-STOCK-204 · Material return cap

`validation` · trigger `validate` · applies to Subcontracting Receipt · confidence high

Sum absolute current consumption per key. Compare previous returned quantity plus this sum less original consumption after rounding the difference at supplied consumption precision. Skip unknown keys and allow equality.

**Conditions**

- Subcontracting Receipt runs this check when the action is submission.
- The current supplied rows map to a known original receipt detail and raw material.

**Refused when**

- A positive rounded excess blocks the return and identifies the original receipt and material, advising regeneration of the raw material table.

**Evidence** [subcontracting_controller.py L336–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L336-L354) `SubcontractingController.validate_returned_raw_materials`; [subcontracting_receipt.py L220–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L220-L239) `SubcontractingReceipt.validate`

---

<a id="e-ctl-stock-205"></a>

### E-CTL-STOCK-205 · Cumulative proportional return

`calculation` · trigger `called-by:SubcontractingController.get_return_consumed_qty` · applies to Subcontracting Receipt · confidence high

Divide cumulative finished returns by original received quantity and cap at one, using one when original quantity is zero. Round original consumption times this share at supplied consumption precision. For serialized items or whole-number stock units round that target upward and cap at original consumption. Subtract already returned material and round again, never allowing a positive consumption on return.

**Conditions**

- The received quantity must be nonzero to divide. A serial flag or a whole-number unit triggers upward rounding.

**Steps**

1. Compute and cap the cumulative finished fraction.
2. Round cumulative material entitlement, adjusting indivisible units upward within the consumed total.
3. Subtract prior returns, round the difference and negate only its positive part.

**Settings**

- Item `has_serial_no` or UOM `must_be_whole_number` forces indivisible allocation.

**Formula**

Signed consumption = −max(round(target − previous returns, consumption precision), zero).

**Evidence** [subcontracting_controller.py L356–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L356-L368) `SubcontractingController.get_return_consumed_qty`

---

<a id="e-ctl-stock-206"></a>

### E-CTL-STOCK-206 · Available return identities

`data-model` · trigger `called-by:SubcontractingController.validate_returned_serial_batches and the supplied material rebuild` · applies to Subcontracting Receipt · confidence high

For each consumed identity group retain only entries with quantity strictly positive after rounding to Serial and Batch Entry quantity precision. Keep even keys whose filtered lists are empty.

**Conditions**

- The identity balance must round strictly above zero.

**Evidence** [subcontracting_controller.py L370–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L370-L377) `SubcontractingController.get_returnable_serial_batches`; [subcontracting_controller.py L475–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L475-L475) `SubcontractingController.validate_returned_serial_batches`; [subcontracting_controller.py L1615–1616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1615-L1616) `SubcontractingController.__prepare_supplied_or_received_items`

---

<a id="e-ctl-stock-207"></a>

### E-CTL-STOCK-207 · Return identity history

`data-model` · trigger `called-by:SubcontractingController.get_consumed_serial_batches` · applies to Subcontracting Receipt · confidence high

Select submitted original and linked receipt documents excluding this voucher. Join supplied items to their finished rows and bundle entries with an optional Serial No link. Use original detail when nonnull or the item name otherwise, keeping raw material, serial identifier and display number, batch, signed quantity and incoming rate. Order by supplied index then entry index.

**Conditions**

- This is a linked Subcontracting Receipt return.

**Edge cases**

- The join to Serial and Batch Entry is an inner join, so supplied rows without a bundle contribute no identity.
- The original receipt row is identified by the return row link, or by the row itself for the original receipt.

**Evidence** [subcontracting_controller.py L379–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L379-L416) `SubcontractingController.get_consumed_serial_batches`; [subcontracting_controller.py L230–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L230-L231) `SubcontractingController.is_subcontracting_receipt_return`

---

<a id="e-ctl-stock-208"></a>

### E-CTL-STOCK-208 · Net serial and batch identity

`calculation` · trigger `called-by:SubcontractingController.get_consumed_serial_batches` · applies to Subcontracting Receipt · confidence high

Process nonpositive movements before positives, preserving prior order within those groups. Only negative movements create an identity by receipt detail, raw material, serial and batch. Retain first incoming rate and serial display number. Subtract every matched signed movement, ignoring unmatched nonnegative rows.

**Conditions**

- Only negative consumption creates an identity. Nonnegative movements require an existing match.

**Formula**

Available identity quantity = negative sum of matched signed quantities.

**Evidence** [subcontracting_controller.py L418–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L418-L439) `SubcontractingController.get_consumed_serial_batches`

---

<a id="e-ctl-stock-209"></a>

### E-CTL-STOCK-209 · Allocate return tracking

`calculation` · trigger `called-by:SubcontractingController.set_serial_batch_for_return` · applies to Subcontracting Receipt · confidence high

Walk available identities in order starting with absolute material consumption. Skip a take rounding nonpositive at consumption precision. Subtract each accepted unrounded take from both remaining demand and identity balance, grouping by batch and rate. Add the display number for identities with serials.

**Conditions**

- Only allocations rounding strictly positive at consumption precision qualify.

**Edge cases**

- If the available identities do not cover the whole consumption, the uncovered quantity gets no row and is silently not returned. Identity balances are reduced in place, so a later row for the same key sees only what is left.

**Formula**

Take = min(unfilled absolute quantity, identity quantity).

**Evidence** [subcontracting_controller.py L441–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L441-L457) `SubcontractingController.set_serial_batch_for_return`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-210"></a>

### E-CTL-STOCK-210 · Replace return material by groups

`state` · trigger `called-by:SubcontractingController.set_serial_batch_for_return` · applies to Subcontracting Receipt · confidence high

Append a material copy without default fields per batch and rate group. Set negative group quantity rounded to consumption precision, rate rounded to row rate precision, direct tracking enabled, batch and newline-delimited serials. Remove the original row even when no group fills the request.

**Conditions**

- Each allocated batch and rate group yields a row. The original is removed even for an empty group set.

**Evidence** [subcontracting_controller.py L458–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L458-L471) `SubcontractingController.set_serial_batch_for_return`; [subcontracting_controller.py L443–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L443-L445) `SubcontractingController.set_serial_batch_for_return`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-211"></a>

### E-CTL-STOCK-211 · Verify return identities

`validation` · trigger `on_submit` · applies to Subcontracting Receipt · confidence high

Map each stored bundle to original receipt detail and raw material through the current item reference. For each bundle entry deduct absolute quantity from the available serial and batch combination, starting missing combinations at zero. Compare after each deduction at entry quantity precision. The receipt runs this on submission after creating bundles and before reservation updates. Repeated bundle names keep the last fetched mapping. A known group with no remaining identities still participates.

**Conditions**

- Both returnable groups and persisted supplied bundle links exist. Ignore keys absent from returnable groups.

**Refused when**

- A negative rounded remainder blocks the return, identifies the unused or already returned serial or batch and material and asks for material regeneration.

**Evidence** [subcontracting_controller.py L473–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L473-L515) `SubcontractingController.validate_returned_serial_batches`; [subcontracting_receipt.py L289–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L289-L311) `SubcontractingReceipt.on_submit`; [subcontracting_receipt.py L289–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L289-L302) `SubcontractingReceipt.on_submit`; [subcontracting_controller.py L370–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L370-L377) `SubcontractingController.get_returnable_serial_batches`

---

<a id="e-ctl-stock-212"></a>

### E-CTL-STOCK-212 · Find rejected return lines

`data-model` · trigger `called-by:SubcontractingController.get_rejected_return_rows` · applies to Subcontracting Receipt · confidence high

Index original receipt rows by name with their rejected warehouses. Return current row names classified as rejected by the return helper using each original warehouse. Nonreturns yield an empty set. Require `return_qty_from_rejected_warehouse` and a populated current warehouse equal to the original rejected warehouse.

**Conditions**

- The voucher is a return.

**Evidence** [subcontracting_controller.py L517–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L517-L536) `SubcontractingController.get_rejected_return_rows`; [sales_and_purchase_return.py L1444–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1444-L1450) `is_rejected_subcontracting_return`

---

<a id="e-ctl-stock-213"></a>

### E-CTL-STOCK-213 · Rejection destination

`defaulting` · trigger `validate of Purchase Receipt and of Purchase Invoice that updates stock, and Subcontracting Receipt validation on submission` · applies to Purchase Receipt, Purchase Invoice, Subcontracting Receipt · confidence high

Copy a populated header rejected warehouse onto the row. Preserve an existing destination and skip zero rejected quantities.

**Conditions**

- A row has a nonzero rejected quantity and no rejected warehouse.

**Refused when**

- With neither destination, refuse and request a rejected warehouse for the row and item.

**Evidence** [subcontracting_controller.py L538–548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L538-L548) `SubcontractingController.validate_rejected_warehouse`; [subcontracting_receipt.py L220–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L220-L239) `SubcontractingReceipt.validate`; [buying_controller.py L83–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L85) `BuyingController.validate`; [subcontracting_receipt.py L220–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L220-L224) `SubcontractingReceipt.validate`

---

<a id="e-ctl-stock-214"></a>

### E-CTL-STOCK-214 · Separate accepted and rejected stock

`validation` · trigger `validate of Purchase Receipt and of Purchase Invoice that updates stock, and Subcontracting Receipt validation on submission` · applies to Purchase Receipt, Purchase Invoice, Subcontracting Receipt · confidence high

Compare the rejected warehouse directly with the ordinary warehouse. Different destinations pass.

**Conditions**

- The row has a rejected warehouse, even if the rejected quantity is zero.

**Refused when**

- If they coincide, refuse and identify the row requiring separate warehouses.

**Evidence** [subcontracting_controller.py L550–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L550-L553) `SubcontractingController.validate_rejected_warehouse`; [subcontracting_receipt.py L220–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L220-L239) `SubcontractingReceipt.validate`; [buying_controller.py L83–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L85) `BuyingController.validate`

---

<a id="e-ctl-stock-215"></a>

### E-CTL-STOCK-215 · Remove empty subcontracting lines

`state` · trigger `before_validate` · applies to Subcontracting transactions · confidence high

Remove rows without either item code or main item code. Preserve order and renumber surviving rows consecutively from one.

**Conditions**

- Process each populated service, main, supplied and received item table independently.

**Evidence** [subcontracting_controller.py L555–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L555-L564) `SubcontractingController.remove_empty_rows`

---

<a id="e-ctl-stock-216"></a>

### E-CTL-STOCK-216 · Missing conversion factor

`defaulting` · trigger `before_validate` · applies to Subcontracting transactions · confidence high

Assign one on main items with a missing or zero factor. Leave populated nonzero factors unchanged.

**Conditions**

- The item conversion factor is falsy.

**Evidence** [subcontracting_controller.py L566–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L566-L569) `SubcontractingController.set_items_conversion_factor`

---

<a id="e-ctl-stock-217"></a>

### E-CTL-STOCK-217 · Stock classification required

`validation` · trigger `called-by:SubcontractingController.validate, and by Subcontracting Receipt validation again after it regenerates secondary rows` · applies to Subcontracting Order, Subcontracting Inward Order, Subcontracting Receipt · confidence high

Read inventory and subcontracting flags from Item. The stock flag must be true regardless of valuation method.

**Conditions**

- Every main row is checked including secondary outputs.

**Refused when**

- Reject nonstock rows and identify the row and item requiring stock tracking.

**Evidence** [subcontracting_controller.py L580–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L580-L586) `SubcontractingController.validate_items`; [subcontracting_controller.py L82–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L82-L83) `SubcontractingController.validate`; [subcontracting_receipt.py L210–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L210-L214) `SubcontractingReceipt.validate`

---

<a id="e-ctl-stock-218"></a>

### E-CTL-STOCK-218 · Inward delivery warehouse

`validation` · trigger `called-by:SubcontractingController.validate, and by Subcontracting Receipt validation again after it regenerates secondary rows` · applies to Subcontracting Order, Subcontracting Inward Order, Subcontracting Receipt · confidence high

Compare the item delivery warehouse directly to the header customer warehouse. No separate nonempty guard is present.

**Conditions**

- The voucher is a Subcontracting Inward Order.

**Refused when**

- Reject equality and identify the item and row needing a different delivery location.

**Evidence** [subcontracting_controller.py L588–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L588-L596) `SubcontractingController.validate_items`; [subcontracting_controller.py L82–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L82-L83) `SubcontractingController.validate`; [subcontracting_receipt.py L210–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L210-L214) `SubcontractingReceipt.validate`

---

<a id="e-ctl-stock-219"></a>

### E-CTL-STOCK-219 · Subcontracting classification

`validation` · trigger `called-by:SubcontractingController.validate, and by Subcontracting Receipt validation again after it regenerates secondary rows` · applies to Subcontracting Order, Subcontracting Inward Order, Subcontracting Receipt · confidence high

Require the Item subcontracting flag for this primary output. Secondary or valuation-marked rows skip this requirement.

**Conditions**

- Neither secondary item type nor valuation type is populated.

**Refused when**

- Refuse an unmarked Item master and identify the row and item needing subcontracting enabled.

**Evidence** [subcontracting_controller.py L598–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L598-L602) `SubcontractingController.validate_items`; [subcontracting_controller.py L580–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L580-L583) `SubcontractingController.validate_items`; [subcontracting_controller.py L82–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L82-L83) `SubcontractingController.validate`; [subcontracting_receipt.py L210–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L210-L214) `SubcontractingReceipt.validate`

---

<a id="e-ctl-stock-220"></a>

### E-CTL-STOCK-220 · Link the underlying order item

`validation` · trigger `called-by:SubcontractingController.validate, and by Subcontracting Receipt validation again after it regenerates secondary rows` · applies to Subcontracting Order, Subcontracting Inward Order, Subcontracting Receipt · confidence high

Choose Purchase Order Item for Subcontracting Order and Sales Order Item otherwise. Derive the reference field from that type and fetch pending quantities for the corresponding order. Each primary item must supply that reference.

**Conditions**

- The row is primary and the document is not Subcontracting Receipt.

**Refused when**

- If absent, reject and identify the row, item and required order detail type.

**Evidence** [subcontracting_controller.py L571–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L571-L578) `SubcontractingController.validate_items`; [subcontracting_controller.py L598–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L598-L598) `SubcontractingController.validate_items`; [subcontracting_controller.py L604–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L604-L610) `SubcontractingController.validate_items`; [subcontracting_controller.py L82–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L82-L83) `SubcontractingController.validate`; [subcontracting_receipt.py L210–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L210-L214) `SubcontractingReceipt.validate`

---

<a id="e-ctl-stock-221"></a>

### E-CTL-STOCK-221 · Pending order ceiling

`validation` · trigger `called-by:SubcontractingController.validate, and by Subcontracting Receipt validation again after it regenerates secondary rows` · applies to Subcontracting Order, Subcontracting Inward Order, Subcontracting Receipt · confidence high

For each primary row outside Subcontracting Receipt, the quantity still available on the underlying order row is its ordered quantity less its `subcontracted_qty`. The ordered quantity is `qty` for a Purchase Order Item and `stock_qty` for a Sales Order Item. That remainder is divided by the row `subcontracting_conversion_factor` and rounded to the precision of the `qty` field of the order item type. A row quantity strictly greater than the result is refused; equality passes. Rows referring to the same order row are not added together.

**Conditions**

- The primary item is outside Subcontracting Receipt and has an order detail reference.

**Refused when**

- Reject a larger quantity and tell the user which row and item exceeds availability.

**Edge cases**

- An order row missing from the lookup counts as zero available.
- A zero or missing conversion factor is not guarded and fails the division.

**Formula**

Ceiling = round(pending quantity / `subcontracting_conversion_factor`, order item quantity precision).

**Evidence** [subcontracting_controller.py L598–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L598-L598) `SubcontractingController.validate_items`; [subcontracting_controller.py L604–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L604-L605) `SubcontractingController.validate_items`; [subcontracting_controller.py L612–626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L612-L626) `SubcontractingController.validate_items`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`; [subcontracting_controller.py L2037–2045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2037-L2045) `get_pending_subcontracted_quantity`; [subcontracting_controller.py L82–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L82-L83) `SubcontractingController.validate`; [subcontracting_receipt.py L210–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L210-L214) `SubcontractingReceipt.validate`

---

<a id="e-ctl-stock-222"></a>

### E-CTL-STOCK-222 · Primary order amount

`calculation` · trigger `called-by:SubcontractingController.validate, and by Subcontracting Receipt validation again after it regenerates secondary rows` · applies to Subcontracting Order, Subcontracting Inward Order, Subcontracting Receipt · confidence high

Set the item's amount directly from quantity and rate. Excluded rows retain their existing amount in this step.

**Conditions**

- Neither secondary nor valuation marker is present and this is neither Subcontracting Inward Order nor Subcontracting Receipt.

**Formula**

Amount = quantity × rate.

**Evidence** [subcontracting_controller.py L598–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L598-L598) `SubcontractingController.validate_items`; [subcontracting_controller.py L628–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L628-L629) `SubcontractingController.validate_items`; [subcontracting_controller.py L82–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L82-L83) `SubcontractingController.validate`; [subcontracting_receipt.py L210–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L210-L214) `SubcontractingReceipt.validate`

---

<a id="e-ctl-stock-223"></a>

### E-CTL-STOCK-223 · Bill eligibility

`validation` · trigger `called-by:SubcontractingController.validate, and by Subcontracting Receipt validation again after it regenerates secondary rows` · applies to Subcontracting Order, Subcontracting Inward Order, Subcontracting Receipt · confidence high

Read activity, document status and bill item. Require an active submitted bill and then require its item to belong to the applicable set for the row item. Applicable items are the row item and its template when `variant_of` is populated.

**Conditions**

- A primary row specifies a BOM.

**Refused when**

- Reject an inactive or unsubmitted bill and request an active submitted one for the row.
- Reject a bill for an inapplicable item and request a valid bill.

**Evidence** [subcontracting_controller.py L598–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L598-L598) `SubcontractingController.validate_items`; [subcontracting_controller.py L631–646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L631-L646) `SubcontractingController.validate_items`; [subcontracting_bom.py L122–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L122-L125) `get_applicable_bom_items`; [subcontracting_controller.py L82–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L82-L83) `SubcontractingController.validate`; [subcontracting_receipt.py L210–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L210-L214) `SubcontractingReceipt.validate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-224"></a>

### E-CTL-STOCK-224 · Bill requirement and secondary cleanup

`validation` · trigger `called-by:SubcontractingController.validate, and by Subcontracting Receipt validation again after it regenerates secondary rows` · applies to Subcontracting Order, Subcontracting Inward Order, Subcontracting Receipt · confidence high

Require a BOM on primary rows. Clear any BOM on marked rows even when the user supplied it.

**Conditions**

- Primary rows have neither secondary nor valuation marker.

**Refused when**

- A missing primary bill stops validation and identifies the row and item needing a BOM.

**Evidence** [subcontracting_controller.py L598–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L598-L598) `SubcontractingController.validate_items`; [subcontracting_controller.py L631–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L631-L631) `SubcontractingController.validate_items`; [subcontracting_controller.py L648–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L648-L653) `SubcontractingController.validate_items`; [subcontracting_controller.py L82–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L82-L83) `SubcontractingController.validate`; [subcontracting_receipt.py L210–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L210-L214) `SubcontractingReceipt.validate`

---

<a id="e-ctl-stock-225"></a>

### E-CTL-STOCK-225 · Before-save item snapshot

`data-model` · trigger `called-by:SubcontractingController.__get_data_before_save` · applies to Subcontracting transactions · confidence high

Index previous item code and received quantity by detail name. Other cases return an empty map.

**Conditions**

- The document is Purchase Receipt, Purchase Invoice or Subcontracting Receipt with a saved snapshot.

**Evidence** [subcontracting_controller.py L655–664](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L655-L664) `SubcontractingController.__get_data_before_save`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-226"></a>

### E-CTL-STOCK-226 · Identify rows to rebuild

`state` · trigger `called-by:SubcontractingController.__identify_change_in_item_table` · applies to Subcontracting transactions · confidence high

Reset changed and current reference lists. Clear the material table for new vouchers and Purchase Order, Subcontracting Order or Subcontracting Inward Order. Otherwise exit if the table is empty or signal true when no prior item map exists. With history, record current names and mark new names, changes to code or received quantity and leftover removed names. Other field changes are ignored.

**Conditions**

- New vouchers and the three order types clear material data. A saved comparison needs a populated table and prior item snapshot.

**Evidence** [subcontracting_controller.py L666–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L666-L695) `SubcontractingController.__identify_change_in_item_table`

---

<a id="e-ctl-stock-227"></a>

### E-CTL-STOCK-227 · Backflush source

`defaulting` · trigger `called-by:SubcontractingController.__get_backflush_based_on` · applies to Subcontracting transactions · confidence high

Use the buying preference only when the mapped order type is Subcontracting Order. Otherwise force Material Transferred for Subcontract. The buying preference defaults to BOM.

**Conditions**

- Only the modern Subcontracting Order model reads the buying preference.

**Settings**

- Buying Settings `backflush_raw_materials_of_subcontract_based_on` chooses the modern order basis.

**Evidence** [subcontracting_controller.py L697–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L697-L705) `SubcontractingController.__get_backflush_based_on`; [buying_settings.json L108–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L108-L115) `<module>`

---

<a id="e-ctl-stock-228"></a>

### E-CTL-STOCK-228 · Reset availability state

`state` · trigger `called-by:SubcontractingController.initialized_fields` · applies to Subcontracting transactions · confidence high

Initialize empty available material, original transfer and alternative item maps and a zero-default unsupplied batch map. Then derive the backflush basis, discarding prior working balances.

**Evidence** [subcontracting_controller.py L707–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L707-L712) `SubcontractingController.initialized_fields`

---

<a id="e-ctl-stock-229"></a>

### E-CTL-STOCK-229 · Collect source orders

`data-model` · trigger `called-by:SubcontractingController.__get_subcontract_orders` · applies to Subcontracting transactions · confidence high

Start with an empty order list. Leave it empty for Purchase Order, Subcontracting Order or Subcontracting Inward Order. Otherwise collect each populated mapped item order reference in row order, retaining duplicates.

**Conditions**

- Purchase Order, Subcontracting Order and Subcontracting Inward Order are excluded. Other documents contribute populated references.

**Evidence** [subcontracting_controller.py L714–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L714-L724) `SubcontractingController.__get_subcontract_orders`

---

<a id="e-ctl-stock-230"></a>

### E-CTL-STOCK-230 · Pending finished receipts

`calculation` · trigger `called-by:SubcontractingController.__get_pending_qty_to_receive` · applies to Subcontracting transactions · confidence high

For submitted linked order details accumulate pending quantities by item, parent order and BOM. Start with a zero-default map even when bypassed. Negative pending totals are not clamped.

**Conditions**

- The document differs from the mapped order type, backflushing is not BOM based and linked orders exist.

**Formula**

Pending = sum of ordered quantity less received quantity.

**Evidence** [subcontracting_controller.py L726–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L726-L741) `SubcontractingController.__get_pending_qty_to_receive`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-stock-231"></a>

### E-CTL-STOCK-231 · Signed supplier transfers

`calculation` · trigger `called-by:SubcontractingController.__get_transferred_items` · applies to Subcontracting transactions · confidence high

Read order, voucher, material, name, description, basic rate, amount, tracking, units, subcontracted output, factor, warehouses, group, order detail and return flag. Negate transfer quantity only on Material Transfer returns. Request original item only for BOM backflushing. The ordering call supplies posting date, posting time, creation and detail index.

**Conditions**

- Select submitted Stock Entry details for linked orders with purpose Send to Subcontractor or returning Material Transfer.

**Formula**

Transfer contribution = −transfer quantity for returning Material Transfer, otherwise transfer quantity.

**Evidence** [subcontracting_controller.py L743–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L743-L794) `SubcontractingController.__get_transferred_items`

---

<a id="e-ctl-stock-232"></a>

### E-CTL-STOCK-232 · Record substitutions

`state` · trigger `called-by:SubcontractingController.__set_alternative_item_details` · applies to Subcontracting transactions · confidence high

Store the row under that original item code. Later assignments replace earlier substitutions for the same code, regardless of order.

**Conditions**

- A transfer row has an original item.

**Evidence** [subcontracting_controller.py L796–798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L796-L798) `SubcontractingController.__set_alternative_item_details`

---

<a id="e-ctl-stock-233"></a>

### E-CTL-STOCK-233 · Select receiving details

`data-model` · trigger `called-by:SubcontractingController.__get_received_items` · applies to Subcontracting transactions · confidence high

Fetch child name, mapped order field and parent for each matching detail. Invoices without stock movement are excluded.

**Conditions**

- The document is submitted and its item references a linked subcontracting order. Purchase Invoice must additionally update stock.

**Evidence** [subcontracting_controller.py L800–812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L800-L812) `SubcontractingController.__get_received_items`

---

<a id="e-ctl-stock-234"></a>

### E-CTL-STOCK-234 · Read consumed supplies

`data-model` · trigger `called-by:SubcontractingController.__get_consumed_items` · applies to Subcontracting transactions · confidence high

Join to receipt and read serial, raw material, detail reference, batch, consumed quantity and main item. Include the bundle except on Purchase Receipt Item Supplied. Request posting date, posting time, receipt creation and supplied index as ordering keys.

**Conditions**

- Submitted supplied rows must reference selected receipt items and match the requested parent type.

**Evidence** [subcontracting_controller.py L814–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L814-L841) `SubcontractingController.__get_consumed_items`

---

<a id="e-ctl-stock-235"></a>

### E-CTL-STOCK-235 · Apply receipt consumption

`automation` · trigger `called-by:SubcontractingController.__update_consumed_materials` · applies to Subcontracting transactions · confidence high

Earlier consumption is applied to the supplier balances per receipt document type. Submitted receipt rows linked to the collected orders are found, then their submitted supplied rows in posting date, posting time, creation and row order, including return receipts. For each supplied row the key is raw material, main item and order. Its bundle entries are used, and when there are none they are rebuilt from its serial and batch fields: each serial counts as -1 for positive consumption and +1 otherwise with the row batch, and a batch without serials counts as the negated consumed quantity. Serials are moved first, then the remaining quantity is totalled by key and batch and deducted.

**Conditions**

- The requested receipt type has qualifying details.

**Steps**

1. Index receiving rows and prepare stored tracking identifiers.
2. Move individual serials and group unresolved quantities by material key and batch.
3. Deduct the grouped consumption.

**Edge cases**

- Serial numbers typed in the field are matched to the stored Serial No name exactly, or else ignoring letter case; an unknown spelling is kept as typed.

**Evidence** [subcontracting_controller.py L843–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L843-L863) `SubcontractingController.__update_consumed_materials`; [subcontracting_controller.py L2006–2018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2006-L2018) `get_entries_from_fields`; [subcontracting_controller.py L1991–2003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1991-L2003) `get_stored_serial_nos`

---

<a id="e-ctl-stock-236"></a>

### E-CTL-STOCK-236 · Partition usage by tracking

`calculation` · trigger `called-by:SubcontractingController.move_consumed_serial_nos` · applies to Subcontracting transactions · confidence high

Start with all consumed quantity unassigned to batches. When a serial moves successfully, add its signed entry quantity to the unassigned balance. Otherwise for a populated batch subtract the entry quantity from that batch and add it to unassigned. Unmatched entries without a batch leave the residual intact.

**Conditions**

- A successfully moved serial takes priority over batch attribution.

**Formula**

Unassigned = consumed quantity + sum of signed quantities handled by serial or batch.

**Evidence** [subcontracting_controller.py L865–876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L865-L876) `SubcontractingController.move_consumed_serial_nos`

---

<a id="e-ctl-stock-237"></a>

### E-CTL-STOCK-237 · Move a consumed or restored serial

`state` · trigger `called-by:SubcontractingController.move_serial_no` · applies to Subcontracting transactions · confidence high

Search transfer keys in priority order. Remove a consumed serial or append a restored serial to the first eligible list and deduct the negated entry quantity from that transfer and batch. Return true after the first move, false otherwise.

**Conditions**

- A matching transfer holds a negative movement's serial or originally sent a positive movement's currently absent serial.

**Evidence** [subcontracting_controller.py L878–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L878-L896) `SubcontractingController.move_serial_no`

---

<a id="e-ctl-stock-238"></a>

### E-CTL-STOCK-238 · Deduct own supply first

`calculation` · trigger `called-by:SubcontractingController.deduct_consumed_qty` · applies to Subcontracting transactions · confidence high

For all material and batch needs process matching finished good transfers first, then other matching transfers. For a batch use its remaining quantity defaulting to zero, otherwise overall transfer balance. Deduct only positive takes, retaining the unfilled balance for later passes.

**Conditions**

- The transfer must match the current pass and have a positive deductible amount.

**Steps**

1. Allocate own transfers across all keys.
2. Allocate other eligible transfers against the remainders.
3. Retain residuals for the final adjustment.

**Formula**

Take = min(outstanding consumption, max(available, zero)).

**Evidence** [subcontracting_controller.py L898–915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L898-L915) `SubcontractingController.deduct_consumed_qty`

---

<a id="e-ctl-stock-239"></a>

### E-CTL-STOCK-239 · Record unmatched usage

`state` · trigger `called-by:SubcontractingController.deduct_consumed_qty` · applies to Subcontracting transactions · confidence high

Apply every remainder, including a net return, to its own transfer if present. Independently accumulate strictly positive batched remainders by raw material and batch as unsupplied consumption. Missing own transfers get no balance write.

**Conditions**

- Both allocation passes have completed.

**Evidence** [subcontracting_controller.py L917–921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L917-L921) `SubcontractingController.deduct_consumed_qty`

---

<a id="e-ctl-stock-240"></a>

### E-CTL-STOCK-240 · Debit a supplier transfer

`calculation` · trigger `called-by:SubcontractingController.deduct_from_transfer` · applies to Subcontracting transactions · confidence high

Subtract the signed amount from overall availability and also from the named batch when given. Negative deductions restore availability and no lower bound is enforced.

**Conditions**

- The batch balance changes only when a batch was supplied.

**Formula**

New balance = prior balance − signed deduction.

**Evidence** [subcontracting_controller.py L923–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L923-L928) `SubcontractingController.deduct_from_transfer`

---
