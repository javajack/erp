---
title: "E-SUBCON: rules 241 to 299"
description: "Rule catalogue for Subcontracting, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Subcontracting](/kb/inventory/e-subcon/). Source: `frappe/erpnext` at `3eb2a9435466`.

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

`total_additional_costs` is the sum of the cost row amounts. Cost rows that name an item row (`item_row`) are given wholly to that finished good row; naming a row that is not a finished good is refused. The rest, total less the targeted amounts rounded to the total precision, is spread over the finished good rows by quantity, or by row amount when the distribution basis is `Amount`, rounding the running total so that shares add up exactly. The cost of a row is divided by its accepted plus rejected plus process loss quantity to give `additional_cost_per_qty`, which is 0 when that quantity is zero.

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

<a id="e-subcon-246"></a>

### E-SUBCON-246 · Amounts of Work Order additional and corrective cost rows

`calculation` · trigger `called-by:set_work_order_costs` · applies to Subcontracting Receipt · confidence high

For each Work Order, the additional operating cost per unit is `additional_operating_cost` divided by the Work Order `qty`. Cost amounts per item row are that per unit figure times the row quantity, rounded on the running total to the company currency precision of the cost amount. A row is produced for each item row for additional cost when the per unit figure is non-zero, and another for corrective cost, flagged `has_corrective_cost`, when the corrective figure is non-zero. The default expense account is the Company `default_operating_cost_account`.

**Formula**

amount of row i = round(per unit cost * quantity up to row i) - round(per unit cost * quantity before row i)

**Evidence** [bom.py L2376–2418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2376-L2418) `get_subcontracted_work_order_costs`; [bom.py L2421–2429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2421-L2429) `_split_per_unit_cost`; [subcontracting_receipt.py L879–898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L879-L898) `SubcontractingReceipt.set_work_order_costs`

---

<a id="e-subcon-247"></a>

### E-SUBCON-247 · Corrective operation cost per unit on a subcontracted receipt

`calculation` · trigger `called-by:get_subcontracted_work_order_costs` · applies to Subcontracting Receipt · confidence high

Corrective cost is charged only when the Work Order has a `corrective_operation_cost` and corrective costing is enabled by the manufacturing setting. The quantity divisor is the larger of (Work Order `qty` minus the quantity already received for the subcontracted final operation, process loss included) and the quantity on this receipt. The per unit figure is the corrective cost not yet utilised divided by that divisor.

**Settings**

- Manufacturing Settings switch that adds corrective operation cost to finished good valuation enables this cost.

**Evidence** [bom.py L2432–2440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2432-L2440) `_subcontracted_corrective_cost_per_unit`; [bom.py L2338–2344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2338-L2344) `_corrective_cost_enabled`; [subcontracting_receipt.py L879–898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L879-L898) `SubcontractingReceipt.set_work_order_costs`

---

<a id="e-subcon-248"></a>

### E-SUBCON-248 · A Subcontracting Order cost row can appear only once

`validation` · trigger `validate (receipt, not a return)` · applies to Subcontracting Receipt · confidence high

Each additional cost row that was mapped from a Subcontracting Order cost row (`subcontracting_order_cost`) is recomputed in full, so the same order cost row may appear only once on a receipt. A second occurrence stops the save and asks the user to remove it.

**Refused when**

- Two additional cost rows refer to the same Subcontracting Order cost row.

**Evidence** [subcontracting_receipt.py L946–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L946-L959) `SubcontractingReceipt.validate_order_costs_are_not_repeated`; [subcontracting_receipt.py L188–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L188-L192) `SubcontractingReceipt.validate`

**Tests cited** `TestSubcontractingReceipt.test_receipt_cannot_repeat_an_order_additional_cost_row`

---

<a id="e-subcon-249"></a>

### E-SUBCON-249 · Share of order costs given to this receipt

`calculation` · trigger `called-by:set_additional_costs` · applies to Subcontracting Receipt · confidence high

Every cost row linked to a Subcontracting Order cost row has its `amount` replaced by what that order row still has left multiplied by the share of the order that this receipt takes, rounded to the amount precision. A share that is missing counts as 0. Without linked rows nothing is done.

**Formula**

amount = round(amount left on the order row * share of the order)

**Evidence** [subcontracting_receipt.py L961–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L961-L971) `SubcontractingReceipt.set_order_additional_costs`

**Tests cited** `TestSubcontractingReceipt.test_partial_receipts_take_the_order_additional_costs_once`, `TestSubcontractingReceipt.test_draft_receipts_take_their_share_of_order_additional_costs`

---

<a id="e-subcon-250"></a>

### E-SUBCON-250 · What an order cost row still has left

`calculation` · trigger `called-by:set_order_additional_costs` · applies to Subcontracting Receipt · confidence high

What an order cost row has left is its amount on the Subcontracting Order, minus the amounts on linked cost rows of submitted receipts, minus its share of what submitted receipts without linked rows booked for the order. The share is the row amount divided by the order `total_additional_costs`, or 0 when that total is zero. The result is used only when it has the same sign as the row amount; otherwise it is 0, so a row already booked in full or more is never reversed.

**Formula**

left = amount - taken by linked receipts - taken by unlinked receipts * amount / total of the order

**Evidence** [subcontracting_receipt.py L973–1007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L973-L1007) `SubcontractingReceipt.get_order_costs_left`

**Tests cited** `TestSubcontractingReceipt.test_receipt_after_older_ones_booked_the_order_cost_in_full_takes_nothing`

---

<a id="e-subcon-251"></a>

### E-SUBCON-251 · Costs booked by receipts that carry no linked cost rows

`calculation` · trigger `called-by:get_order_costs_left` · applies to Subcontracting Receipt · confidence high

For each order, a submitted receipt counts as unlinked when none of its cost rows is linked to a cost row of that order. Its booked order cost is the sum over its item rows of that order of accepted plus rejected plus process loss quantity times `additional_cost_per_qty`. From this is subtracted the `base_amount` of cost rows in unlinked receipts that target a single item row, such as Work Order costs, because those are not order costs.

**Evidence** [subcontracting_receipt.py L1009–1056](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1009-L1056) `SubcontractingReceipt.get_order_costs_taken_by_unlinked_receipts`

**Tests cited** `TestSubcontractingReceipt.test_receipt_after_one_without_linked_cost_rows_takes_the_order_cost_balance`

---

<a id="e-subcon-252"></a>

### E-SUBCON-252 · Proportion of an order that a receipt takes

`calculation` · trigger `called-by:set_order_additional_costs` · applies to Subcontracting Receipt · confidence high

For each order on the receipt the share is the weighted quantity of this receipt divided by the weighted quantity still pending on the order, capped at 1, and 0 when nothing is pending. Pending per order row is `qty` minus `received_qty`, not below zero; the receipt quantity per order row is accepted plus rejected plus process loss. The weight of a row is its `additional_cost_per_qty` when any row of that order has a non-zero one, and 1 otherwise, so orders whose costs net to zero are shared by quantity.

**Formula**

share = min(1, weighted quantity of this receipt / weighted quantity still pending on the order)

**Evidence** [subcontracting_receipt.py L1058–1079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1058-L1079) `SubcontractingReceipt.get_order_additional_cost_shares`

**Tests cited** `TestSubcontractingReceipt.test_receipt_of_two_orders_takes_each_order_share_of_additional_costs`, `TestSubcontractingReceipt.test_receipt_mapped_for_selected_qty_takes_its_share_of_order_additional_costs`

---

<a id="e-subcon-253"></a>

### E-SUBCON-253 · Additional cost per unit of a return row

`calculation` · trigger `called-by:set_additional_costs (return)` · applies to Subcontracting Receipt · confidence high

For a return, the returned receipt is loaded with a read permission check and only its rows with a `bom` are considered. Each return row that returns such a row first gets `additional_cost_per_qty` 0. If the original accepted `qty` is non-zero, the return row has a warehouse and that warehouse is not the original rejected warehouse, the returned cost is return `qty` times the original cost per unit times the original costing quantity (accepted, rejected and process loss) divided by the original accepted `qty`. The return row cost per unit is that cost divided by its own costing quantity, or 0.

**Edge cases**

- A return from the rejected warehouse takes back no additional cost.

**Formula**

returned cost = return qty * original cost per unit * original costing quantity / original qty

**Evidence** [subcontracting_receipt.py L1081–1114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1081-L1114) `SubcontractingReceipt.set_additional_costs_for_return`

**Tests cited** `TestSubcontractingReceipt.test_multi_row_return_keeps_original_additional_cost_per_qty`, `TestSubcontractingReceipt.test_return_takes_back_additional_costs_of_rows_with_rejected_qty`

---

<a id="e-subcon-254"></a>

### E-SUBCON-254 · Ratio used to take back shared additional costs

`calculation` · trigger `called-by:set_additional_costs (return)` · applies to Subcontracting Receipt · confidence high

The ratio by which shared cost rows of the returned receipt are reversed is found as follows. The shared cost is the original total additional cost (sum over finished good rows of costing quantity times cost per unit) minus the amounts of rows that target an item row and of rows kept with unreturned orders, rounded to the total precision. When it is non-zero the ratio is (returned cost minus the targeted amounts taken back with their rows) divided by it. When it is zero the ratio is the returned basis divided by the total basis, the basis being row amount without additional cost for `Amount` distribution and costing quantity otherwise, and 0 when the total basis is zero.

**Formula**

ratio = (returned_cost - targeted_returned) / untargeted_cost, else returned_basis / total_basis

**Evidence** [subcontracting_receipt.py L1087–1129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1087-L1129) `SubcontractingReceipt.set_additional_costs_for_return`

**Tests cited** `TestSubcontractingReceipt.test_return_spreads_netted_out_additional_costs_by_costing_qty`, `TestSubcontractingReceipt.test_return_takes_back_additional_costs_that_net_to_zero`

---

<a id="e-subcon-255"></a>

### E-SUBCON-255 · Cost rows written on a return

`posting` · trigger `called-by:set_additional_costs (return)` · applies to Subcontracting Receipt · confidence high

The cost rows of the return are replaced by one row per cost row of the returned receipt, copying account, account currency, exchange rate, description, corrective flag, Work Order, item row and order cost link. A row that targets an item row is scaled by the returned fraction of that row (return `qty` divided by original `qty`, negative), other rows by the shared ratio, and rows kept with unreturned orders by zero. `amount` and `base_amount` are rounded to their field precision, and `total_additional_costs` becomes the sum of the amounts.

**Evidence** [subcontracting_receipt.py L1108–1149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1108-L1149) `SubcontractingReceipt.set_additional_costs_for_return`

**Tests cited** `TestSubcontractingReceipt.test_return_takes_back_additional_costs`, `TestSubcontractingReceipt.test_return_takes_back_targeted_additional_cost_with_its_row`

---

<a id="e-subcon-256"></a>

### E-SUBCON-256 · Order costs kept when none of the order goods are returned

`calculation` · trigger `called-by:set_additional_costs_for_return` · applies to Subcontracting Receipt · confidence high

Cost rows of the returned receipt that are linked to an order cost and do not target an item row are left with the receipt when no goods of their order are being returned, because no later receipt books them again. This applies only if the other untargeted rows, excluding these, sum to a non-zero amount at the total precision; if nothing else is left to absorb the returned cost, no row is kept back.

**Evidence** [subcontracting_receipt.py L1151–1176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1151-L1176) `SubcontractingReceipt.get_order_costs_kept_by_return`

**Tests cited** `TestSubcontractingReceipt.test_return_of_one_order_of_a_receipt_keeps_the_other_order_costs`

---

<a id="e-subcon-257"></a>

### E-SUBCON-257 · Weighting amount of a finished good row excludes its earlier cost share

`calculation` · trigger `called-by:spread_additional_cost, set_additional_costs_for_return` · applies to Subcontracting Receipt · confidence high

When additional costs are weighted by amount, the weight of a row is its `amount` minus the additional cost it took in the previous calculation, which is costing quantity times `additional_cost_per_qty` times the BOM `cost_allocation_per` divided by 100 (factor 1 without a BOM). This keeps the same weights when the document is saved again.

**Formula**

weight = amount - (accepted + rejected + lost quantity) * cost per unit * allocation factor

**Evidence** [subcontracting_receipt.py L1178–1183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1178-L1183) `SubcontractingReceipt.get_amount_for_costing`

**Tests cited** `TestSubcontractingReceipt.test_resave_keeps_amount_based_split_with_targeted_additional_cost`

---

<a id="e-subcon-258"></a>

### E-SUBCON-258 · Company currency amount of additional cost rows

`calculation` · trigger `called-by:set_additional_costs (receipt, not a return)` · applies to Subcontracting Receipt · confidence high

The `base_amount` of each additional cost row is its `amount` times its `exchange_rate`, with a missing or zero exchange rate counted as 1, rounded to the field precision.

**Formula**

base_amount = round(amount * (exchange_rate or 1))

**Evidence** [subcontracting_receipt.py L1185–1189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1185-L1189) `SubcontractingReceipt.set_additional_costs_base_amount`

---

<a id="e-subcon-259"></a>

### E-SUBCON-259 · Raw material quantity available for consumption

`calculation` · trigger `called-by:set_missing_values` · applies to Subcontracting Receipt · confidence high

For each item row the supplied raw material records of its Subcontracting Order are read, matching the order, the finished good item code (`main_item_code`) and the order row (`reference_name`). Available quantity is `total_supplied_qty` minus `consumed_qty`, added up per raw material. Each consumed raw material row of the receipt then gets `available_qty_for_consumption` from the figures of its item row (`reference_name`) and raw material code, or 0 when there is none. The value is informative and not rounded here.

**Evidence** [subcontracting_receipt.py L1191–1226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1191-L1226) `SubcontractingReceipt.set_available_qty_for_consumption`

**Tests cited** `TestSubcontractingReceipt.test_available_qty_for_consumption`

---

<a id="e-subcon-260"></a>

### E-SUBCON-260 · Material cost of consumed raw materials per finished good

`calculation` · trigger `called-by:set_additional_costs_and_amounts` · applies to Subcontracting Receipt · confidence high

Each consumed raw material row gets an `amount` of `consumed_qty` times `rate`, without rounding, and these are summed per finished good row (`reference_name`). A finished good row with non-zero `qty` that has such a sum gets `rm_supp_cost` equal to it and `rm_cost_per_qty` equal to it divided by `received_qty`, or by `qty` when that is zero. Rows with zero accepted quantity or without consumption keep their previous values.

**Formula**

rm_cost_per_qty = sum(consumed_qty * rate) / (received_qty or qty)

**Evidence** [subcontracting_receipt.py L1228–1242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1228-L1242) `SubcontractingReceipt.calculate_items_qty_and_amount`

---

<a id="e-subcon-261"></a>

### E-SUBCON-261 · Valuation of secondary rows during recalculation

`calculation` · trigger `called-by:set_additional_costs_and_amounts` · applies to Subcontracting Receipt · confidence high

On a return against a receipt every secondary row takes the rate at which the stock ledger returns it, found from the returned receipt. Otherwise rows valued by `Valuation Rate` have their rate looked up again every time, so a rate fetched for another warehouse does not stay. For `Valuation Rate` and `Manual` rows the `qty` is `received_qty` minus `process_loss_qty`, the `amount` is `qty` times `rate`, and the amount is added to the own cost of the finished good row named by `reference_name`. Other secondary rows of a non-return are priced by the percentage allocation afterwards.

**Evidence** [subcontracting_receipt.py L1244–1277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1244-L1277) `SubcontractingReceipt.calculate_items_qty_and_amount`

**Tests cited** `TestSubcontractingReceipt.test_return_values_the_secondary_items_at_the_receipt_rate`, `TestSubcontractingReceipt.test_return_values_manual_secondary_items_at_the_receipt_rate`

---

<a id="e-subcon-262"></a>

### E-SUBCON-262 · Return rate of a secondary item comes from the returned stock ledger

`calculation` · trigger `called-by:calculate_items_qty_and_amount (return)` · applies to Subcontracting Receipt · confidence medium

The return rate of a secondary row of a Subcontracting Receipt return is read from the field `incoming_rate` of the stock ledger entry selected for the returned receipt and item; a missing value gives 0.

**Open questions**

- The exact ledger filters are built by a shared helper of the return controller.

**Evidence** [subcontracting_receipt.py L1254–1260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1254-L1260) `SubcontractingReceipt.calculate_items_qty_and_amount`; [sales_and_purchase_return.py L1231–1239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1231-L1239) `get_rate_for_return`; [sales_and_purchase_return.py L1262–1264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1262-L1264) `get_rate_for_return`

---

<a id="e-subcon-263"></a>

### E-SUBCON-263 · Service and secondary cost per unit on return rows

`calculation` · trigger `called-by:set_additional_costs_and_amounts (return)` · applies to Subcontracting Receipt · confidence high

For a return, each return row that returns a row of the returned receipt takes over that row service cost per unit, or 0 when the return row is one that returns rejected goods, which were received without service cost. For an accepted return row with non-zero `qty` the secondary items cost per unit is also copied from the receipt row, so the finished good leaves stock at its receipt rate.

**Evidence** [subcontracting_receipt.py L1341–1358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1341-L1358) `SubcontractingReceipt.get_returned_costs`; [subcontracting_receipt.py L1280–1305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1280-L1305) `SubcontractingReceipt.calculate_items_qty_and_amount`

**Tests cited** `TestSubcontractingReceipt.test_rejected_return_books_no_service_cost`, `TestSubcontractingReceipt.test_return_values_the_finished_good_at_the_returned_receipt_rate`

---

<a id="e-subcon-264"></a>

### E-SUBCON-264 · Finished good unit rate before allocation

`calculation` · trigger `called-by:set_additional_costs_and_amounts` · applies to Subcontracting Receipt · confidence high

For a finished good row (no `secondary_item_type` and no `valuation_type`) with non-zero `qty` and no inherited return figure, `secondary_items_cost_per_qty` is the own cost of its secondary rows divided by `received_qty`, or `qty`, and 0 when there is none. Its rate is material cost per unit plus service cost per unit plus additional cost per unit plus landed cost per unit (`landed_cost_voucher_amount` divided by `received_qty` or `qty`) minus secondary items cost per unit. No rounding is applied.

**Formula**

rate = rm + service + additional + landed - secondary

**Evidence** [subcontracting_receipt.py L1284–1325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1284-L1325) `SubcontractingReceipt.calculate_items_qty_and_amount`

---

<a id="e-subcon-265"></a>

### E-SUBCON-265 · Finished good amount and rate after cost allocation

`calculation` · trigger `called-by:set_additional_costs_and_amounts` · applies to Subcontracting Receipt · confidence high

For a row with a `bom`, `received_qty` is reset to accepted plus rejected plus process loss quantity and the gross amount is `received_qty` times rate. The amount is then reduced by the percentage allocated to percentage secondary rows: amount times (100 minus that percentage) divided by 100. The row rate becomes this amount divided by `qty`, or by `rejected_qty` when `qty` is zero. Rows without a `bom` get `qty` as `received_qty` minus `process_loss_qty` and `amount` as `qty` times `rate`.

**Porting notes**

- A row whose accepted and rejected quantities are both zero would divide by zero here.

**Formula**

amount = gross * (100 - pct) / 100; rate = amount / (qty or rejected_qty)

**Evidence** [subcontracting_receipt.py L1313–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1313-L1336) `SubcontractingReceipt.calculate_items_qty_and_amount`; [subcontracting_controller.py L1929–1931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1929-L1931) `SubcontractingController.get_qty_for_costing`

**Tests cited** `TestSubcontractingReceipt.test_value_short_of_the_receipt_amount_is_a_stock_adjustment_loss`, `TestSubcontractingReceipt.test_additional_and_landed_costs_with_rejected_qty`

---

<a id="e-subcon-266"></a>

### E-SUBCON-266 · Amount of an accepted return row scales by the receipt received ratio

`calculation` · trigger `called-by:calculate_items_qty_and_amount (return)` · applies to Subcontracting Receipt · confidence high

For a return row of accepted quantity whose original row has non-zero accepted `qty`, the gross amount is return `qty` times (original `received_qty` divided by original `qty`) times (rate minus additional cost per unit), plus return `received_qty` times additional cost per unit. This takes out the share of rejected and lost units that the receipt loaded onto accepted goods. Rows that return rejected goods are excluded.

**Formula**

gross = qty * ratio * (rate - additional cost per unit) + received_qty * additional cost per unit

**Evidence** [subcontracting_receipt.py L1360–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1360-L1380) `SubcontractingReceipt.get_received_qty_ratios_for_return`; [subcontracting_receipt.py L1315–1328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1315-L1328) `SubcontractingReceipt.calculate_items_qty_and_amount`

**Tests cited** `TestSubcontractingReceipt.test_return_of_accepted_qty_values_goods_at_receipt_rate`

---

<a id="e-subcon-267"></a>

### E-SUBCON-267 · Document total quantity and total amount

`calculation` · trigger `called-by:set_additional_costs_and_amounts` · applies to Subcontracting Receipt · confidence high

After all rows are calculated, `total_qty` is the sum over rows of accepted plus rejected quantity (process loss excluded) and `total` is the sum of row amounts, secondary rows included.

**Evidence** [subcontracting_receipt.py L1282–1339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1282-L1339) `SubcontractingReceipt.calculate_items_qty_and_amount`

---

<a id="e-subcon-268"></a>

### E-SUBCON-268 · Secondary item rows must be complete and belong to a finished good row

`validation` · trigger `before_submit (validate with submit action)` · applies to Subcontracting Receipt · confidence high

At submission every row with a `secondary_item_type` or `valuation_type` must have a non-zero `qty`, no `rejected_qty`, and a `reference_name` that names a finished good row present on the same receipt. Finished good rows are those with neither field.

**Refused when**

- A secondary row has zero quantity.
- A secondary row has a rejected quantity.
- A secondary row has no finished good reference.
- The referenced finished good row is not on the receipt.

**Evidence** [subcontracting_receipt.py L1382–1410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1382-L1410) `SubcontractingReceipt.validate_secondary_items`; [subcontracting_receipt.py L219–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L219-L224) `SubcontractingReceipt.validate`

**Tests cited** `TestSubcontractingReceipt.test_secondary_item_without_its_finished_good_row_cannot_be_submitted`

---

<a id="e-subcon-269"></a>

### E-SUBCON-269 · Accepted warehouse rules at submission

`validation` · trigger `before_submit (validate with submit action)` · applies to Subcontracting Receipt · confidence high

At submission, every row with a non-zero accepted `qty` needs an accepted warehouse; a missing one is filled from the header `set_warehouse`, and without that the submission is refused. A row whose accepted warehouse equals its rejected warehouse is refused, whatever its quantity.

**Refused when**

- A row with accepted quantity has no warehouse and the header has none.
- Accepted and rejected warehouse of a row are the same.

**Evidence** [subcontracting_receipt.py L1412–1427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1412-L1427) `SubcontractingReceipt.validate_accepted_warehouse`; [subcontracting_receipt.py L219–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L219-L224) `SubcontractingReceipt.validate`

---

<a id="e-subcon-270"></a>

### E-SUBCON-270 · Consumption must cover the BOM requirement

`validation` · trigger `on_submit` · applies to Subcontracting Receipt · confidence high

On submission the consumed quantity of every raw material must be at least the BOM requirement. The difference consumed minus required is rounded to the precision of the item row `qty`; a negative difference refuses the submission and names the shortage, unit and item. The check is skipped for returns, and also when raw materials are backflushed based on `Material Transferred for Subcontract` while `validate_consumed_qty` is off.

**Settings**

- Buying Settings `backflush_raw_materials_of_subcontract_based_on` and `validate_consumed_qty` decide whether the check runs.

**Refused when**

- Total consumed quantity of a raw material is below the BOM requirement.

**Evidence** [subcontracting_receipt.py L1429–1456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1429-L1456) `SubcontractingReceipt.validate_bom_required_qty`; [subcontracting_receipt.py L289–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L289-L292) `SubcontractingReceipt.on_submit`

**Tests cited** `TestSubcontractingReceipt.test_bom_required_qty_validation_based_on_bom`, `TestSubcontractingReceipt.test_bom_required_qty_validation_based_on_transfer`, `TestSubcontractingReceipt.test_bom_required_qty_validation_over_all_rows`

---

<a id="e-subcon-271"></a>

### E-SUBCON-271 · BOM requirement and consumption totals

`calculation` · trigger `called-by:validate_bom_required_qty` · applies to Subcontracting Receipt · confidence high

The requirement is accumulated per raw material over all item rows, skipping rows whose BOM allows alternative items (`allow_alternative_item`). For each BOM material of a row, the per unit consumption times the row accepted plus rejected plus process loss quantity times `conversion_factor` is rounded to the given precision and added. The materials are read for the row item, BOM, `include_exploded_items` flag and `job_card`. Consumption is the plain sum of `consumed_qty` per raw material over all consumed rows, so shortages are judged per material across the whole document.

**Evidence** [subcontracting_receipt.py L1458–1476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1458-L1476) `SubcontractingReceipt.get_rm_wise_required_qty`; [subcontracting_receipt.py L1478–1484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1478-L1484) `SubcontractingReceipt.get_rm_wise_consumed_qty`; [subcontracting_controller.py L1929–1931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1929-L1931) `SubcontractingController.get_qty_for_costing`

**Tests cited** `TestSubcontractingReceipt.test_bom_required_qty_validation_over_all_rows`

---

<a id="e-subcon-272"></a>

### E-SUBCON-272 · Returned quantity written to the order and the receipt

`state` · trigger `on_submit and on_cancel of a return` · applies to Subcontracting Receipt · confidence high

A return adds two quantity roll-ups. The `returned_qty` of the Subcontracting Order Item is built from the negated `qty` of return rows. The `returned_qty` of the returned receipt row is built from the negated `received_qty`, and drives `per_returned` of that receipt against received plus process loss quantity, because a return sends back no process loss. The shared overflow check is turned off for the second roll-up, since over-returns are checked elsewhere. A non-return adds neither.

**Evidence** [subcontracting_receipt.py L1486–1517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1486-L1517) `SubcontractingReceipt.update_status_updater_args`; [subcontracting_receipt.py L289–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L289-L294) `SubcontractingReceipt.on_submit`; [subcontracting_receipt.py L342–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L342-L345) `SubcontractingReceipt.on_cancel`

**Tests cited** `TestSubcontractingReceipt.test_full_return_of_receipt_with_process_loss_marks_it_returned`

---

<a id="e-subcon-273"></a>

### E-SUBCON-273 · Status of a Subcontracting Receipt

`state` · trigger `on_submit, on_cancel` · applies to Subcontracting Receipt · confidence high

When no status is passed, a draft is `Draft`, a cancelled document is `Cancelled`, and a submitted document is `Return` if it is a return, `Return Issued` if `per_returned` equals 100, and `Completed` otherwise. In that case a return also recomputes the status of the returned receipt. An explicitly passed status is written as given, without touching the returned receipt. The status is stored directly, by default without changing the modification time.

**Evidence** [subcontracting_receipt.py L1519–1542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1519-L1542) `SubcontractingReceipt.update_status`; [subcontracting_receipt.py L304–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L304-L309) `SubcontractingReceipt.on_submit`

**Tests cited** `TestSubcontractingReceipt.test_full_return_with_secondary_items_marks_the_receipt_returned`

---

<a id="e-subcon-274"></a>

### E-SUBCON-274 · General ledger entries exist only under perpetual inventory

`posting` · trigger `on_submit, on_cancel, reposting` · applies to Subcontracting Receipt · confidence high

A Subcontracting Receipt produces general ledger entries only when perpetual inventory is enabled for its company. The entries for the item rows are built first, then those for landed cost vouchers, and the whole list is passed through the shared ledger mapping routine, which is told whether this is a reposting run.

**Evidence** [subcontracting_receipt.py L1544–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1544-L1554) `SubcontractingReceipt.get_gl_entries`

**Tests cited** `TestSubcontractingReceipt.test_subcontracting_receipt_gl_entry`, `TestSubcontractingReceipt.test_subcontracting_receipt_no_gl_entry`

---

<a id="e-subcon-275"></a>

### E-SUBCON-275 · Finished good stock debit and expense credits

`posting` · trigger `on_submit (get_gl_entries)` · applies to Subcontracting Receipt · confidence high

For every item row with non-zero `rate` and `qty` whose warehouse has an inventory account, that account is debited with the `stock_value_difference` of the row stock ledger entry that is not cancelled. The service cost is `service_cost_per_qty` times the service quantity (accepted plus rejected plus lost, or for accepted return rows `qty` times the receipt received ratio), rounded to the amount precision. The row expense account is credited with the stock value minus the service cost. The service expense account, or the expense account when there is none, is credited with the service cost. All lines carry the row cost center and project and the header remarks, or a default remark.

**Formula**

service_cost = round(service_cost_per_qty * service_qty); expense credit = stock_value_difference - service_cost

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | inventory account of accepted warehouse | expense account and service expense account | stock value difference, split into service cost and remainder, company currency | cancellation reverses the entries |

**Evidence** [subcontracting_receipt.py L1556–1650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1556-L1650) `SubcontractingReceipt.make_item_gl_entries`; [subcontracting_controller.py L1929–1931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1929-L1931) `SubcontractingController.get_qty_for_costing`

**Tests cited** `TestSubcontractingReceipt.test_subcontracting_receipt_for_service_expense_account`, `TestSubcontractingReceipt.test_service_cost_of_rejected_and_lost_qty_is_credited_to_the_service_account`

---

<a id="e-subcon-276"></a>

### E-SUBCON-276 · Value not taken into stock is booked as a loss

`posting` · trigger `on_submit (get_gl_entries)` · applies to Subcontracting Receipt · confidence high

For a row posted to stock, the row `amount` minus the stock value difference, rounded to the amount precision, is a loss when it is not zero: the company `stock_adjustment_account` is debited and the row expense account credited with it. The signed value is used, so a negative difference produces negative debit and credit lines.

**Formula**

loss = round(amount - stock_value_difference)

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | stock adjustment account | row expense account | row amount less stock value difference | reversed on cancel |

**Evidence** [subcontracting_receipt.py L1583–1676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1583-L1676) `SubcontractingReceipt.make_item_gl_entries`

**Tests cited** `TestSubcontractingReceipt.test_value_short_of_the_receipt_amount_is_a_stock_adjustment_loss`

---

<a id="e-subcon-277"></a>

### E-SUBCON-277 · Warehouses without an inventory account are reported

`posting` · trigger `on_submit (get_gl_entries)` · applies to Subcontracting Receipt · confidence high

When the warehouse of a row with rate and quantity has no inventory account, no finished good lines are posted for it, the warehouse name is collected, and at the end a message lists the collected warehouses without stopping the posting. Because the test looks at both the accepted and rejected warehouse names, the same warehouse can be listed more than once.

**Evidence** [subcontracting_receipt.py L1650–1676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1650-L1676) `SubcontractingReceipt.make_item_gl_entries`; [subcontracting_receipt.py L1690–1717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1690-L1717) `SubcontractingReceipt.make_item_gl_entries`

---

<a id="e-subcon-278"></a>

### E-SUBCON-278 · Additional cost debit on items and credit per cost row

`posting` · trigger `on_submit (get_gl_entries)` · applies to Subcontracting Receipt · confidence high

Every item row with a non-zero `additional_cost_per_qty` debits its expense account with `received_qty` times that cost per unit. Every additional cost row credits its own expense account with `base_amount` when that is non-zero or the row account currency differs from the company currency, and with `amount` otherwise. Both use the header `cost_center`, or the company default cost center.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | item expense account | expense account of each additional cost row | additional cost, company currency | reversed on cancel |

**Evidence** [subcontracting_receipt.py L1655–1717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1655-L1717) `SubcontractingReceipt.make_item_gl_entries`

**Tests cited** `TestSubcontractingReceipt.test_additional_cost_without_base_amount`

---

<a id="e-subcon-279"></a>

### E-SUBCON-279 · Raw material consumption posting

`posting` · trigger `on_submit (get_gl_entries)` · applies to Subcontracting Receipt · confidence high

For every item row, also one with no accepted quantity, each consumed raw material of that row with non-zero `amount` credits the inventory account of the supplier warehouse (`supplier_warehouse`) and debits the raw material expense account, or the item row expense account when none is set. The cost center is that of the raw material row, else of the item row; the project is that of the item row.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | raw material or item expense account | supplier warehouse inventory account | consumed raw material amount | reversed on cancel |

**Evidence** [subcontracting_receipt.py L1719–1753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1719-L1753) `SubcontractingReceipt._make_supplied_items_gl_entries`; [subcontracting_receipt.py L1562–1680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1562-L1680) `SubcontractingReceipt.make_item_gl_entries`

**Tests cited** `TestSubcontractingReceipt.test_rejected_only_row_posts_raw_material_gl_entry`, `TestSubcontractingReceipt.test_subcontracting_receipt_gl_entry_with_different_rm_expense_accounts`

---

<a id="e-subcon-280"></a>

### E-SUBCON-280 · Landed cost voucher postings for receipt rows

`posting` · trigger `on_submit and reposting (get_gl_entries)` · applies to Subcontracting Receipt · confidence high

When submitted landed cost vouchers refer to the receipt, each row with a `landed_cost_voucher_amount` posts, for every voucher charge entry of that item and row with a non-zero amount: a credit to the charge expense account of the company currency amount (`base_amount` when non-zero or the account currency is foreign, else `amount`), with `amount` as account currency credit, using the dimensions of the entry and falling back to the row cost center and project; and on the item expense account a negative credit of the same amount with `amount` as account currency debit. Without vouchers nothing is posted.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | item expense account (entered as a negative credit) | landed cost charge expense account | voucher charge allocated to the row | reversed on cancel |

**Evidence** [subcontracting_receipt.py L1755–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1755-L1812) `SubcontractingReceipt.make_item_gl_entries_for_lcv`

---

<a id="e-subcon-281"></a>

### E-SUBCON-281 · Purchase Receipt created automatically on submission

`automation` · trigger `on_submit` · applies to Subcontracting Receipt · confidence high

When the Buying Settings switch `auto_create_purchase_receipt` is on, submitting a Subcontracting Receipt creates and saves the service Purchase Receipt and shows a notification. It is not submitted. For a return the creation routine does nothing.

**Settings**

- Buying Settings `auto_create_purchase_receipt` turns the behaviour on.

**Evidence** [subcontracting_receipt.py L1814–1816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1814-L1816) `SubcontractingReceipt.auto_create_purchase_receipt`; [subcontracting_receipt.py L304–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L304-L310) `SubcontractingReceipt.on_submit`; [subcontracting_receipt.py L1845–1860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1845-L1860) `make_purchase_receipt`

**Tests cited** `TestSubcontractingReceipt.test_auto_create_purchase_receipt`

---

<a id="e-subcon-282"></a>

### E-SUBCON-282 · Reserved raw material stock is consumed by the receipt

`integration` · trigger `on_submit and on_cancel (reservation update)` · applies to Subcontracting Receipt · confidence high

A receipt is considered to use reserved stock when the Subcontracting Order of any consumed raw material row has a submitted Stock Reservation Entry whose delivered quantity is below its reserved quantity. Only then, and only for a non-return, does the shared reservation update run for the receipt, working on `consumed_qty` of the consumed rows.

**Evidence** [subcontracting_receipt.py L1818–1827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1818-L1827) `SubcontractingReceipt.has_reserved_stock`; [stock_controller.py L2590–2625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2590-L2625) `StockController.update_stock_reservation_entries`; [stock_reservation_entry.py L1281–1306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1281-L1306) `get_sre_details_for_voucher`

---

<a id="e-subcon-283"></a>

### E-SUBCON-283 · Creating a return of a Subcontracting Receipt

`integration` · trigger `api:erpnext.subcontracting.doctype.subcontracting_receipt.subcontracting_receipt.make_subcontract_return` · applies to Subcontracting Receipt · confidence high

The standard return action builds a return document from the receipt through the shared return mapper, optionally into a given target document. The form offers it on a submitted non-return receipt whose `per_returned` is below 100. Nothing is saved by the action itself.

**Evidence** [subcontracting_receipt.py L1838–1841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1838-L1841) `make_subcontract_return`; [subcontracting_receipt.js L82–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L82-L90) `<module>`

---

<a id="e-subcon-284"></a>

### E-SUBCON-284 · Creating a return of rejected goods

`integration` · trigger `api:erpnext.subcontracting.doctype.subcontracting_receipt.subcontracting_receipt.make_subcontract_return_against_rejected_warehouse` · applies to Subcontracting Receipt · confidence high

A second return action builds the return with the rejected quantity of the receipt as the quantity to send back (`return_against_rejected_qty`). When the receipt still has rejected quantity to return, the form asks the user whether to return from the rejected warehouse, ticked by default, and calls this action if so and the standard return otherwise.

**Evidence** [subcontracting_receipt.py L1831–1834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1831-L1834) `make_subcontract_return_against_rejected_warehouse`; [subcontracting_receipt.js L92–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L92-L130) `<module>`

**Tests cited** `TestSubcontractingReceipt.test_subcontract_return_from_rejected_warehouse`

---

<a id="e-subcon-285"></a>

### E-SUBCON-285 · Preconditions for making the service Purchase Receipt

`validation` · trigger `api:erpnext.subcontracting.doctype.subcontracting_receipt.subcontracting_receipt.make_purchase_receipt` · applies to Subcontracting Receipt · confidence high

The action, callable only by POST, loads the receipt and returns nothing for a return. It refuses a receipt that is not submitted or already has a non-return Purchase Receipt in draft or submitted state, a receipt whose rows name no Purchase Order, and a receipt whose Purchase Orders cannot share one Purchase Receipt.

**Refused when**

- The receipt is not submitted.
- A Purchase Receipt already exists for it.
- No row refers to a Purchase Order.
- The Purchase Orders differ in currency, taxes or discount.

**Evidence** [subcontracting_receipt.py L1845–1876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1845-L1876) `make_purchase_receipt`; [subcontracting_receipt.py L1999–2005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1999-L2005) `validate_no_purchase_receipt_made`

**Tests cited** `TestSubcontractingReceipt.test_purchase_receipt_only_once_from_submitted_receipt`

---

<a id="e-subcon-286"></a>

### E-SUBCON-286 · Only one Purchase Receipt per Subcontracting Receipt

`validation` · trigger `validate of Purchase Receipt; make_purchase_receipt` · applies to Purchase Receipt, Subcontracting Receipt · confidence high

A Subcontracting Receipt may have only one Purchase Receipt that is not a return and not cancelled. A Purchase Receipt that is not a return and names a `subcontracting_receipt` is checked on its own validation too, excluding itself.

**Refused when**

- Another draft or submitted non-return Purchase Receipt already refers to the Subcontracting Receipt.

**Evidence** [subcontracting_receipt.py L2008–2022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L2008-L2022) `validate_single_purchase_receipt`; [subcontracting_receipt.py L1999–2005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1999-L2005) `validate_no_purchase_receipt_made`; [purchase_receipt.py L303–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L303-L305) `PurchaseReceipt.validate`

---

<a id="e-subcon-287"></a>

### E-SUBCON-287 · Purchase Receipt service lines from receipt quantities

`calculation` · trigger `called-by:make_purchase_receipt` · applies to Subcontracting Receipt · confidence high

Only Purchase Order rows referred to by receipt rows are mapped, from submitted orders, one order after another into one Purchase Receipt. For each, the conversion ratio is the order row `qty` divided by its `fg_item_qty`. The Purchase Receipt `qty` is the ratio times the sum of accepted plus process loss quantity of the matching receipt rows, because the job worker is paid for units lost in process, and `rejected_qty` is the ratio times the sum of rejected quantity. The warehouse is that of the first matching row, the rejected warehouse the first one set, and `subcontracting_receipt_item` the first row name. No rounding is applied here.

**Formula**

qty = order row qty / fg_item_qty * sum of accepted and process loss quantity

**Evidence** [subcontracting_receipt.py L1862–1947](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1862-L1947) `make_purchase_receipt`; [subcontracting_receipt.py L1878–1893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1878-L1893) `make_purchase_receipt.update_item`

**Tests cited** `TestSubcontractingReceipt.test_purchase_receipt_receives_the_service_for_process_loss_qty`, `TestSubcontractingReceipt.test_purchase_receipt_maps_all_receipt_rows`

---

<a id="e-subcon-288"></a>

### E-SUBCON-288 · Header and taxes of the mapped Purchase Receipt

`defaulting` · trigger `called-by:make_purchase_receipt` · applies to Subcontracting Receipt · confidence high

After each order is mapped, shared defaults are filled and the posting date and time, `supplier_warehouse` and the link to the Subcontracting Receipt are copied from it, with `is_subcontracted` 1 and `is_old_subcontracting_flow` 0. Tax rows that are tax withholding rows are never copied. All other tax rows of the first order are copied; from later orders only `Actual` charges are copied. Totals and taxes are recalculated once all orders are mapped.

**Evidence** [subcontracting_receipt.py L1895–1952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1895-L1952) `make_purchase_receipt`

**Tests cited** `TestSubcontractingReceipt.test_auto_create_purchase_receipt_with_tax_withholding_row`, `TestSubcontractingReceipt.test_purchase_receipt_keeps_purchase_order_currency`

---

<a id="e-subcon-289"></a>

### E-SUBCON-289 · Merging repeated actual charges from several orders

`calculation` · trigger `called-by:make_purchase_receipt` · applies to Subcontracting Receipt · confidence high

Actual charges of a later order are added into matching Actual rows of the first order. Rows match when account head, category, add or deduct flag, cost center, project and every accounting dimension are equal; repeated charges are matched one for one by position. A matched row adds its `tax_amount` to the first row and is removed; an unmatched row stays. Row numbers are then renumbered from 1.

**Evidence** [subcontracting_receipt.py L1977–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1977-L1996) `merge_order_charges`; [subcontracting_receipt.py L2096–2104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L2096-L2104) `get_charge_key_fields`

**Tests cited** `TestSubcontractingReceipt.test_purchase_receipt_merges_repeated_charges_by_position`, `TestSubcontractingReceipt.test_purchase_receipt_keeps_charges_of_every_order`

---

<a id="e-subcon-290"></a>

### E-SUBCON-290 · Fallback service lines when no row was mapped

`calculation` · trigger `called-by:make_purchase_receipt` · applies to Subcontracting Receipt · confidence high

If the mapping produced no item rows, lines are built from the Purchase Orders directly. Receipt quantities are keyed by finished good item and Purchase Order, a later row with the same key replacing the earlier quantity. For every order row whose `fg_item` matches, the quantity is (`stock_qty` minus `received_qty`) times the receipt quantity divided by `fg_item_qty`; non-zero quantities add a line with the order row item, rate, warehouse, project, cost center and order references.

**Edge cases**

- A negative result, when more was already received than ordered, still adds a line.

**Open questions**

- Receipt rows without a purchase order, for example secondary rows, would be looked up as an order with an empty name; the outcome was not established.

**Evidence** [subcontracting_receipt.py L2113–2138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L2113-L2138) `add_po_items_to_pr`; [subcontracting_receipt.py L1953–1956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1953-L1956) `make_purchase_receipt`

**Tests cited** `TestSubcontractingReceipt.test_auto_create_purchase_receipt_with_no_reference_of_po_item`

---

<a id="e-subcon-291"></a>

### E-SUBCON-291 · Saving and submitting the mapped Purchase Receipt

`automation` · trigger `called-by:make_purchase_receipt` · applies to Subcontracting Receipt · confidence high

When the caller asks to save or submit and the user may create Purchase Receipts, the document is saved. If submission was asked for and permitted it is attempted, and a failure is recorded as a comment on the saved draft instead of being raised. A notification with a link is shown only when requested and only after a save. Otherwise the unsaved document is returned.

**Evidence** [subcontracting_receipt.py L1953–1974](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1953-L1974) `make_purchase_receipt`

---

<a id="e-subcon-292"></a>

### E-SUBCON-292 · When several Purchase Orders may share one receipt

`validation` · trigger `validate (receipt, not a return); make_purchase_receipt` · applies to Subcontracting Receipt · confidence high

Zero or one Purchase Order is always accepted. Several orders, taken once each in row order, are accepted only when they all give the same combination of currency, tax terms and discount terms; otherwise the user is told to make one Subcontracting Receipt per order.

**Refused when**

- The Purchase Orders of the receipt differ in currency, taxes or discounts.

**Evidence** [subcontracting_receipt.py L2029–2031](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L2029-L2031) `can_combine_purchase_orders`; [subcontracting_receipt.py L2025–2026](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L2025-L2026) `get_purchase_orders`; [subcontracting_receipt.py L2034–2050](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L2034-L2050) `get_purchase_order_terms`; [subcontracting_receipt.py L2107–2110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L2107-L2110) `get_uncombinable_orders_message`; [subcontracting_receipt.py L252–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L252-L254) `SubcontractingReceipt.validate_purchase_orders_share_terms`

**Tests cited** `TestSubcontractingReceipt.test_receipt_refuses_orders_in_different_currencies`, `TestSubcontractingReceipt.test_receipt_refuses_orders_with_different_taxes`, `TestSubcontractingReceipt.test_purchase_receipt_combines_orders_with_the_same_tax`

---

<a id="e-subcon-293"></a>

### E-SUBCON-293 · Which taxes and discounts must be identical

`calculation` · trigger `called-by:get_purchase_order_terms` · applies to Subcontracting Receipt · confidence high

Order tax rows are read in row order, leaving out tax withholding rows. Compared per row are charge type, referenced row, rate, the included-in-price flag, account head, category, add or deduct, cost center, project and accounting dimensions. Actual charges are left out of the comparison unless some row is computed `On Previous Row Amount` or `On Previous Row Total`, in which case all rows are compared; the tax amount itself is never compared. A percentage discount compares as the base it applies to plus the percentage; a fixed amount discount is unique to its order, so such an order can never be combined; no discount compares as equal.

**Evidence** [subcontracting_receipt.py L2053–2067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L2053-L2067) `get_purchase_order_taxes`; [subcontracting_receipt.py L2079–2093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L2079-L2093) `get_tax_terms`; [subcontracting_receipt.py L2070–2076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L2070-L2076) `get_discount_terms`; [subcontracting_receipt.py L2096–2104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L2096-L2104) `get_charge_key_fields`; [subcontracting_receipt.py L32–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L32-L32) `<module>`

**Tests cited** `TestSubcontractingReceipt.test_receipt_refuses_orders_whose_taxed_freight_cannot_merge`, `TestSubcontractingReceipt.test_receipt_refuses_orders_with_different_discounts`, `TestSubcontractingReceipt.test_receipt_refuses_orders_with_taxes_in_different_cost_centers`

---

<a id="e-subcon-294"></a>

### E-SUBCON-294 · Related documents of a receipt

`data-model` · trigger `client` · applies to Subcontracting Receipt · confidence high

The connections panel of a Subcontracting Receipt shows Purchase Order, Purchase Receipt, Subcontracting Order, Quality Inspection, Project and returns. Orders, projects and inspections are found from the item rows; other documents through `subcontracting_receipt`, and returns through `return_against`.

**Evidence** [subcontracting_receipt_dashboard.py L4–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt_dashboard.py#L4-L29) `get_data`

---

<a id="e-subcon-295"></a>

### E-SUBCON-295 · Common filters and date range check of the inward order reports

`report` · trigger `report:Subcontracted Items To Be Delivered, Subcontracted Raw Materials To Be Received, Subcontracting Inward Order Summary` · applies to Subcontracting Inward Order · confidence high

The three inward order reports list only submitted Subcontracting Inward Orders of the chosen company whose `transaction_date` lies between `from_date` and `to_date`, optionally for one customer. A from date later than the to date is refused. Lists respect the user permissions. The first columns are order, date and customer.

**Refused when**

- The from date is after the to date.

**Evidence** [utils.py L5–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/utils.py#L5-L14) `get_inward_order_filters`; [utils.py L31–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/utils.py#L31-L48) `get_inward_order_columns`; [subcontracted_items_to_be_delivered.py L9–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/subcontracted_items_to_be_delivered/subcontracted_items_to_be_delivered.py#L9-L12) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-subcon-296"></a>

### E-SUBCON-296 · Report filter defaults

`report` · trigger `report filters of the inward order reports` · applies to Subcontracting Inward Order · confidence high

The report filters require a company (default the user company), a from date (default one month before today) and a to date (default today); customer is optional. The summary report has one more optional filter for a single order.

**Evidence** [subcontracting_inward_report_filters.js L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/subcontracting_inward_report_filters.js#L1-L32) `<module>`; [subcontracted_items_to_be_delivered.js L1–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/subcontracted_items_to_be_delivered/subcontracted_items_to_be_delivered.js#L1-L3) `<module>`

---

<a id="e-subcon-297"></a>

### E-SUBCON-297 · Finished goods still to be delivered to customers

`report` · trigger `report:Subcontracted Items To Be Delivered` · applies to Subcontracting Inward Order · confidence high

The report lists finished good rows of inward orders whose status is not `Closed`, ordered by date, order and row. Pending quantity is `qty` minus `delivered_qty`, rounded to the order item quantity precision; only rows with a pending quantity above zero are shown. Columns are finished good, name, unit, ordered, produced, delivered and pending. Customer returns do not add to the pending quantity.

**Formula**

pending = round(qty - delivered_qty)

**Evidence** [subcontracted_items_to_be_delivered.py L15–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/subcontracted_items_to_be_delivered/subcontracted_items_to_be_delivered.py#L15-L27) `get_data`; [utils.py L17–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/utils.py#L17-L28) `get_open_inward_order_rows`; [subcontracted_items_to_be_delivered.py L30–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/subcontracted_items_to_be_delivered/subcontracted_items_to_be_delivered.py#L30-L46) `get_columns`

---

<a id="e-subcon-298"></a>

### E-SUBCON-298 · Customer raw materials still to be received

`report` · trigger `report:Subcontracted Raw Materials To Be Received` · applies to Subcontracting Inward Order · confidence high

The report lists raw material rows marked as customer provided (`is_customer_provided_item`) of inward orders that are not `Closed` and whose `per_produced` is below 100. The process loss quantity is `required_qty` divided by the finished good order row `qty` times that row `process_loss_qty`, rounded to the required quantity precision. Pending is required minus received plus returned plus process loss, rounded the same way, and only rows with pending above zero are shown. Columns are finished good, raw material, unit, required, received, returned, process loss and pending.

**Formula**

loss = round(required_qty / finished good qty * finished good process_loss_qty); pending = round(required - received + returned + loss)

**Evidence** [subcontracted_raw_materials_to_be_received.py L15–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/subcontracted_raw_materials_to_be_received/subcontracted_raw_materials_to_be_received.py#L15-L35) `get_data`; [subcontracted_raw_materials_to_be_received.py L38–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/subcontracted_raw_materials_to_be_received/subcontracted_raw_materials_to_be_received.py#L38-L48) `set_pending_qty`; [subcontracted_raw_materials_to_be_received.py L51–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/subcontracted_raw_materials_to_be_received/subcontracted_raw_materials_to_be_received.py#L51-L62) `get_finished_goods`; [utils.py L17–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/utils.py#L17-L28) `get_open_inward_order_rows`; [subcontracted_raw_materials_to_be_received.py L65–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/subcontracted_raw_materials_to_be_received/subcontracted_raw_materials_to_be_received.py#L65-L93) `get_columns`

---

<a id="e-subcon-299"></a>

### E-SUBCON-299 · Inward order summary rows and columns

`report` · trigger `report:Subcontracting Inward Order Summary` · applies to Subcontracting Inward Order · confidence high

The summary lists each finished good row of the matching inward orders, whatever their status, ordered by date, order and row, optionally for one `subcontracting_inward_order`. The customer provided raw materials of each finished good row are listed beside it in row order: the first output row carries the finished good columns together with the first raw material, further rows leave the finished good columns empty, and a finished good without such materials gives one row. Columns are status, finished good, unit, ordered, produced, delivered and returned by customer, then raw material, unit, required, received, consumed and returned to customer. No figure is computed.

**Evidence** [subcontracting_inward_order_summary.py L14–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/subcontracting_inward_order_summary/subcontracting_inward_order_summary.py#L14-L22) `get_data`; [subcontracting_inward_order_summary.py L25–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/subcontracting_inward_order_summary/subcontracting_inward_order_summary.py#L25-L47) `get_finished_goods`; [subcontracting_inward_order_summary.py L50–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/subcontracting_inward_order_summary/subcontracting_inward_order_summary.py#L50-L71) `get_raw_materials`; [subcontracting_inward_order_summary.py L74–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/subcontracting_inward_order_summary/subcontracting_inward_order_summary.py#L74-L80) `get_finished_good_rows`; [subcontracting_inward_order_summary.py L83–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/subcontracting_inward_order_summary/subcontracting_inward_order_summary.py#L83-L121) `get_columns`

---
