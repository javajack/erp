---
title: "E-STK-ENTRY: rules 121 to 240"
description: "Rule catalogue for Stock entry, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Stock entry](/kb/inventory/e-stk-entry/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-entry-121"></a>

### E-STK-ENTRY-121 · Prioritize manual tracking

`defaulting` · trigger `validate` · applies to Stock Entry · confidence high

For the three inward flows of [E-STK-ENTRY-118](/kb/rules/e-stk-entry-1/#e-stk-entry-118), every row without a bundle or with a wrong-sized one draws its serials and batches from the reserved pool of its inward order detail. Rows with both entered serial numbers and an entered batch draw first, then rows with entered serial numbers only, then rows with an entered batch only, then the rest, keeping document order within each group. Entries count as entered only on rows using the direct serial and batch fields; for a row with a bundle they are its distinct serials and first batch, otherwise the typed serials and batch, and they restrict the draw. If something was entered, a positive shortfall remains and everything entered was taken (all serials, or else the batch), extra quantity is drawn without restriction, merged, and both direct fields are cleared. A row with more than one selected batch stops using direct fields; a row still using them has a blank serial field filled with the picked serials, one per line, and a blank batch filled with the first picked batch. A row that entered neither serial numbers nor a batch never counts as taken, so it is never topped up.

**Conditions**

- [E-STK-ENTRY-118](/kb/rules/e-stk-entry-1/#e-stk-entry-118) applies and the bundle is absent or resized.

**Steps**

1. Disable direct mode for multiple batches. Otherwise in direct mode fill blank serial text with newline-separated picks and blank batch with the first selection.
2. Return serial and batch selections indexed by row name.

**Edge cases**

- These row fields are written on draft saves too, because this step runs before the draft exit of [E-STK-ENTRY-116](/kb/rules/e-stk-entry-1/#e-stk-entry-116).
- When an entered serial or batch is not available in the pool, no top-up is done and the typed values stay on the row.
- A row with no inward order detail has an empty pool and gets an empty selection.

**Formula**

Shortfall = stock quantity less batch total or, when that total is zero, serial count, rounded at tracking entry quantity precision.

**Evidence** [stock_entry.py L2945–2979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2945-L2979) `StockEntry.set_serial_batch_fields_for_subcontracting_inward`; [stock_entry.py L6167–6173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6167-L6173) `get_entered_serial_nos_and_batch`; [stock_entry.py L6176–6181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6176-L6181) `is_entered_taken`; [serial_batch_bundle.py L1834–1856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1834-L1856) `get_serial_batch_list_from_item`; [stock_entry.py L6184–6204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6184-L6204) `take_reserved_entries`; [stock_entry.py L6167–6173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6167-L6173) `get_entered_serial_nos_and_batch`

---

<a id="e-stk-entry-122"></a>

### E-STK-ENTRY-122 · Bill-based subcontract requirements

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For Send to Subcontractor with the selected order, sum supplied requirements matching original or actual item. If zero, read the order item bill by parent and subcontracted item without using its result. If alternatives are allowed, retry using one Item Alternative original found by alternative code. Recalculate the ceiling using that requirement.

**Conditions**

- Buying Settings `backflush_raw_materials_of_subcontract_based_on` is BOM and the dispatch references an order.
- The order checked is the purchase order when one is set, otherwise the inward subcontracting order, otherwise the subcontracting order; the check runs on validate for Send to Subcontractor only when that link is filled, and every row is checked.

**Settings**

- Buying Settings `over_transfer_allowance` increases each item ceiling.
- Buying Settings `backflush_raw_materials_of_subcontract_based_on` defaults to BOM.
- Buying Settings `over_transfer_allowance` has no explicit metadata default.

**Refused when**

- Reject a still-zero requirement and identify the item missing from the order supplies.

**Edge cases**

- The required quantity adds up all supplied rows of the order with the same raw material, whatever finished item they belong to.

**Formula**

Allowed = required × (1 + allowance / 100).

**Evidence** [stock_entry.py L3035–3097](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3035-L3097) `StockEntry.validate_subcontract_order`; [buying_settings.json L108–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L108-L114) `<module>`; [buying_settings.json L116–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L116-L122) `<module>`; [stock_entry.py L277–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L277-L303) `StockEntry.__init__`

---

<a id="e-stk-entry-123"></a>

### E-STK-ENTRY-123 · Cumulative supplier dispatch

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Sum submitted Send to Subcontractor stock quantity by nonblank original or actual code. For Purchase Order match both order and purchase detail, otherwise match subcontracting order. Only for Subcontracting Order subtract submitted Material Transfer returns for that order and effective code. Add current rows cumulatively by effective code, even across different purchase details.

**Conditions**

- [E-STK-ENTRY-122](/kb/rules/e-stk-entry-2/#e-stk-entry-122) found a requirement.

**Settings**

- Database `float_precision` as integer or 3 controls both comparisons.

**Refused when**

- Reject a net amount above the allowed quantity after rounding both and identify row, item, limit and order.

**Edge cases**

- When a substitute item is accepted through Item Alternative on a row without `original_item`, earlier dispatches and returns are totalled under the substitute's own code while the ceiling comes from the original item's requirement.
- For a purchase order the returns are not subtracted.
- The refusal shows the unrounded ceiling.

**Formula**

Net sent = previous dispatch + running current stock quantity − returns.

**Evidence** [stock_entry.py L3051–3055](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3051-L3055) `StockEntry.validate_subcontract_order`; [stock_entry.py L3099–3155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3099-L3155) `StockEntry.validate_subcontract_order`

---

<a id="e-stk-entry-124"></a>

### E-STK-ENTRY-124 · Recover missing supply links

`defaulting` · trigger `validate` · applies to Stock Entry · confidence high

For an accepted bill-based dispatch without its configured material detail, look up a submitted supplied row by order parent, original or actual raw code and subcontracted main item. Persist the returned name directly when found. A permitted alternative can remain unlinked.

**Conditions**

- [E-STK-ENTRY-123](/kb/rules/e-stk-entry-2/#e-stk-entry-123) passes and the supply reference is absent.

**Refused when**

- If no match exists and alternatives are disallowed, reject and identify the missing supplied item and order.

**Evidence** [stock_entry.py L3156–3180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3156-L3180) `StockEntry.validate_subcontract_order`

---

<a id="e-stk-entry-125"></a>

### E-STK-ENTRY-125 · Transfer-based subcontract attribution

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For dispatch based on Material Transferred for Subcontract, collect finished codes from all order items and map supplied row names to main codes by parent. Require a subcontracted code from that set. If its current supplied link maps to another or missing main code, look up a submitted row for order, effective raw code and selected main item. Persist a differing result even if null.

**Conditions**

- Send to Subcontractor references the configured order.

**Settings**

- Buying Settings `backflush_raw_materials_of_subcontract_based_on` selects transfer-based matching instead of the bill ceiling.
- Buying Settings `backflush_raw_materials_of_subcontract_based_on` defaults to BOM.

**Refused when**

- Reject a missing subcontracted code and identify the raw material row.
- Reject a code outside the order outputs and identify the order and code.

**Edge cases**

- This mode applies no quantity ceiling and does not require the raw material to be found in the order's supplied rows.
- A setting value other than the two options performs neither the ceiling check nor this attribution.

**Evidence** [stock_entry.py L3038–3045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3038-L3045) `StockEntry.validate_subcontract_order`; [stock_entry.py L3181–3215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3181-L3215) `StockEntry.validate_subcontract_order`; [stock_entry.py L3217–3224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3217-L3224) `StockEntry.get_order_finished_goods`; [stock_entry.py L3226–3235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3226-L3235) `StockEntry.get_finished_good_of_order_rows`; [buying_settings.json L108–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L108-L114) `<module>`

---

<a id="e-stk-entry-126"></a>

### E-STK-ENTRY-126 · Finished row bill membership

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For a finished row carrying a bill, check original item or current code against an active bill. Accept case-insensitive matches in raw or secondary rows, direct product or the item’s variant template. Skip membership for an empty code.

**Conditions**

- A finished detail has a bill link.

**Refused when**

- Reject an inactive bill and request activation.
- Outside test mode reject an unsubmitted bill and require submission.
- Reject a populated code without any match and identify item and bill.

**Evidence** [stock_entry.py L3237–3241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3237-L3241) `StockEntry.validate_bom`; [bom.py L1954–1968](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1954-L1968) `validate_bom_no`; [bom.py L1978–1985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1978-L1985) `get_usable_bom`; [bom.py L1988–1992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1988-L1992) `_bom_produces_item`

---

<a id="e-stk-entry-127"></a>

### E-STK-ENTRY-127 · Legacy subcontract purchase link

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For Send to Subcontractor referencing a Purchase Order read its `is_old_subcontracting_flow` flag. Other purposes and dispatches without purchase links skip this test.

**Conditions**

- A subcontract dispatch has a purchase order.

**Refused when**

- If legacy mode is false or absent reject and direct selection of a Subcontracting Order.

**Evidence** [stock_entry.py L3243–3254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3243-L3254) `StockEntry.validate_purchase_order`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-128"></a>

### E-STK-ENTRY-128 · Subcontract order availability

`validation` · trigger `validate,on_cancel` · applies to Stock Entry · confidence high

Prefer the subcontracting order, falling back to the inward subcontracting order. Read the selected document status and do nothing without either link.

**Conditions**

- An order is linked during validation or cancellation.

**Refused when**

- Reject Closed or On Hold orders and report type, name and status.

**Evidence** [stock_entry.py L3256–3262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3256-L3262) `StockEntry.validate_closed_subcontracting_order`; [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `check_on_hold_or_closed_status`

---

<a id="e-stk-entry-129"></a>

### E-STK-ENTRY-129 · Classified manufacture receipts

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Inspect target-only Manufacture rows. A finished flag or secondary type qualifies the row, while a valuation mode alone does not qualify it.

**Conditions**

- Manufacture has a target row without source.

**Refused when**

- Reject an unclassified receipt and ask for a secondary type or removal.

**Evidence** [stock_entry.py L3264–3272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3264-L3272) `StockEntry.validate_outputs_of_manufacture`; [stock_entry.py L409–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L409-L410) `StockEntry.validate`

**Tests cited** `TestStockEntry.test_manufacture_refuses_an_output_that_is_neither_finished_good_nor_secondary`

---

<a id="e-stk-entry-130"></a>

### E-STK-ENTRY-130 · Infer production outputs

`defaulting` · trigger `validate` · applies to Stock Entry · confidence high

Skip Manufacture classification if any finished target already has an item code. Otherwise use order production item or, only without order, bill item. Skip independent Manufacture when that lookup gives nothing. On target-only rows clear finished status for secondary or valuation types, mark other Repack outputs or matching production codes finished and leave unmatched cases alone. On all other rows clear finished and secondary flags.

**Conditions**

- The caller is classifying Manufacture or Repack outputs under [E-STK-ENTRY-015](/kb/rules/e-stk-entry-1/#e-stk-entry-015).

**Evidence** [stock_entry.py L3274–3295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3274-L3295) `StockEntry.mark_finished_and_secondary_items`; [stock_entry.py L3297–3304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3297-L3304) `StockEntry.get_finished_item`

**Tests cited** `TestStockEntry.test_independent_manufacture_entry`, `TestStockEntry.test_repack_multiple_fg`

---

<a id="e-stk-entry-131"></a>

### E-STK-ENTRY-131 · Finished output set

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Without a job card collect all flagged finished codes. Check each against the loaded order product if linked. Repeated rows of one code are acceptable and independent entries have no order comparison.

**Conditions**

- Manufacture or Repack has no card.

**Refused when**

- Reject a finished code differing from the work order and identify both.
- Reject an empty finished set and require an output.
- For Manufacture reject more than one distinct finished code and require one product.

**Evidence** [stock_entry.py L401–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L401-L407) `StockEntry.validate`; [stock_entry.py L3306–3347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3306-L3347) `StockEntry.validate_finished_goods`

**Tests cited** `TestStockEntry.test_manufacture_splits_cost_over_finished_good_rows`, `TestStockEntry.test_independent_manufacture_entry`

---

<a id="e-stk-entry-132"></a>

### E-STK-ENTRY-132 · Single entry production allowance

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Compare the current header completion alone with ordered quantity plus percentage allowance without an explicit precision adjustment. Independent Manufacture skips the comparison.

**Conditions**

- Manufacture has a work order and uses the no-card finished validation path.

**Settings**

- Manufacturing Settings `overproduction_percentage_for_work_order` controls extra output.
- Manufacturing Settings `overproduction_percentage_for_work_order` has no explicit metadata default.

**Refused when**

- Reject completion above maximum and report both quantities.
- A finished row whose item differs from the work order's product is refused, as [E-STK-ENTRY-131](/kb/rules/e-stk-entry-2/#e-stk-entry-131) states.
- An entry with no finished row is refused, as [E-STK-ENTRY-131](/kb/rules/e-stk-entry-2/#e-stk-entry-131) states.
- A Manufacture entry with more than one distinct finished item is refused, as [E-STK-ENTRY-131](/kb/rules/e-stk-entry-2/#e-stk-entry-131) states.

**Edge cases**

- The work order product and quantity are read first; when that lookup returns nothing the product is empty and the quantity 0, so every finished row counts as a mismatch.
- The finished-item refusals of [E-STK-ENTRY-131](/kb/rules/e-stk-entry-2/#e-stk-entry-131) are raised in this order: a mismatching finished row at once while rows are read, then a missing finished good, then several finished items, and only then this quantity check.

**Formula**

Maximum = order quantity × (1 + allowance / 100).

**Evidence** [stock_entry.py L3312–3316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3312-L3316) `StockEntry.validate_finished_goods`; [stock_entry.py L3349–3362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3349-L3362) `StockEntry.validate_finished_goods`; [manufacturing_settings.json L93–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L93-L99) `<module>`; [stock_entry.py L3318–3347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3318-L3347) `StockEntry.validate_finished_goods`

---

<a id="e-stk-entry-133"></a>

### E-STK-ENTRY-133 · Stock movement projection

`calculation` · trigger `called-by:validate_putaway_capacity` · applies to Stock Entry · confidence high

For each detail emit two tuples in row order with item and warehouse, source first and destination second. Include both tuples even for absent warehouse values.

**Conditions**

- A caller requests stock movements.
- The putaway capacity check calls this only when at least one enabled Putaway Rule exists; it ignores tuples without a warehouse, nets the quantities per item and warehouse and keeps only positive net receipts after rounding at the rule's capacity precision.

**Formula**

Source movement = negative numeric stock quantity. Target movement = positive numeric stock quantity.

**Evidence** [stock_entry.py L3364–3371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3364-L3371) `StockEntry.get_stock_movements`; [putaway_rule.py L535–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L535-L545) `validate_putaway_capacity`

---

<a id="e-stk-entry-134"></a>

### E-STK-ENTRY-134 · Two-phase stock posting

`posting` · trigger `on_submit, on_cancel, called-by:Repost Item Valuation, called-by:Landed Cost Voucher, called-by:ledger preview` · applies to Stock Entry · confidence high

Build both leg lists first. Outside cancellation post sources with dimension checks deferred, perform at most one pick-driven recalculation and replace target incoming rates by detail when recalculated. Post targets through the controller which refreshes voucher-wide batch quantities and checks reserved batches, then run pending dimension checks. Forward negative-stock and landed-voucher flags, both false by default.

**Conditions**

- Status other than 2 follows the split path. Status 2 sends the reversed concatenation of source then target lists once through the controller and exits.

**Steps**

1. The batch quantity change is the voucher-wide quantity rounded at batch quantity precision, added on submit and subtracted on cancel, on a locked batch record.

**Refused when**

- The second posting step refuses when a batch's quantity would become negative after this voucher, except on a landed cost repost; the message names the batch and quantity.

**Edge cases**

- A repost that recreates ledgers sets the stored status to 2, runs this routine to cancel, sets it back to 1 and runs it again to post, both times allowing negative stock.
- A landed cost voucher cancels and reposts the receiving voucher the same way, with its own flag and negative stock allowed.
- The stock ledger preview runs the submit path inside a transaction that is rolled back.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Target warehouse | Source warehouse | Converted stock units with row valuation on intake | Reverse both list and leg order in one call. |

**Evidence** [stock_entry.py L3373–3402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3373-L3402) `StockEntry.update_stock_ledger`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [repost_item_valuation.py L570–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L570-L578) `RepostItemValuation.recreate_stock_ledger_entries`; [landed_cost_voucher.py L538–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L538-L545) `LandedCostVoucher.update_landed_cost`; [stock_controller.py L2992–2995](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2992-L2995) `get_stock_ledger_preview`; [serial_batch_bundle.py L1782–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1782-L1790) `update_batch_qty`; [serial_batch_bundle.py L1795–1798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1795-L1798) `get_batch_current_qty`; [serial_batch_bundle.py L1803–1808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1803-L1808) `throw_negative_batch_validation`

**Tests cited** `TestStockEntry.test_auto_picked_repack_values_finished_good_at_consumed_cost`, `TestStockEntry.test_additional_cost_follows_auto_picked_transfer_rows`, `TestStockEntry.test_transfer_with_picked_and_auto_picked_rows_keeps_batch_qty`, `TestStockEntry.test_material_transfer_on_half_cent_moves_no_value`, `TestStockEntry.test_batch_transfer_on_half_cent_moves_no_value`, `TestStockEntry.test_serial_transfer_without_serial_wise_valuation_on_half_cent_moves_no_value`

---

<a id="e-stk-entry-135"></a>

### E-STK-ENTRY-135 · Revalue after automatic picks

`state` · trigger `on_submit` · applies to Stock Entry · confidence high

Check for any uncancelled ledger row of this voucher with negative actual quantity and automatic bundle creation. If present reload the entry, recompute pricing without resetting outgoing rates or enforcing missing rates, persist the document and all rows and signal changed rates. Otherwise return false.

**Conditions**

- Source posting has completed outside cancellation.

**Evidence** [stock_entry.py L3404–3421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3404-L3421) `StockEntry.recalculate_for_bundles_picked_while_posting`

**Tests cited** `TestStockEntry.test_auto_picked_transfer_batches_keep_their_rates`, `TestStockEntry.test_additional_cost_follows_auto_picked_transfer_rows`, `TestStockEntry.test_auto_picked_repack_values_finished_good_at_consumed_cost`

---

<a id="e-stk-entry-136"></a>

### E-STK-ENTRY-136 · Source movement and dependencies

`posting` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

For each nonempty source build a ledger row with zero incoming rate. Include cached stock unit, tracking bundle, posting date and time, company fiscal year, voucher and detail identifiers, row or header project, dimensions and cancellation flag. A two-sided movement depends on its own detail. Otherwise depend on the last finished row of Manufacture or Repack when present unless both item and warehouse coincide. Cancellation also carries populated legacy tracking fields.

**Conditions**

- A source warehouse exists.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Dependent receipt if any | Source warehouse | Negative stock quantity at outgoing valuation | Cancel under E-STK-ENTRY-134 with opposite quantity. |

**Evidence** [stock_entry.py L3423–3430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3423-L3430) `StockEntry.get_finished_item_row`; [stock_entry.py L3444–3464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3444-L3464) `StockEntry.get_sle_for_source_warehouse`; [stock_controller.py L1567–1602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1567-L1602) `StockController.get_sl_entries`

**Tests cited** `TestStockEntry.test_material_issue_gl_entry`, `TestStockEntry.test_material_transfer_gl_entry`, `TestStockEntry.test_reposting_for_depedent_warehouse`

---

<a id="e-stk-entry-137"></a>

### E-STK-ENTRY-137 · Source bundle direction

`validation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

At submitted status require an outward bundle for every bundled source. During cancellation look up an uncancelled Outward bundle for voucher and detail, replacing the current bundle only on a match.

**Conditions**

- Source row has tracking and status is submitted or cancelled.

**Refused when**

- On submission refuse any direction other than Outward and identify the bundle and required direction.

**Evidence** [stock_entry.py L3432–3442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3432-L3442) `StockEntry.validate_serial_batch_bundle_type`; [stock_entry.py L3446–3448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3446-L3448) `StockEntry.get_sle_for_source_warehouse`; [stock_entry.py L3466–3481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3466-L3481) `StockEntry.get_sle_for_source_warehouse`

**Tests cited** `TestStockEntry.test_serial_batch_bundle_type_of_transaction`

---

<a id="e-stk-entry-138"></a>

### E-STK-ENTRY-138 · Remaining transit tracking

`defaulting` · trigger `called-by:make_stock_in_entry` · applies to Stock Entry · confidence high

When an end-of-transit receipt is built from an outgoing entry, the outgoing rows that have a bundle are indexed. For those rows, the serial numbers, and for entries without a serial the absolute quantities per batch, held by the bundles of submitted rows that reference them through `ste_detail` are collected per outgoing row. Each new row that references such an outgoing row gets a draft Outward copy of its bundle at the new row's source warehouse with those serials and quantities removed ([E-STK-ENTRY-398](/kb/rules/e-stk-entry-4/#e-stk-entry-398)). The row's serial field is cleared and direct serial and batch entry is switched off; other rows are left unchanged.

**Conditions**

- The builder calls this only when Stock Settings `use_serial_batch_fields` is off.
- The outgoing entry (`outgoing_stock_entry`) has at least one row with a bundle.

**Settings**

- Stock Settings `use_serial_batch_fields`: when on, no bundle copy is made for the receipt.

**Edge cases**

- The batch field of the row is not cleared.

**Evidence** [stock_entry.py L3483–3512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3483-L3512) `StockEntry.make_serial_and_batch_bundle_for_transfer`; [stock_entry.py L3514–3534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3514-L3534) `StockEntry.get_serial_batch_received_from_transit`; [stock_entry.py L6310–6316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6310-L6316) `make_stock_in_entry.set_missing_values`

**Tests cited** `TestStockEntry.test_second_end_transit_maps_only_the_serial_and_batch_still_in_transit`

---

<a id="e-stk-entry-139"></a>

### E-STK-ENTRY-139 · Target movement and bundles

`posting` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Create a positive stock movement at row valuation for every populated target. Mark for rate recalculation all two-sided rows and every finished row when a production finished row exists. For submitted Material Transfer, Send to Subcontractor and Material Transfer for Manufacture with bundles create an inward package at the destination under [E-STK-ENTRY-398](/kb/rules/e-stk-entry-4/#e-stk-entry-398). During cancellation replace a populated ledger bundle with the uncancelled inward match by voucher and detail even if the lookup is empty.

**Conditions**

- A target warehouse exists and bundle changes require the indicated status.

**Edge cases**

- Every replay of the submit path, by a valuation repost that recreates ledgers or by a landed cost voucher, creates the inward package again from the row's current bundle.
- Purposes outside the three listed post the row's own bundle on the target movement.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Target warehouse | Source or production input where applicable | Positive stock quantity at incoming unit valuation | Reverse quantity and use inward bundle lookup. |

**Evidence** [stock_entry.py L3536–3578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3536-L3578) `StockEntry.get_sle_for_target_warehouse`; [repost_item_valuation.py L570–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L570-L578) `RepostItemValuation.recreate_stock_ledger_entries`

**Tests cited** `TestStockEntry.test_material_receipt_gl_entry`, `TestStockEntry.test_material_transfer_gl_entry`, `TestStockEntry.test_manufacture_splits_cost_over_finished_good_rows`, `TestStockEntry.test_auto_picked_transfer_batches_keep_their_rates`, `TestStockEntry.test_repost_restores_flattened_transfer_batch_rates`

---

<a id="e-stk-entry-140"></a>

### E-STK-ENTRY-140 · Ledger persistence and inverse quantities

`posting` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence medium

For nonempty ledger batches check closing freezes and standard cost chronology, mark closings outdated and refresh future-entry cache. For cancellation validate and mark the original voucher cancelled, negate each quantity and fill missing applicable directional rates from the cancelled item and voucher detail while zeroing the other rate. Skip zero stock movements. Create ledger records and for stock items obtain or create the bin, read its reservation, revalue the current voucher and update bin quantity. Check future dimensions with the supplied deferral and invalidate the future cache.

**Conditions**

- The batch is nonempty and first ledger row determines cancellation.

**Edge cases**

- A movement for an item that is not a stock item still gets its ledger record, but no bin or valuation work follows and a message says the item was ignored.
- On a cancellation made by a landed cost voucher the current voucher is not revalued, but later quantities are still updated.

**Open questions**

- How does the separate stock ledger engine reconcile future negative balances across all dimensions and reservation states during a full historical replay?

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Positive movement warehouse | Negative movement warehouse | Signed stock units and effective movement rate | Negate quantities and recover missing directional rates. |

**Evidence** [stock_entry.py L3373–3402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3373-L3402) `StockEntry.update_stock_ledger`; [stock_ledger.py L275–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L275-L335) `make_sl_entries`; [stock_ledger.py L361–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L361-L387) `repost_current_voucher`

**Tests cited** `TestStockEntry.test_serial_cancel`, `TestStockEntry.test_future_negative_sle`, `TestStockEntry.test_future_negative_sle_batch`, `TestStockEntry.test_freeze_stocks`

---

<a id="e-stk-entry-141"></a>

### E-STK-ENTRY-141 · Accounting activation

`posting` · trigger `on_submit, called-by:Repost Accounting Ledger preview, called-by:Repost Item Valuation, called-by:ledger preview` · applies to Stock Entry · confidence high

On submitted entries request an inventory map for stock or packed items with perpetual accounting. Generate and post general entries if that condition, company provisional nonstock accounting or a fixed asset row applies. Build from uncancelled stock ledger records by voucher type and name grouped by detail. Cache general ledger debit-in-account-currency precision for posting calculations.

**Conditions**

- Document status is 1 and an accounting condition holds.

**Settings**

- Company `enable_provisional_accounting_for_non_stock_items` can activate accounting independently of perpetual inventory.
- Company `enable_perpetual_inventory` defaults to enabled.

**Edge cases**

- Voucher reposting and the accounting ledger preview rebuild the same map by calling `get_gl_entries` again.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Inventory for receipts | Inventory for issues | Stock ledger value changes in company currency | Reverse voucher postings under E-STK-ENTRY-148. |

**Evidence** [stock_entry.py L3580–3581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3580-L3581) `StockEntry.get_gl_entries`; [stock_entry.py L834–834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L834-L834) `StockEntry.on_submit`; [stock_controller.py L376–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L403) `StockController.make_gl_entries`; [stock_controller.py L1292–1322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1292-L1322) `StockController.get_stock_ledger_details`; [stock_controller.py L1234–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1234-L1238) `StockController.get_debit_field_precision`; [company.json L493–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L493-L499) `<module>`; [repost_accounting_ledger.py L164–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L164-L166) `RepostAccountingLedger.generate_preview_data`

**Tests cited** `TestStockEntry.test_periodic_accounting_entries`, `TestStockEntry.test_material_receipt_gl_entry`

---

<a id="e-stk-entry-142"></a>

### E-STK-ENTRY-142 · Inventory and difference pair

`posting` · trigger `on_submit` · applies to Stock Entry · confidence high

For each entry row and each uncancelled stock ledger record of that row, the inventory account is taken from the item (raw material code first) when item-wise inventory accounts are on, otherwise from the ledger record's warehouse as resolved in [E-STK-ENTRY-451](/kb/rules/e-stk-entry-4/#e-stk-entry-451). The inventory account is debited by the record's stock value difference rounded at the debit precision and the row's expense account is debited by the negated rounded value. Both carry the row cost center; the project is the ledger record's, else the row's, else the header's; the opening flag is the row's, else the header's, else No; remarks are the document's or a default stock text. The inherited map is merged and sign-normalised once (as in [E-STK-ENTRY-150](/kb/rules/e-stk-entry-2/#e-stk-entry-150)) before Stock Entry adds its own postings.

**Conditions**

- Accounting is active under [E-STK-ENTRY-141](/kb/rules/e-stk-entry-2/#e-stk-entry-141) and the detail has ledger movements.

**Settings**

- Company `enable_item_wise_inventory_account` selects item mapping.
- Company `enable_item_wise_inventory_account` defaults to off.

**Refused when**

- Missing item mapping stops posting and requests item, group or brand inventory defaults.
- For a company warehouse with no account reject and request warehouse or company inventory configuration.

**Edge cases**

- A negative stock value difference is carried as a negative debit and moved to the credit side afterwards.
- The rounding gain or loss pair of the shared routine applies only to internal transfers, which a Stock Entry never is.
- A `target_warehouse` value on the row would replace the expense account with that warehouse's inventory account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Inventory on increase, difference on decrease | Difference on increase, inventory on decrease | Rounded stock value difference in company currency | Swap both sides on cancellation. |

**Evidence** [stock_entry.py L3580–3581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3580-L3581) `StockEntry.get_gl_entries`; [stock_controller.py L314–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L314-L315) `StockController.use_item_inventory_account`; [stock_controller.py L327–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L368) `StockController.get_inventory_account_dict`; [stock_controller.py L1011–1083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1011-L1083) `StockController.get_gl_entries`; [stock_controller.py L1137–1151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1137-L1151) `StockController.get_gl_entries`; [company.json L1014–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1014-L1020) `<module>`; [stock_controller.py L1257–1267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1257-L1267) `StockController.get_voucher_details`; [accounts_controller.py L3440–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3440-L3450) `AccountsController.is_internal_transfer`

**Tests cited** `TestStockEntry.test_material_receipt_gl_entry`, `TestStockEntry.test_material_issue_gl_entry`, `TestStockEntry.test_material_transfer_gl_entry`, `TestStockEntry.test_gle_for_opening_stock_entry`

---

<a id="e-stk-entry-143"></a>

### E-STK-ENTRY-143 · Expenses added to stock

`posting` · trigger `on_submit` · applies to Stock Entry · confidence high

For each nonopening row with ledger data sum stock value differences and round once at debit precision. Skip zero or nonstock items, using the first ledger item if the row lacks a code. Apply [E-STK-ENTRY-402](/kb/rules/e-stk-entry-4/#e-stk-entry-402) for account selection. Post opposing signed debits with row or company cost center and row or header project.

**Conditions**

- The cached Accounts Settings `book_stock_expense_gl_entries` switch is on and accounting applies.

**Settings**

- Accounts Settings `book_stock_expense_gl_entries` enables this extra pair.
- Accounts Settings `book_stock_expense_gl_entries` defaults to off.

**Refused when**

- If either stock expense or contra account is missing request the relevant company or item default.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Expenses added to stock | Expenses added to stock contra | Signed net movement in company currency | Reverse the pair for cancellation. |

**Evidence** [stock_entry.py L264–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L264-L264) `<module>`; [stock_entry.py L3580–3581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3580-L3581) `StockEntry.get_gl_entries`; [stock_controller.py L1153–1159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1153-L1159) `StockController.book_stock_expense_enabled`; [stock_controller.py L1161–1181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1161-L1181) `StockController.append_expenses_added_to_stock_entries`; [stock_controller.py L1183–1232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1183-L1232) `StockController.append_expenses_added_to_stock_pair`; [accounts_settings.json L782–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L782-L788) `<module>`

---

<a id="e-stk-entry-144"></a>

### E-STK-ENTRY-144 · Additional charge reclassification

`posting` · trigger `on_submit` · applies to Stock Entry · confidence high

After inherited entries index [E-STK-ENTRY-112](/kb/rules/e-stk-entry-1/#e-stk-entry-112) shares by item, detail and account. For each populated allocation record round account and base shares separately at debit precision. Credit the charge account in account currency and company currency against the detail expense account. Offset on that expense account with positive base debit for Standard Cost or negative base credit otherwise. Use row cost center and header remarks or stock default.

**Conditions**

- A split record exists for this detail and account, including records containing zero amounts.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Row expense account | Additional expense account | Rounded base share with original-currency credit | Reverse both legs. |

**Evidence** [stock_entry.py L3580–3647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3580-L3647) `StockEntry.get_gl_entries`

**Tests cited** `TestStockEntry.test_repack_with_additional_costs`, `TestStockEntry.test_additional_cost_no_rounding_residual_on_stock_adjustment`, `TestStockEntry.test_additional_cost_gl_for_zero_valued_manufacture`, `TestStockEntry.test_additional_cost_gl_matches_valuation_split`

---

<a id="e-stk-entry-145"></a>

### E-STK-ENTRY-145 · Manufacturing standard variance

`posting` · trigger `on_submit` · applies to Stock Entry · confidence high

For Manufacture and Repack consider only finished target rows valued at Standard Cost. With a nonzero variance from [E-STK-ENTRY-147](/kb/rules/e-stk-entry-2/#e-stk-entry-147) resolve manufacturing variance account in item, group, brand then company order. Use header remarks or an item-specific manufacturing description and pass the inventory map for the offset reference.

**Conditions**

- An eligible standard finished row has nonzero variance.

**Settings**

- Company `default_manufacturing_variance_account` supplies the last fallback.

**Refused when**

- If no account resolves reject and request an item or company manufacturing variance account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Manufacturing variance | Detail expense | Signed computed excess over standard in company currency | Reverse the pair. |

**Evidence** [stock_entry.py L3649–3650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3649-L3650) `StockEntry.get_gl_entries`; [stock_entry.py L3656–3679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3656-L3679) `StockEntry.set_gl_entries_for_manufacturing_variance`; [stock_entry.py L3704–3709](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3704-L3709) `StockEntry.is_standard_cost_finished_good`; [item_standard_cost.py L405–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L405-L419) `get_manufacturing_variance_account`; [item_standard_cost.py L422–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L422-L433) `get_variance_account`

---

<a id="e-stk-entry-146"></a>

### E-STK-ENTRY-146 · Receipt standard variance

`posting` · trigger `on_submit` · applies to Stock Entry · confidence high

For Material Receipt take only Standard Cost target rows without source, finished flag, secondary type or valuation type. For nonzero [E-STK-ENTRY-147](/kb/rules/e-stk-entry-2/#e-stk-entry-147) variance select purchase price variance account by item, group, brand then company. Use header remarks or an item-specific purchase variance description and pass no inventory map.

**Conditions**

- A qualifying receipt row has nonzero variance.

**Settings**

- Company `default_purchase_price_variance_account` supplies the last fallback.

**Refused when**

- Reject unresolved variance accounts and request item or company purchase variance setup.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Purchase price variance | Detail expense | Signed excess over standard in company currency | Reverse the pair. |

**Evidence** [stock_entry.py L3651–3652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3651-L3652) `StockEntry.get_gl_entries`; [stock_entry.py L3681–3702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3681-L3702) `StockEntry.set_gl_entries_for_receipt_variance`; [stock_entry.py L3711–3719](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3711-L3719) `StockEntry.is_standard_cost_receipt`; [item_standard_cost.py L388–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L388-L402) `get_purchase_price_variance_account`; [item_standard_cost.py L422–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L422-L433) `get_variance_account`

---

<a id="e-stk-entry-147"></a>

### E-STK-ENTRY-147 · Variance amount and dimensions

`posting` · trigger `on_submit` · applies to Stock Entry · confidence high

The variance is the row's full `amount` minus the stock value the ledger booked for that row (the sum of the value differences of its records with positive quantity, zero if none), rounded at the debit precision. A nonzero variance is posted as a debit of that signed amount on the variance account against the expense account, and as a debit of the negated amount on the row's expense account, shown against the target warehouse's inventory account when a non-empty inventory map is passed and otherwise against the variance account. Both lines use the row cost center, else the company cost center, and the row project, else the header project.

**Conditions**

- A Standard Cost variance path qualifies and only nonzero differences are posted.

**Formula**

Variance = rounded difference between full row amount and incoming standard value.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Variance for positive differences | Expense for positive differences | Signed difference in company currency, opposite direction for negative differences | Swap debit and credit on reversal. |

**Evidence** [stock_entry.py L3721–3730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3721-L3730) `StockEntry.get_standard_cost_variance`; [stock_entry.py L3732–3771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3732-L3771) `StockEntry.append_standard_cost_variance_pair`

---

<a id="e-stk-entry-148"></a>

### E-STK-ENTRY-148 · General ledger cancellation

`posting` · trigger `on_cancel` · applies to Stock Entry · confidence high

Outside repost cancel the exchange gain or loss journal. When voucher ledger records exist lock uncancelled ones by voucher type and name. Invoke payment ledger cancellation and check accounting period, freeze and period closing restrictions. Mutable accounting marks originals cancelled by name or voucher fallback and flags inverse records cancelled. Immutable accounting keeps original records active and books active inverses on cancellation date. Copy to new names with cancellation remarks, swapping debit and credit in company, account and transaction currencies and skipping records zero in both company and account currency.

**Conditions**

- The voucher is cancelled and matching accounting rows exist.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Original credit account | Original debit account | Original amounts in each currency | This is the reversal itself. |

**Evidence** [stock_entry.py L879–879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L879-L879) `StockEntry.on_cancel`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `StockController.make_gl_entries_on_cancel`; [stock_controller.py L376–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L378) `StockController.make_gl_entries`; [general_ledger.py L728–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L775) `make_reverse_gl_entries`; [general_ledger.py L803–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L803-L846) `make_reverse_gl_entries`

**Tests cited** `TestStockEntry.test_material_receipt_gl_entry`, `TestStockEntry.test_material_issue_gl_entry`, `TestStockEntry.test_material_transfer_gl_entry`

---

<a id="e-stk-entry-149"></a>

### E-STK-ENTRY-149 · Landed voucher reclassification

`posting` · trigger `on_submit` · applies to Stock Entry · confidence high

Landed charges are read only when the entry has a landed cost amount and a submitted landed cost voucher lists it. Per matching voucher row and charge line, grouped by item, entry row, expense account and dimensions, the share is the charge amount and base amount times the row's distribution basis divided by the basis total of all voucher rows; with a basis total not above zero the row's applicable charges are used instead (divided by the exchange rate, default 1, for the original amount). For each entry row without a source warehouse and each share that has a nonzero amount or base amount, the charge's expense account is credited against the target inventory account, with the share's cost center and project falling back to the row's, plus any other dimension values of the share. The row's expense account then receives a negative credit of the same value against the same inventory account, with the row's cost center and project.

**Conditions**

- Landed allocations exist and the detail has no source.

**Edge cases**

- The shares are not rounded here.
- The basis is the voucher's chosen distribution field, or the applicable charges when charges are distributed manually.
- Each leg carries its own account currency; the original amount is stored as account-currency credit on the first and account-currency debit on the second.

**Formula**

Company credit = base amount if truthy or expense currency differs from company currency, otherwise original amount.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Row expense via negative credit | Landed expense | Company credit and original account amount | Reverse both postings. |

**Evidence** [stock_entry.py L3773–3832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3773-L3832) `StockEntry.set_gl_entries_for_landed_cost_voucher`; [stock_controller.py L1635–1704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1635-L1704) `StockController.get_item_account_wise_lcv_entries`; [landed_cost_voucher.py L773–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L773-L778) `get_custom_dimension_overrides`

**Tests cited** `TestStockEntry.test_repack_output_keeps_its_landed_cost`

---

<a id="e-stk-entry-150"></a>

### E-STK-ENTRY-150 · Final map processing

`posting` · trigger `on_submit` · applies to Stock Entry · confidence high

After the landed cost and the manufacturing or receipt variance lines are added, the whole map is processed again; an empty map stays empty. Lines whose cost center has a submitted Cost Center Allocation (latest `valid_from` not after the posting date, then latest creation) are split by its percentages, rounding the running total so the parts add up, and unless this is a valuation repost the budget of the main cost center is checked first. Lines with the same account, cost center, party, voucher detail, project and other merge keys or dimensions are summed, and lines with both debit and credit rounding to zero are dropped. Finally a negative debit moves to the credit side and a negative credit to the debit side; when both are negative and equal, both are made positive.

**Conditions**

- The accounting map has been built.

**Refused when**

- The budget check can refuse the posting for a cost center that has an allocation, except during a valuation repost.

**Edge cases**

- A line on the company round-off account is not split; it takes the first allocated cost center.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Net debit roles after sign normalization | Net credit roles after sign normalization | Merged general amounts | Reverse posted results under E-STK-ENTRY-148. |

**Evidence** [stock_entry.py L3647–3654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3647-L3654) `StockEntry.get_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L220–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L220-L243) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L285–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L285-L306) `get_cost_center_allocation_data`; [general_ledger.py L268–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L268-L278) `split_gl_entry_by_cost_center_allocation`; [general_ledger.py L324–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L324-L364) `merge_similar_entries`; [general_ledger.py L367–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L367-L384) `get_merge_properties`; [general_ledger.py L408–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L408-L424) `toggle_debit_credit_if_negative`

**Tests cited** `TestStockEntry.test_additional_cost_no_rounding_residual_on_stock_adjustment`, `TestStockEntry.test_additional_cost_gl_matches_valuation_split`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-151"></a>

### E-STK-ENTRY-151 · Standard outgoing lookup

`defaulting` · trigger `called-by:set_rate_for_outgoing_items` · applies to Stock Entry · confidence high

For Standard Cost pricing choose one submitted Item Standard Cost matching item and company with effective date no later than posting date, defaulting to today. Order by descending effective date then descending creation. Return its numeric standard rate, or a missing result for fallback.

**Conditions**

- The source pricing branch selects Standard Cost.

**Evidence** [stock_entry.py L2468–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2468-L2471) `StockEntry.set_rate_for_outgoing_items`; [utils.py L449–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L449-L452) `_get_incoming_rate`; [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`

---

<a id="e-stk-entry-152"></a>

### E-STK-ENTRY-152 · Work order mutation gate

`validation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Reload the work order after card handling. Check submitted state first, then Stopped, then Closed, with later failures taking message precedence. Closed blocks only status 1 Manufacture, manufacturing consumption and nonreturn manufacturing transfer. Other cancellations are still subject to the earlier checks.

**Conditions**

- The entry has a work order.

**Refused when**

- Refuse a work order whose numeric document status differs from one and request its submission.
- Refuse a Stopped work order and explain that it cannot receive transactions.
- Refuse the qualifying new entries against a Closed work order and identify the closed order.

**Evidence** [stock_entry.py L3834–3841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3834-L3841) `StockEntry.is_new_entry_against_closed_work_order`; [stock_entry.py L3843–3856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3843-L3856) `StockEntry.update_work_order`; [stock_entry.py L3844–3856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3844-L3856) `StockEntry.update_work_order._validate_work_order`; [stock_entry.py L3868–3870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3868-L3870) `StockEntry.update_work_order`

---

<a id="e-stk-entry-153"></a>

### E-STK-ENTRY-153 · Card transfer balances

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Before work order checks sum completed quantity on submitted Material Transfer for Manufacture by card, counting returns negatively. Persist zero for missing totals, refresh status and propagate transfer to the order unless semi-finished tracking applies. Repeat the signed aggregation on converted quantities by referenced card child, write each linked child’s transferred quantity and refresh status.

**Conditions**

- A job card is linked and purpose differs from Manufacture.

**Steps**

1. For an order that is not tracking semi-finished goods, transfers material against Job Card and does not skip transfer, set the order's transferred quantity to the smallest, over its operations, of (completed quantity + process loss + upstream process loss) × order quantity / operation quantity rounded at the card's completed quantity precision, or to 0 if any operation gives zero.

**Settings**

- Manufacturing Settings `job_card_excess_transfer` bypasses child requirement limits.
- Manufacturing Settings `job_card_excess_transfer` defaults to off.

**Refused when**

- Reject a card total below zero at 6 places as already returned.
- Reject a child total below zero at 6 places as already returned.
- With excess disabled reject a child total greater than its requirement and identify row, item, card and cap.

**Edge cases**

- The required-quantity comparison for a child row is not rounded.
- The card status is recomputed by its own status rules after each of the two writes.

**Evidence** [stock_entry.py L3858–3862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3858-L3862) `StockEntry.update_work_order`; [job_card.py L1592–1629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1592-L1629) `JobCard.set_transferred_qty`; [job_card.py L1517–1582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1517-L1582) `JobCard.set_transferred_qty_in_job_card_item`; [manufacturing_settings.json L184–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L184-L190) `<module>`; [job_card.py L1728–1749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1728-L1749) `JobCard.set_transferred_qty_in_work_order`

---

<a id="e-stk-entry-154"></a>

### E-STK-ENTRY-154 · Card production balances

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

For linked Manufacture sum submitted Manufacture stock quantities by referenced card detail and write consumed quantities defaulting to zero, skipping unlinked rows. Sum submitted finished stock quantities for the card, or submitted Subcontracting Receipt Item quantities for a subcontracted card. Persist manufactured quantity defaulting to zero, refresh semi-finished details and card status then propagate to the order.

**Conditions**

- A job card is linked on Manufacture.

**Steps**

1. For a card with an operation, set that order operation's completed quantity from the submitted non-corrective cards; if the card's finished good is the order's product, also write the order's produced quantity, validate it against the production plan row, update the sales order quantities and the order status.
2. Then, unless the card is corrective and Manufacturing Settings `add_corrective_operation_cost_in_finished_good_valuation` is off, push the summed card figures to the order: a corrective card updates the order's corrective operation cost; a card with an operation updates the operation's completed, loss and pending quantities and times, operation status, operating cost, actual dates and order status.

**Settings**

- Manufacturing Settings `add_corrective_operation_cost_in_finished_good_valuation` decides whether a corrective card changes the order.

**Refused when**

- The production plan check can refuse the produced quantity written for a semi-finished card (see [E-STK-ENTRY-362](/kb/rules/e-stk-entry-4/#e-stk-entry-362)).

**Evidence** [stock_entry.py L3863–3866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3863-L3866) `StockEntry.update_work_order`; [stock_entry.py L3858–3859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3858-L3859) `StockEntry.update_work_order`; [job_card.py L1487–1515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1487-L1515) `JobCard.set_consumed_qty_in_job_card_item`; [job_card.py L325–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L325-L350) `JobCard.set_manufactured_qty`; [job_card.py L1362–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1362-L1380) `JobCard.update_semi_finished_good_details`; [job_card.py L1333–1359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1333-L1359) `JobCard.update_work_order`; [job_card.py L1437–1456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1437-L1456) `JobCard.update_work_order_data`

---

<a id="e-stk-entry-155"></a>

### E-STK-ENTRY-155 · Order update sequence

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

After order validation lock its linked production plan row. With truthy completion add additional items at submitted status or remove them otherwise, then recalculate order quantities. Always refresh status. See [E-STK-ENTRY-360](/kb/rules/e-stk-entry-3/#e-stk-entry-360) through [E-STK-ENTRY-364](/kb/rules/e-stk-entry-4/#e-stk-entry-364) for the order mutations. Refresh planned quantity only for Manufacture with completion and set actual dates when the order lacks operations.

**Conditions**

- A work order exists and [E-STK-ENTRY-152](/kb/rules/e-stk-entry-2/#e-stk-entry-152) passes.

**Steps**

1. Planned quantity refresh, skipped for semi-finished tracking: recompute the bin's planned quantity for the product in the finished goods warehouse and, if the order came from a Material Request, that request item's requested quantity.
2. Actual dates for an order without operations: start is the earliest and, only when the order is Completed, end is the latest posting instant of its submitted manufacturing transfers and Manufacture entries; lead time is the difference in hours times 60, else 0.

**Refused when**

- With a production plan, an order that references both a plan item row and a sub-assembly row is refused.
- With a production plan, an order that references no existing row of that plan is refused.

**Porting notes**

- These are order controller operations within the voucher transaction.

**Evidence** [stock_entry.py L3868–3886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3868-L3886) `StockEntry.update_work_order`; [work_order_quantities.py L65–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L65-L93) `ProductionPlanWorkOrderQuantities.lock_plan_row`; [work_order.py L1699–1710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1699-L1710) `WorkOrder.update_planned_qty`; [work_order.py L2068–2085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2068-L2085) `WorkOrder.set_actual_dates`

**Tests cited** `TestStockEntry.test_work_order`, `TestStockEntry.test_work_order_manufacture_with_material_consumption`

---

<a id="e-stk-entry-156"></a>

### E-STK-ENTRY-156 · Order recovered quantity

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Add completion to disassembled quantity on a submitted order. On cancel action subtract it regardless of order status and clamp to zero. Round each change at order disassembled quantity precision and persist.

**Conditions**

- Disassemble has work order and truthy completion.

**Refused when**

- Refuse a noncancellation balance above production and explain the production limit.

**Evidence** [stock_entry.py L3888–3893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3888-L3893) `StockEntry.update_disassembled_order`; [work_order.py L1171–1182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1171-L1182) `WorkOrder.update_disassembled_qty`

---

<a id="e-stk-entry-157"></a>

### E-STK-ENTRY-157 · Work in progress and output reservations

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

For linked manufacturing transfer or Manufacture whose cached order reserves stock, load that order. Skip Manufacture unless a sales order, job card, production plan subassembly item or inward order exists. Otherwise ask the order to reserve work in progress and finished goods for this entry on submission and cancel those reservations on reversal under [E-STK-ENTRY-365](/kb/rules/e-stk-entry-4/#e-stk-entry-365) through [E-STK-ENTRY-368](/kb/rules/e-stk-entry-4/#e-stk-entry-368).

**Conditions**

- Order `reserve_stock` is on, purpose qualifies and the Manufacture exclusion does not apply.

**Edge cases**

- On submission the reservations are made after the stock ledger is posted; on cancellation they are cancelled before the work order is updated and before the ledger is reversed.

**Evidence** [stock_entry.py L3895–3901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3895-L3901) `StockEntry.make_stock_reserve_for_wip_and_fg`; [stock_entry.py L3903–3909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3903-L3909) `StockEntry.skips_finished_good_reservation`; [stock_entry.py L4022–4028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4022-L4028) `StockEntry.cancel_stock_reserve_for_wip_and_fg`; [stock_entry.py L4030–4038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4030-L4038) `StockEntry.is_stock_reserve_for_work_order`; [stock_entry.py L823–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L823-L827) `StockEntry.on_submit`; [stock_entry.py L860–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L860-L869) `StockEntry.on_cancel`

---

<a id="e-stk-entry-158"></a>

### E-STK-ENTRY-158 · Group subcontract reserves

`state` · trigger `on_submit` · applies to Stock Entry · confidence high

For a reserving Send to Subcontractor, or Material Transfer return linked to a reserving subcontracting order, group rows with `sco_rm_detail` by that link and target. Sum stock quantities, collect all bundle references and retain the first detail as origin. Apply [E-STK-ENTRY-159](/kb/rules/e-stk-entry-2/#e-stk-entry-159) on returns. Request raw material reservations separately per destination with entry name, skipping an empty result because an empty request would select all supplied items.

**Conditions**

- The subcontract order reserves stock and purpose is dispatch or component return.

**Steps**

1. For each target warehouse, the order keeps only the supplied rows named in the request, takes warehouse and quantity from the request, records the Stock Entry, origin row and bundles as the source, and creates the reservation entries.

**Settings**

- Subcontracting Order `reserve_stock` controls both paths.

**Edge cases**

- A dispatch against a Purchase Order has no subcontracting order, so nothing is reserved.
- The order in which warehouses are processed is not defined.

**Evidence** [stock_entry.py L3912–3919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3912-L3919) `StockEntry.is_reserved_components_return`; [stock_entry.py L3921–3940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3921-L3940) `StockEntry.reserve_stock_for_subcontracting`; [stock_entry.py L3942–3964](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3942-L3964) `StockEntry.get_subcontracting_reservation_items`; [subcontracting_order.py L526–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L526-L591) `SubcontractingOrder.make_raw_material_reservations`

---

<a id="e-stk-entry-159"></a>

### E-STK-ENTRY-159 · Reserve only uncovered returns

`calculation` · trigger `on_submit` · applies to Stock Entry · confidence high

For grouped return items fetch supplied requirements by name. Across all warehouses total submitted reserved less transferred and delivered balances per voucher detail, retaining consumed amounts. Subtract held totals defaulting to zero from requirements. In group order cap returned quantities by remaining need, clamp at zero, round at reservation quantity precision and decrement that need. Keep only positive requests.

**Conditions**

- A reserving subcontract component return has grouped items.

**Edge cases**

- Only the quantity is capped; the collected bundles are passed on unchanged.
- Stock already consumed under a reservation still counts as held.

**Formula**

Reserved return = round(maximum of zero and minimum of returned and uncovered requirement).

**Evidence** [stock_entry.py L3966–3991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3966-L3991) `StockEntry.get_returned_components_to_reserve`; [stock_reservation_entry.py L1182–1192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1182-L1192) `get_sre_held_qty_for_voucher_detail_nos`

---

<a id="e-stk-entry-160"></a>

### E-STK-ENTRY-160 · Protect onward transfers

`validation` · trigger `before_cancel` · applies to Stock Entry · confidence high

For Send to Subcontractor or a Material Transfer return on a reserving subcontract order, look for any submitted reservation originating from this Stock Entry with transferred quantity strictly positive. Other purposes bypass the check.

**Conditions**

- Dispatch or qualifying component return is being cancelled.

**Refused when**

- If any such reservation exists refuse and direct cancellation of the later movement first.

**Evidence** [stock_entry.py L3993–4010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3993-L4010) `StockEntry.validate_reserved_stock_not_moved_on`; [stock_entry.py L3912–3919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3912-L3919) `StockEntry.is_reserved_components_return`

---

<a id="e-stk-entry-161"></a>

### E-STK-ENTRY-161 · Release subcontract reservations

`state` · trigger `on_cancel` · applies to Stock Entry · confidence high

When a Send to Subcontractor entry, or a component return of a reserving subcontracting order, is cancelled, the submitted reservations that originate from this Stock Entry and whose delivered quantity is less than the reserved quantity are cancelled in creation order, without a notification. Fully delivered reservations stay. Other entries release nothing.

**Conditions**

- Send to Subcontractor or a return qualifying under [E-STK-ENTRY-160](/kb/rules/e-stk-entry-2/#e-stk-entry-160) is cancelled.

**Evidence** [stock_entry.py L4012–4020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4012-L4020) `StockEntry.cancel_stock_reservation_entries_for_subcontracting`; [stock_entry.py L3912–3919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3912-L3919) `StockEntry.is_reserved_components_return`; [stock_reservation_entry.py L2253–2280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2253-L2280) `cancel_stock_reservation_entries`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-162"></a>

### E-STK-ENTRY-162 · Reservation preview

`state` · trigger `before_sl_preview,before_gl_preview` · applies to Stock Entry · confidence high

Before either ledger preview temporarily write submitted status without changing modification time and refresh required items on the linked order. Skip unless cached order reservation is on for manufacturing transfer or Manufacture.

**Conditions**

- The preview is for an order reserving stock and one of the two supported purposes.

**Steps**

1. The order refresh recomputes returned and consumed quantities, transferred quantities and reservation usage (this entry now counts as submitted), the bins' quantity reserved for production and the inward order's allocated quantities.

**Refused when**

- The refresh refuses when a requirement's consumed quantity would exceed its reserved quantity.

**Edge cases**

- The preview requests require read permission on the document and on the ledger shown, and the transaction is rolled back afterwards.

**Porting notes**

- The preview relies on rollback of this status write and reservation changes.

**Evidence** [stock_entry.py L4040–4041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4040-L4041) `StockEntry.before_sl_preview`; [stock_entry.py L4043–4044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4043-L4044) `StockEntry.before_gl_preview`; [stock_entry.py L4046–4052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4046-L4052) `StockEntry.release_work_order_reservation_for_preview`; [stock_entry.py L4030–4038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4030-L4038) `StockEntry.is_stock_reserve_for_work_order`; [work_order.py L2162–2177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2162-L2177) `WorkOrder.update_required_items`; [work_order.py L2759–2767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2759-L2767) `WorkOrder.validate_reserved_qty`; [stock_controller.py L2916–2922](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2916-L2922) `show_stock_ledger_preview`

---

<a id="e-stk-entry-163"></a>

### E-STK-ENTRY-163 · Indirect work order reservations

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Collect distinct populated job cards from all linked subcontract order and purchase order items by parent. Read their work orders and request subcontract transfer reservation release once per distinct populated order with cached `reserve_stock` enabled. Do this before stock posting and recompute after cancellation to restore released quantities. No cards means no action.

**Conditions**

- Purpose is Send to Subcontractor and an owning work order reserves stock.

**Evidence** [stock_entry.py L4054–4063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4054-L4063) `StockEntry.update_wo_reservation_for_subcontracting`; [stock_entry.py L4065–4098](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4065-L4098) `StockEntry.get_reserved_work_orders_for_subcontracting`; [stock_entry.py L820–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L820-L823) `StockEntry.on_submit`; [stock_entry.py L884–887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L884-L887) `StockEntry.on_cancel`

---

<a id="e-stk-entry-164"></a>

### E-STK-ENTRY-164 · Active item selection

`validation` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.StockEntry.get_item_details` · applies to Stock Entry · confidence high

Left join Item to defaults for the document company by item name. Require the requested code, disabled equal to zero and end of life null, strictly before January 1 of 1900 or strictly after today. Use the first result without explicit ordering and obtain group and brand defaults.

**Conditions**

- The caller requests details by item code.

**Refused when**

- If no result survives report that the item is inactive or expired.

**Edge cases**

- This method makes no permission check for the item lookup itself; its permission checks come only through the warehouse lookup, which runs when a warehouse is supplied.

**Evidence** [stock_entry.py L4101–4142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4101-L4142) `StockEntry.get_item_details`; [stock_entry.py L4200–4201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4200-L4201) `StockEntry.get_item_details`

**Tests cited** `TestStockEntry.test_stock_entry_item_details`

---

<a id="e-stk-entry-165"></a>

### E-STK-ENTRY-165 · Item response and substitution

`defaulting` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.StockEntry.get_item_details` · applies to Stock Entry · confidence high

Return stock unit for both units, factor one, input quantity for both quantities, zero actual and basic rate, item name, description, image, serial and batch flags and sample quantity. Expose item alternative permission directly for Send to Subcontractor or its integer conjunction with order permission for linked Manufacture, manufacturing transfer and consumption. Only update mode with supplied unit overlays unit details. The unit overlay changes only the conversion factor and the stock quantity, computed as the quantity times the factor without rounding; the returned entered unit stays the stock unit. A falsy factor instead shows a message and blanks the unit.

**Conditions**

- An eligible item was found and `for_update` defaults false.

**Evidence** [stock_entry.py L4144–4177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4144-L4177) `StockEntry.get_item_details`; [stock_entry.py L170–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L170-L174) `<module>`; [stock_entry.py L6713–6726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6713-L6726) `get_uom_details`

**Tests cited** `TestStockEntry.test_stock_entry_item_details`

---

<a id="e-stk-entry-166"></a>

### E-STK-ENTRY-166 · Row account and center precedence

`defaulting` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.StockEntry.get_item_details` · applies to Stock Entry · confidence high

Start expense at item then group including Material Issue, replacing it for Subcontracting Delivery or Return with company default expense. Fall back to company stock adjustment. For center prefer project, then if all three default objects are present try item, group and brand selling centers for a customer or buying centers otherwise. Without all three and with item and company, fetch in the same order and return the first available center preferring customer selling or supplier buying, then selling before buying. Otherwise try context center, discard foreign-company center and use company center for missing result.

**Conditions**

- The active item lookup succeeded.

**Settings**

- Company `default_expense_account`, `stock_adjustment_account` and `cost_center` supply purpose-dependent defaults.

**Edge cases**

- A center returned from the fetched item, group or brand defaults is returned at once, so it is not checked against the company that owns the cost center.
- The brand defaults are consulted for the center only; the expense account never comes from the brand.

**Evidence** [stock_entry.py L4151–4163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4151-L4163) `StockEntry.get_item_details`; [stock_entry.py L4178–4195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4178-L4195) `StockEntry.get_item_details`; [get_item_details.py L1239–1285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1239-L1285) `get_default_cost_center`

---

<a id="e-stk-entry-167"></a>

### E-STK-ENTRY-167 · Warehouse and unique links

`defaulting` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.StockEntry.get_item_details` · applies to Stock Entry · confidence high

Write entry posting date and time into the arguments and overlay warehouse results only for a supplied warehouse. On Send to Subcontractor with configured order and code fetch supplied rows by parent and raw code, returning the main item only for exactly one row. Likewise return a barcode only for one Item Barcode record with this parent.

**Conditions**

- Eligible item details are being assembled. Neither multiple nor absent matches supply an automatic choice.

**Evidence** [stock_entry.py L4197–4224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4197-L4224) `StockEntry.get_item_details`; [get_item_details.py L889–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L889-L912) `get_barcode_data`

**Tests cited** `TestStockEntry.test_barcode_item_stock_entry`

---

<a id="e-stk-entry-168"></a>

### E-STK-ENTRY-168 · Direct stock-in population

`integration` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.StockEntry.set_items_for_stock_in` · applies to Stock Entry · confidence high

Clear items unconditionally. For Material Transfer with outgoing entry require permission and load it. Copy every original row’s full entered quantity, item, units and conversion, using original destination as source and retaining parent and detail references. No partial deduction is made here. The copied rows receive no destination warehouse and no stock quantity here, and the table stays empty when the purpose or outgoing link does not qualify.

**Conditions**

- An outgoing entry exists and purpose is Material Transfer for repopulation.

**Refused when**

- Deny access to an unauthorized outgoing entry.
- Reject an outgoing percentage exactly 100 as already received.

**Evidence** [stock_entry.py L4227–4250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4227-L4250) `StockEntry.set_items_for_stock_in`

---

<a id="e-stk-entry-169"></a>

### E-STK-ENTRY-169 · Disassembly source priority

`permission` · trigger `called-by:get_items` · applies to Stock Entry · confidence high

Prefer an explicit source. If absent with an order, fetch all submitted Manufacture entries for that order and require permission on every result before assigning a unique result as source. Use order aggregation if still unlinked, otherwise fall back to the bill when neither exists.

**Conditions**

- Item generation entered Disassemble mode.

**Refused when**

- Deny generation if any queried manufacture entry is unreadable.

**Evidence** [stock_entry.py L4252–4283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4252-L4283) `StockEntry.get_items_for_disassembly`

**Tests cited** `TestStockEntry.test_disassemble_get_items_checks_manufacture_entry_permission`, `TestStockEntry.test_disassemble_get_items_checks_every_manufacture_entry`

---

<a id="e-stk-entry-170"></a>

### E-STK-ENTRY-170 · Recovery basis constraints

`validation` · trigger `called-by:get_items_for_disassembly` · applies to Stock Entry · confidence high

Use [E-STK-ENTRY-067](/kb/rules/e-stk-entry-1/#e-stk-entry-067) as the denominator and append source-derived rows on success. The specific entry path tests truthiness only, while order aggregation requires strictly positive quantities.

**Conditions**

- Disassembly is generated from an entry or order.

**Refused when**

- Refuse a zero source output and identify the entry.
- Refuse order production at or below zero and identify the order.
- On the order route refuse requested disassembly at or below zero and request positive quantity.

**Evidence** [stock_entry.py L4285–4292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4285-L4292) `StockEntry._add_items_for_disassembly_from_stock_entry`; [stock_entry.py L4294–4302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4294-L4302) `StockEntry._add_items_for_disassembly_from_work_order`

---

<a id="e-stk-entry-171"></a>

### E-STK-ENTRY-171 · Reverse original production directions

`defaulting` · trigger `called-by:_add_items_for_disassembly_from_stock_entry,_add_items_for_disassembly_from_work_order` · applies to Stock Entry · confidence high

For each finished source row use the full requested completion as entered quantity and issue from header source or original target. For others divide [E-STK-ENTRY-069](/kb/rules/e-stk-entry-1/#e-stk-entry-069) by original factor and round at entered precision. Return original inputs to header destination or original source, and issue original secondary outputs from original target. Skip zero quantities. Copy item identity, description, units, factor, basic rate, finished and secondary classifications and bill links, enabling direct mode on original batch or serial presence but deferring selections. Whenever the entry has a source entry, whether chosen by the user or assigned automatically because the order has exactly one submitted Manufacture entry, every row gets both the entry and detail references.

**Conditions**

- A valid specific or averaged disassembly source exists.

**Porting notes**

- Rows are appended directly to the table, so this step sets no expense account, cost center or stock quantity on them.

**Evidence** [stock_entry.py L4304–4356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4304-L4356) `StockEntry._append_disassembly_row_from_source`; [stock_entry.py L4261–4278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4261-L4278) `StockEntry.get_items_for_disassembly`

**Tests cited** `TestStockEntry.test_disassemble_entry_without_wo`, `TestStockEntry.test_disassembly_picks_finished_serial_nos_from_its_source_warehouse`

---

<a id="e-stk-entry-172"></a>

### E-STK-ENTRY-172 · Independent bill recovery

`defaulting` · trigger `called-by:get_items_for_disassembly` · applies to Stock Entry · confidence high

Expand raw inputs for completion and make them nonfinished receipts into the header target with blank source. Reverse secondary rows into nonfinished issues with a blank destination and the header bill link, taking them from the header source. Finally load the bill finished good as an issue.

**Conditions**

- Disassembly generation has neither a source nor order in its ordinary route.

**Refused when**

- When bill or completed quantity is falsy refuse and require both.

**Edge cases**

- The builder also has a preference for the order scrap warehouse, then the header source, then the order finished warehouse, but this route is entered only when no work order is linked, so that preference cannot take effect.

**Evidence** [stock_entry.py L4358–4390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4358-L4390) `StockEntry._add_items_for_disassembly_from_bom`; [stock_entry.py L4280–4283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4280-L4283) `StockEntry.get_items_for_disassembly`

**Tests cited** `TestStockEntry.test_bom_disassembly_values_components_per_stock_uom`

---

<a id="e-stk-entry-173"></a>

### E-STK-ENTRY-173 · Original production row query

`calculation` · trigger `called-by:validate_materials_against_source,_append_disassembly_row_from_source,_set_serial_batch_for_disassembly_from_stock_entry` · applies to Stock Entry · confidence medium

Join submitted entries to details. For an explicit source select that entry by name without purpose restriction, preserving names, quantities, rates and common identity, unit, tracking, classification, warehouse and bill fields. Otherwise restrict to Manufacture and order, group only by item, sum both quantities and weight basic rate by stock quantity. Both paths order by detail index.

**Conditions**

- An original production dataset is needed.

**Edge cases**

- The order-wide grouping is by item alone, so one item that is both a finished output and a component or secondary row is merged into a single row.

**Porting notes**

- Grouped metadata and ordering rely on database treatment of nonaggregated columns.

**Open questions**

- When several production details of one item disagree on units or warehouses, which representative nonaggregated values will the target database return for the order-wide grouping?

**Formula**

Average basic rate = sum of rate × stock quantity / summed stock quantity, null for zero denominator.

**Evidence** [stock_entry.py L4392–4437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4392-L4437) `StockEntry.get_items_from_manufacture_stock_entry`

---

<a id="e-stk-entry-174"></a>

### E-STK-ENTRY-174 · Generation gates

`integration` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.StockEntry.get_items` · applies to Stock Entry · confidence high

Leave items untouched for pick lists. Otherwise reject card-based Manufacture before checking source permissions. Clear rows, apply work order validation, and return immediately to disassembly generation for that purpose. For other entries require posting fields, load order details and check the resulting bill again.

**Conditions**

- The user requests generated items and no pick list is present.

**Refused when**

- For card Manufacture require output recording through that card.
- For nondisassembly reject absent posting date or time and request both.
- Deny generation when permission for the resolved bill is missing.

**Evidence** [stock_entry.py L4440–4463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4440-L4463) `StockEntry.get_items`

**Tests cited** `TestStockEntry.test_get_items_checks_work_order_and_bom_permission`, `TestStockEntry.test_get_items_checks_bom_of_work_order`

---

<a id="e-stk-entry-175"></a>

### E-STK-ENTRY-175 · Choose material source

`integration` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.StockEntry.get_items` · applies to Stock Entry · confidence high

With a bill process Material Issue, Material Transfer, Manufacture, Repack, Send to Subcontractor and manufacturing transfer or consumption. Linked manufacturing transfer uses pending requirements and overwrites their targets with order work in progress if header destination and production context exist. Manufacture using existing separate consumption costs adds no raw rows. Otherwise linked Manufacture or consumption uses transferred materials for transfer-based backflush without skip transfer, or unconsumed requirements for BOM backflush with `material_consumption` equal to 1. Remaining cases use [E-STK-ENTRY-176](/kb/rules/e-stk-entry-2/#e-stk-entry-176).

**Conditions**

- A bill exists and purpose is in the listed set.

**Settings**

- Manufacturing Settings `backflush_raw_materials_based_on` supplies the initial basis, subject to bill override.
- Manufacturing Settings `backflush_raw_materials_based_on` defaults to BOM.
- Manufacturing Settings `material_consumption` defaults to off.

**Evidence** [stock_entry.py L4464–4510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4464-L4510) `StockEntry.get_items`; [manufacturing_settings.json L107–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L107-L113) `<module>`; [manufacturing_settings.json L115–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L115-L121) `<module>`

**Tests cited** `TestStockEntry.test_work_order_manufacture_with_material_consumption`

---

<a id="e-stk-entry-176"></a>

### E-STK-ENTRY-176 · Ordinary material generation

`defaulting` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.StockEntry.get_items` · applies to Stock Entry · confidence high

Expand bill inputs for completed quantity. When production context requests work in progress, set sources to that warehouse. For linked subcontract dispatch override sources by raw code from the order joined to its supplied rows, last match winning without explicit order. Only subcontract dispatch sets header target, otherwise set blank. Preserve a differing string dictionary key as original code and append details.

**Conditions**

- The ordinary branch of [E-STK-ENTRY-175](/kb/rules/e-stk-entry-2/#e-stk-entry-175) applies.

**Refused when**

- Refuse falsy completion and require manufacturing quantity.

**Edge cases**

- A raw code absent from the order's supplied rows gets no source from the override, and the header source fills it when the row is appended.

**Evidence** [stock_entry.py L4512–4553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4512-L4553) `StockEntry.get_items`; [stock_entry.py L5735–5736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5735-L5736) `StockEntry.add_to_stock_entry_detail`

---

<a id="e-stk-entry-177"></a>

### E-STK-ENTRY-177 · Finish generation

`state` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.StockEntry.get_items` · applies to Stock Entry · confidence high

Within bill generation rebuild additional costs for linked Manufacture, then for Manufacture and Repack set loss and load finished rows. Even outside the bill branch apply reserved tracking, estimated secondary rows, then card secondary rows. Read actual quantities, permit customer-supplied zero values and recalculate amounts with missing-rate errors disabled.

**Conditions**

- Item generation passed initial gates and did not exit for disassembly.

**Evidence** [stock_entry.py L4555–4570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4555-L4570) `StockEntry.get_items`

**Tests cited** `TestStockEntry.test_get_items_sets_default_warehouse_on_finished_good`, `TestStockEntry.test_get_items_receives_finished_good_in_work_order_warehouse`

---

<a id="e-stk-entry-178"></a>

### E-STK-ENTRY-178 · Production nonstock costs

`calculation` · trigger `called-by:get_items` · applies to Stock Entry · confidence high

Clear additional costs, resolve the company operating expense account and load order bill rows, using exploded rows for a multilevel order without a card. A card filters direct rows to its operation. Skip phantom rows, total direct base amounts or exploded amounts by item and retain nonstock items including null stock flags. Append a nonzero prorated total before operation costs. The bill is the one on the work order, not the one on the entry, and the total is not rounded here.

**Conditions**

- The manufacture builder requests additional costs.

**Settings**

- Company `default_operating_cost_account` receives manufacturing charges.

**Edge cases**

- Multilevel orders without a card total the exploded amount column, while the direct table totals the base amount column.

**Formula**

Charge = sum of eligible amounts × header completion / bill quantity.

**Evidence** [stock_entry.py L4555–4558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4555-L4558) `StockEntry.get_items`; [bom.py L2036–2045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2036-L2045) `add_additional_cost`; [bom.py L2048–2092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2048-L2092) `add_non_stock_items_cost`

---

<a id="e-stk-entry-179"></a>

### E-STK-ENTRY-179 · Production operation charges

`calculation` · trigger `called-by:get_items` · applies to Stock Entry · confidence high

When remaining cost is nonzero try component allocation first. Success adds finished-based cost too. Otherwise without card charge individual operations and finished-based amounts if operations exist and subassembly costing is off, else extend remaining unit cost by completion. In the fallback with a card use only its operation. Then consider additional operating costs independently. When corrective cost is present, enabled and not making an intermediate product, append remaining corrective cost prorated over unproduced capacity.

**Conditions**

- An order supplies manufacturing charges. Corrective capacity uses submitted noncorrective cards grouped by operation, restricted to order product when tracking intermediates.

**Steps**

1. See [E-STK-ENTRY-405](/kb/rules/e-stk-entry-4/#e-stk-entry-405) through [E-STK-ENTRY-408](/kb/rules/e-stk-entry-4/#e-stk-entry-408) for component and corrective costs.

**Edge cases**

- There is no zero capacity guard on the corrective cost division.

**Formula**

Corrective charge = (corrective cost − utilized corrective cost) × completion / (minimum operation sum of completed quantities, default zero, less order production).

**Evidence** [stock_entry.py L4555–4558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4555-L4558) `StockEntry.get_items`; [bom.py L2266–2335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2266-L2335) `add_operations_cost`

---

<a id="e-stk-entry-180"></a>

### E-STK-ENTRY-180 · Apply reserved selections

`defaulting` · trigger `called-by:before_insert,get_items` · applies to Stock Entry · confidence high

The reservation lookup also runs without a reserving work order. For a reserving work order skip purposes other than manufacturing transfer when backflush differs from BOM and transfer is required. Exit on empty reservation pool. Skip rows with any tracking and match others by item and source. After batch splitting fill original row serials with the first integer entered quantity of unbatched names joined by newlines  and enable direct mode on every matched row, including one that received only batches. Append pending copies, sort by code then stably by target for Manufacture, renumber from one and replace the table.

**Conditions**

- Reserved material exists and the order and purpose gate permits allocation.

**Porting notes**

- Serial lists are sliced without removing selected names here.
- Reservation balances come from tracking-entry quantities but are compared with and written to the entered quantity, with no unit conversion.
- Split rows are copies that keep the earlier stock quantity; the amount recalculation that ends item generation does not recompute it.
- The second sort orders rows by target warehouse, so a mix of missing and textual targets cannot be ordered and would fail.

**Evidence** [stock_entry.py L4572–4595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4572-L4595) `StockEntry.set_serial_batch_from_reserved_entry`; [stock_entry.py L4621–4638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4621-L4638) `StockEntry.set_serial_batch_from_reserved_entry`; [stock_entry.py L4685–4693](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4685-L4693) `StockEntry.get_reserved_materials`; [stock_entry.py L2292–2298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2292-L2298) `StockEntry.calculate_rate_and_amount`

---

<a id="e-stk-entry-181"></a>

### E-STK-ENTRY-181 · Split reserved batches

`calculation` · trigger `called-by:set_serial_batch_from_reserved_entry` · applies to Stock Entry · confidence high

Walk batch balances in supplied order against entered quantity, skipping nonpositive balances and stopping when filled. Assign the first share to the original and later shares to unnamed direct-mode copies. Set batch and quantity, decrement shared balance and take the first integer share of batch serials if available. After any assignment append an unnamed copy without serial or batch for positive remainder.

**Conditions**

- An untracked row found a reservation bucket with batches.

**Formula**

Share = minimum of positive batch balance and remaining entered quantity.

**Evidence** [stock_entry.py L4594–4620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4594-L4620) `StockEntry.set_serial_batch_from_reserved_entry`; [stock_entry.py L4641–4646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4641-L4646) `StockEntry.assign_reserved_batch`

---

<a id="e-stk-entry-182"></a>

### E-STK-ENTRY-182 · Backflush precedence

`defaulting` · trigger `called-by:get_items,consumes_transferred_materials,_validate_no_excess_transfer,set_serial_batch_from_reserved_entry` · applies to Stock Entry · confidence high

Use the cached bill `backflush_based_on` if a bill exists and its value is truthy. Without either use the Manufacturing Settings basis unchanged.

**Conditions**

- A material source decision requests the effective basis.

**Settings**

- Manufacturing Settings `backflush_raw_materials_based_on` supplies the fallback.
- Manufacturing Settings `backflush_raw_materials_based_on` defaults to BOM.

**Evidence** [stock_entry.py L4648–4651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4648-L4651) `StockEntry.get_backflush_based_on`; [bom.py L2732–2742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2732-L2742) `get_backflush_based_on`; [manufacturing_settings.json L107–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L107-L113) `<module>`

---

<a id="e-stk-entry-183"></a>

### E-STK-ENTRY-183 · Reserved material aggregation

`calculation` · trigger `called-by:set_serial_batch_from_reserved_entry` · applies to Stock Entry · confidence high

Join submitted reservations whose voucher name equals work order or fallback subcontract order to children with delivered quantity below quantity, ordered by child index. Group by item and warehouse. For batches add full child quantities and split accompanying serial text on newlines into batch lists. Append unbatched serial values intact. Empty query yields an empty map.

**Conditions**

- The reservation selection path is active.

**Porting notes**

- The query has no voucher type condition.

**Formula**

Batch pool = sum of qualifying full child quantities, without subtracting deliveries.

**Evidence** [stock_entry.py L4653–4679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4653-L4679) `StockEntry.get_available_reserved_materials`; [stock_entry.py L4681–4707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4681-L4707) `StockEntry.get_reserved_materials`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-184"></a>

### E-STK-ENTRY-184 · Estimated output placement

`defaulting` · trigger `called-by:get_items` · applies to Stock Entry · confidence high

For Manufacture omit estimated secondaries with any card-recorded item and type pair, independent of bill link. Repack retains all estimates. Use production scrap warehouse for Scrap if available, otherwise header target, then order finished warehouse then cached bill default target. Append using the header bill.

**Conditions**

- Manufacture or Repack item generation is active.

**Evidence** [stock_entry.py L4709–4717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4709-L4717) `StockEntry.set_secondary_items`; [stock_entry.py L4719–4722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4719-L4722) `StockEntry.get_secondary_item_warehouse`; [stock_entry.py L4724–4729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4724-L4729) `StockEntry.get_target_warehouse`; [stock_entry.py L4731–4742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4731-L4742) `StockEntry.get_bom_secondary_items`

**Tests cited** `TestStockEntry.test_manufacture_entry_with_valuation_rate_secondary_item`, `TestStockEntry.test_manufacture_entry_with_same_item_secondary_types`

---

<a id="e-stk-entry-185"></a>

### E-STK-ENTRY-185 · Process loss synchronization

`calculation` · trigger `validate,get_items` · applies to Stock Entry · confidence high

For Manufacture or Repack replace existing loss with positive pending loss rounded at loss precision if they differ at loss precision and alert the user. Read upstream order loss under [E-STK-ENTRY-073](/kb/rules/e-stk-entry-1/#e-stk-entry-073). Only when percentage, quantity and upstream loss are all falsy take the cached bill percentage. Derive missing loss from percentage, otherwise resynchronize percentage when loss and completion are truthy. Neither derivation supplies precision.

**Conditions**

- Purpose is Manufacture or Repack.

**Formula**

Loss = completion × percentage / 100. Percentage = loss × 100 / completion.

**Evidence** [stock_entry.py L4744–4772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4744-L4772) `StockEntry.set_process_loss_qty`; [stock_entry.py L4560–4562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4560-L4562) `StockEntry.get_items`

**Tests cited** `TestStockEntry.test_process_loss_percentage_resyncs_from_qty`, `TestStockEntry.test_process_loss_qty_derived_from_percentage_when_qty_blank`

---

<a id="e-stk-entry-186"></a>

### E-STK-ENTRY-186 · Card capacity after intervening production

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Outside `update_after_submit`, load the Manufacture job card and skip corrective and subcontracted cards. At submitted status require the card submitted. Round pending capacity at detail entered quantity precision. Round the sum of finished stock quantities at that precision, add process loss and round again.

**Conditions**

- Manufacture has an ordinary job card and is not a post-submission edit.

**Refused when**

- Reject submission against a nonsubmitted card and require its submission first.
- If the entry exceeds pending capacity report remaining and booked quantities with loss and finished breakdown in finished or production item stock units.

**Formula**

Pending = planned card quantity − card pending quantity − manufactured quantity − already booked loss.

**Evidence** [stock_entry.py L4774–4818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4774-L4818) `StockEntry.validate_job_card_pending_production`; [job_card.py L2657–2663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2657-L2663) `validate_job_card_submitted_for_manufacture`

---

<a id="e-stk-entry-187"></a>

### E-STK-ENTRY-187 · Pending loss

`calculation` · trigger `called-by:set_process_loss_qty,get_secondary_items_from_job_card` · applies to Stock Entry · confidence high

Prefer linked card loss less summed process loss of submitted Manufacture entries for that card, defaulting the sum to zero. Otherwise use cumulative upstream operation loss under [E-STK-ENTRY-073](/kb/rules/e-stk-entry-1/#e-stk-entry-073) less work order process loss. Clamp either result at zero and return zero without a link.

**Conditions**

- The caller requests unbooked loss.

**Formula**

Pending loss = maximum of zero and applicable total less recorded loss.

**Evidence** [stock_entry.py L4820–4833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4820-L4833) `StockEntry.get_pending_process_loss_qty`; [job_card.py L2454–2461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2454-L2461) `JobCard.get_consumed_process_loss`; [stock_entry.py L4750–4751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4750-L4751) `StockEntry.set_process_loss_qty`; [stock_entry.py L5166–5170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5166-L5170) `StockEntry.get_secondary_items_from_job_card`

---

<a id="e-stk-entry-188"></a>

### E-STK-ENTRY-188 · Read access for source documents

`permission` · trigger `called-by:get_items,get_stock_and_rate` · applies to Stock Entry · confidence high

Check each populated work order, bill and source Stock Entry in that order using document read access. Empty links are skipped. The permission helper preserves the caller’s message log and treats missing documents as inaccessible.

**Conditions**

- Generation or rate refresh requests source checks.

**Refused when**

- On the first denial stop with a permission error and suppress the traceback.

**Evidence** [stock_entry.py L4835–4842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4835-L4842) `StockEntry.check_source_documents_permission`; [__init__.py L216–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L216-L227) `_is_permitted`; [__init__.py L230–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L230-L232) `require_permission`; [__init__.py L256–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L256-L258) `_refuse`

**Tests cited** `TestStockEntry.test_get_items_checks_work_order_and_bom_permission`, `TestStockEntry.test_disassemble_get_items_checks_manufacture_entry_permission`, `TestStockEntry.test_get_stock_and_rate_checks_bom_of_work_order`, `TestStockEntry.test_get_items_checks_bom_of_work_order`

---

<a id="e-stk-entry-189"></a>

### E-STK-ENTRY-189 · Production context for generation

`defaulting` · trigger `called-by:get_items,get_stock_and_rate,get_job_card_secondary_items` · applies to Stock Entry · confidence high

Initialize absent production context to an empty map. For a linked order load it only when the context is empty. Copy its bill when the context is valid and does not track semi-finished goods. Otherwise clear the work order link while retaining the loaded context.

**Conditions**

- Generation or rate refresh needs order details.

**Evidence** [stock_entry.py L4844–4857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4844-L4857) `StockEntry.set_work_order_details`

**Tests cited** `TestStockEntry.test_get_items_checks_bom_of_work_order`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-190"></a>

### E-STK-ENTRY-190 · Build principal output

`defaulting` · trigger `called-by:get_items,_add_items_for_disassembly_from_bom` · applies to Stock Entry · confidence high

With an order take its product and finished warehouse directly. Otherwise take the bill item and prefer header target then bill target then first accessible nonempty item, group or brand default in that order. Use item identity, description, stock unit, sample quantity, buying center and item expense or company stock adjustment. Mark finished with blank source and append by item name with bill. Disassemble instead issues the full completion from header source with blank target.

**Conditions**

- A bill output is requested and warehouse restrictions filter only the last default chain.

**Formula**

Normal finished quantity = completed quantity − process loss.

**Evidence** [stock_entry.py L4859–4893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4859-L4893) `StockEntry.load_items_from_bom`; [stock_entry.py L4947–4950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4947-L4950) `StockEntry.get_finished_good_warehouse`; [stock_entry.py L4952–4953](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4952-L4953) `StockEntry.add_finished_goods`; [stock_entry.py L4724–4729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4724-L4729) `StockEntry.get_target_warehouse`; [get_item_details.py L2164–2169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2164-L2169) `get_default_warehouses`; [get_item_details.py L865–878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L865-L878) `get_accessible_warehouse`

**Tests cited** `TestStockEntry.test_get_items_sets_default_warehouse_on_finished_good`, `TestStockEntry.test_get_items_receives_finished_good_in_work_order_warehouse`

---

<a id="e-stk-entry-191"></a>

### E-STK-ENTRY-191 · Batch-only order output

`defaulting` · trigger `called-by:get_items,reset_serial_batch_on_fg_row` · applies to Stock Entry · confidence high

Start with work-order-referenced batches for its product and their planned quantities. Subtract inward bundle quantities and direct batch entered quantities on finished product rows of submitted Manufacture entries for that order. Allocate available batches to requested quantity. With none usable append an ordinary new finished row or leave an existing reset row alone. Otherwise create a bundle for product and the `to_warehouse` argument, disable direct mode and assign it to the existing row or append the new row.

**Conditions**

- Generation has a batched but nonserialized work order product with automatic order tracking enabled, or invalid batch selections are being reset.

**Steps**

1. Creating the bundle inserts a Serial and Batch Bundle record, ignoring permissions, at generation time, before the stock entry itself is saved.

**Settings**

- Manufacturing Settings `make_serial_no_batch_from_work_order` enables generated output selection.
- Manufacturing Settings `make_serial_no_batch_from_work_order` defaults to off.

**Edge cases**

- Reset supplies `t_warehouse` instead, leaving the requested bundle warehouse unset.
- When the usable batches cover only part of the requested quantity, the row keeps the full quantity while the bundle holds only the covered part.
- A finished row on a submitted Manufacture entry that carries a batch not linked to this order by reference breaks the subtraction with a lookup failure.

**Evidence** [stock_entry.py L4895–4907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4895-L4907) `StockEntry.load_items_from_bom`; [stock_entry.py L4909–4916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4909-L4916) `StockEntry.set_batchwise_finished_goods`; [stock_entry.py L4918–4945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4918-L4945) `StockEntry.add_batchwise_finished_good`; [stock_entry.py L585–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L585-L606) `StockEntry.reset_serial_batch_on_fg_row`; [serial_batch_bundle.py L1178–1198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1178-L1198) `get_empty_batches_based_work_order`; [serial_batch_bundle.py L1201–1209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1201-L1209) `get_batches_from_work_order`; [serial_batch_bundle.py L1212–1227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1212-L1227) `get_batches_from_stock_entries`; [serial_batch_bundle.py L1230–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1230-L1238) `set_batch_details_from_package`; [manufacturing_settings.json L162–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L162-L168) `<module>`; [stock_entry.py L7184–7231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7184-L7231) `create_serial_and_batch_bundle`

---

<a id="e-stk-entry-192"></a>

### E-STK-ENTRY-192 · Bill material warehouses

`defaulting` · trigger `called-by:get_items,get_basic_rate_for_manufactured_item,validate_component_and_quantities,_add_items_for_disassembly_from_bom` · applies to Stock Entry · confidence high

Expand company bill for requested quantity with header explosion choice, requesting entered units. Replace an enabled alternative flag with order permission. If order skips transfer and does not issue from work in progress use its Work Order Item source by parent and code. Otherwise prefer header source then bill source then default warehouse. Split substitutions only for linked orders with splitting requested, the default.

**Conditions**

- Bill raw materials are requested.

**Edge cases**

- The alternative flag is replaced by the order value even when the entry names no work order, so the bill flag does not survive unchanged.
- When the order source applies it has no fallback in this step: a blank order item source stays blank here and is filled from the header source only when the row is appended.

**Open questions**

- Which value does the framework return for the order alternative permission when the entry names no work order?

**Evidence** [stock_entry.py L4955–4993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4955-L4993) `StockEntry.get_bom_raw_materials`; [stock_entry.py L5735–5738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5735-L5738) `StockEntry.add_to_stock_entry_detail`

**Tests cited** `TestStockEntry.test_validation_as_per_bom_with_continuous_raw_material_consumption`

---

<a id="e-stk-entry-193"></a>

### E-STK-ENTRY-193 · Apply proportional alternatives

`calculation` · trigger `called-by:get_bom_raw_materials` · applies to Stock Entry · confidence high

Fetch alternatives for current bill codes excluding this entry only if saved. Preserve rows without splits. Keep original-material shares under existing keys with adjusted quantity. For substitutes prefix the old key components with substitute code, copy remaining metadata and replace code, name, description and both units with substitute data. Set factor and alternative flag to one and store original code.

**Conditions**

- A work order requests splitting and has alternatives.

**Formula**

Substitute quantity = share × original numeric factor defaulting to one, rounded at detail entered precision.

**Evidence** [stock_entry.py L4995–5032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4995-L5032) `StockEntry.split_alternative_items`

---

<a id="e-stk-entry-194"></a>

### E-STK-ENTRY-194 · Secondary bill quantities

`calculation` · trigger `called-by:get_bom_secondary_items,_add_items_for_disassembly_from_bom` · applies to Stock Entry · confidence high

Use nested outputs only with a linked order whose cached multilevel flag and manufacturing subassembly setting are both on. Otherwise query nonexploded bill secondary rows for company and quantity, default empty. Clear sources, subtract each numeric loss and round at entered precision, dropping nonpositive results. The nested route takes its rows as described in [E-STK-ENTRY-452](/kb/rules/e-stk-entry-4/#e-stk-entry-452).

**Conditions**

- Secondary quantities are requested.

**Settings**

- Manufacturing Settings `set_op_cost_and_secondary_items_from_sub_assemblies` enables nested output retrieval.
- Manufacturing Settings `set_op_cost_and_secondary_items_from_sub_assemblies` defaults to off.

**Formula**

Net secondary = (bill quantity for the request − process loss quantity) rounded at detail entered quantity precision.

**Evidence** [stock_entry.py L5034–5060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5034-L5060) `StockEntry.get_secondary_items`; [manufacturing_settings.json L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L248-L254) `<module>`

**Tests cited** `TestStockEntry.test_manufacture_entry_with_valuation_rate_secondary_item`, `TestStockEntry.test_manufacture_entry_with_same_item_secondary_types`

---

<a id="e-stk-entry-195"></a>

### E-STK-ENTRY-195 · Card secondary rows

`defaulting` · trigger `called-by:get_items` · applies to Stock Entry · confidence high

For Manufacture and Repack retain positive card stock amounts after rounding at detail entered precision. Fetch valuation type, base cost and stock quantity for populated bill secondary names. Build rows keyed by [E-STK-ENTRY-004](/kb/rules/e-stk-entry-1/#e-stk-entry-004) with both units equal to stock unit, factor one, rounded quantity, identity, type and link, blank source and the production scrap warehouse for Scrap rows when set and the header target otherwise. Append without passing a bill argument.

**Conditions**

- Positive card secondary balances exist for Manufacture or Repack.

**Edge cases**

- Unlike estimated secondary rows, no order or bill target is tried when both of those are blank.
- The valuation mode comes only from the linked bill secondary row, so a card row without a bill link carries none.

**Formula**

Manual unit rate = bill base cost / bill stock quantity or zero if that divisor is zero.

**Evidence** [stock_entry.py L5062–5097](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5062-L5097) `StockEntry.set_secondary_items_from_job_card`; [stock_entry.py L5099–5111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5099-L5111) `StockEntry.get_bom_secondary_item_details`

**Tests cited** `TestStockEntry.test_manual_secondary_item_from_job_card_of_foreign_currency_bom`

---

<a id="e-stk-entry-196"></a>

### E-STK-ENTRY-196 · Recorded secondary production

`calculation` · trigger `called-by:get_bom_secondary_items,get_secondary_items_from_job_card` · applies to Stock Entry · confidence high

Initialize production context if needed and return no rows without operations. Join submitted order cards to secondary items with nonnull codes, restricting to the linked card when supplied. Group by item, secondary type and bill link, retain item metadata and order by child index.

**Conditions**

- Order operations exist.

**Steps**

1. Initializing the context can replace the header bill with the order bill, or clear the work order link for an order that tracks semi-finished goods, after which the card query filters on an empty order.

**Formula**

Recorded stock = sum of child stock quantities per group.

**Evidence** [stock_entry.py L5113–5155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5113-L5155) `StockEntry.get_job_card_secondary_items`; [stock_entry.py L4848–4857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4848-L4857) `StockEntry.set_work_order_details`

**Tests cited** `TestStockEntry.test_manual_secondary_item_from_job_card_of_foreign_currency_bom`

---

<a id="e-stk-entry-197"></a>

### E-STK-ENTRY-197 · Prorate card secondary output

`calculation` · trigger `called-by:set_secondary_items_from_job_card` · applies to Stock Entry · confidence high

With recorded outputs use completion as pending for a specific card. Otherwise use minimum operation completion less order production plus pending loss. Return nothing when pending rounds nonpositive at header completion precision. Deduct previously used amounts by [E-STK-ENTRY-004](/kb/rules/e-stk-entry-1/#e-stk-entry-004) key and prorate the remainder. Apply direct ceiling for whole stock units without preliminary noise rounding.

**Conditions**

- Recorded secondary output exists and pending quantity rounds positive.

**Formula**

Stock share = (recorded stock − used quantity) × minimum of completion and pending / pending.

**Evidence** [stock_entry.py L5157–5187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5157-L5187) `StockEntry.get_secondary_items_from_job_card`; [stock_entry.py L5189–5190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5189-L5190) `StockEntry.get_completed_job_card_qty`

**Tests cited** `TestStockEntry.test_manual_secondary_item_from_job_card_of_foreign_currency_bom`

---

<a id="e-stk-entry-198"></a>

### E-STK-ENTRY-198 · Already booked secondary quantities

`calculation` · trigger `called-by:get_secondary_items_from_job_card` · applies to Stock Entry · confidence high

Join submitted Repack and Manufacture entries for the order to rows with nonnull secondary type or nonblank valuation mode. Restrict to linked card if supplied. Sum entered quantities, without unit conversion, by secondary identity and default missing keys to zero.

**Conditions**

- Card output proration requires prior bookings.

**Formula**

Used quantity = sum of entered quantities by [E-STK-ENTRY-004](/kb/rules/e-stk-entry-1/#e-stk-entry-004) identity.

**Evidence** [stock_entry.py L5192–5224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5192-L5224) `StockEntry.get_used_secondary_items`

---

<a id="e-stk-entry-199"></a>

### E-STK-ENTRY-199 · Unconsumed order inputs

`calculation` · trigger `called-by:get_items` · applies to Stock Entry · confidence high

For [E-STK-ENTRY-175](/kb/rules/e-stk-entry-2/#e-stk-entry-175) bill consumption load order items by parent. Use the transferred quantity, falling back to the requirement, less consumption as available, and transferred production coverage or order quantity less produced and loss as outstanding. Divide available by outstanding or one when zero, cap at required divided by ordered quantity and extend by header completion. Build only positive quantities using order work in progress or item source, blank destination, item stock unit, expense and buying center.

**Conditions**

- Linked Manufacture or consumption uses bill-based continuous consumption.

**Edge cases**

- The demand is not rounded here, each order item row is processed separately, and a zero completion adds nothing.
- The order work in progress warehouse is preferred whenever it is set, without looking at the skip transfer choice.

**Porting notes**

- The order item query does not select the name and description fields later read from that row.

**Formula**

Demand = completion × minimum of available / (outstanding or one) and required / ordered.

**Evidence** [stock_entry.py L5226–5265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5226-L5265) `StockEntry.get_unconsumed_raw_materials`

**Tests cited** `TestStockEntry.test_manufacture_after_partial_consumption_entry`

---

<a id="e-stk-entry-200"></a>

### E-STK-ENTRY-200 · Unconsumed substitutes

`defaulting` · trigger `called-by:get_items` · applies to Stock Entry · confidence high

Look up alternative pools for order item codes excluding the current voucher only when saved. Append unsplit positive demand if no shares result. Retain original metadata for original shares. For substitute shares replace code, name, description and both units from substitute, retain original code, enable alternatives and clear expense and cost center before adding the detail.

**Conditions**

- A positive requirement from [E-STK-ENTRY-199](/kb/rules/e-stk-entry-2/#e-stk-entry-199) is being assigned.

**Evidence** [stock_entry.py L5235–5239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5235-L5239) `StockEntry.get_unconsumed_raw_materials`; [stock_entry.py L5267–5294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5267-L5294) `StockEntry.get_unconsumed_raw_materials`

---

<a id="e-stk-entry-201"></a>

### E-STK-ENTRY-201 · Transfer-based consumption

`calculation` · trigger `called-by:get_items,make_stock_return_entry` · applies to Stock Entry · confidence high

Read order availability restricted to a card only for returns. Pending production equals transferred coverage less produced and loss. Outside returns stop when pending rounds nonpositive at completion precision or completion is zero. For each pool use [E-STK-ENTRY-202](/kb/rules/e-stk-entry-2/#e-stk-entry-202) but consume the entire balance when covered less completion rounds nonpositive. Returns always use the full balance. Apply whole stock unit ceiling after any proration. Allocate batches first or trim serials to integer demand and emit only quantities nonzero at detail entered precision.

**Conditions**

- The transferred-material builder was selected or requested for a return.

**Formula**

Partial demand = available quantity × completion / material pending, rounded to 9 decimals before ceiling.

**Evidence** [stock_entry.py L5296–5348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5296-L5348) `StockEntry.add_transfered_raw_materials_in_items`; [stock_entry.py L5297–5299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5297-L5299) `StockEntry.add_transfered_raw_materials_in_items`

**Tests cited** `TestStockEntry.test_material_transfer_for_manufacture_qty_precision`

---

<a id="e-stk-entry-202"></a>

### E-STK-ENTRY-202 · Material-specific coverage

`calculation` · trigger `called-by:add_transfered_raw_materials_in_items` · applies to Stock Entry · confidence high

For ordinary orders subtract the sum of consumption coverage for this pool from transferred coverage, and cap ready quantity at overall pending production. For Job Card transfers merge consumed voucher maps across warehouses and substitutes sharing the original or actual code, counting each voucher once. Cap item coverage at the larger of order quantity and transferred coverage then subtract merged consumption. Return this as both pending and ready.

**Conditions**

- A nonreturn transferred pool needs proration.

**Formula**

Ordinary ready = minimum of material pending and overall pending. Card ready = capped item coverage − distinct consumption coverage.

**Evidence** [stock_entry.py L5350–5359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5350-L5359) `StockEntry.get_material_pending_qty`; [stock_entry.py L5361–5374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5361-L5374) `StockEntry.get_job_card_material_pending_qty`

---

<a id="e-stk-entry-203"></a>

### E-STK-ENTRY-203 · Transfer equivalent output

`calculation` · trigger `called-by:get_job_card_material_pending_qty` · applies to Stock Entry · confidence high

Cache details of submitted nonreturn Material Transfer for Manufacture entries on this order, summing stock quantities by original or actual item with zero fallback. Sum matching order required quantities per code. Return full order quantity when no requirement exists.

**Conditions**

- A card-based material needs production coverage.

**Formula**

Equivalent output = transferred stock × order quantity / required stock.

**Evidence** [stock_entry.py L5376–5384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5376-L5384) `StockEntry.get_material_transferred_for_qty`; [stock_entry.py L5387–5411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5387-L5411) `StockEntry.transferred_qty_by_item`

---

<a id="e-stk-entry-204"></a>

### E-STK-ENTRY-204 · Avoid other reservations

`calculation` · trigger `called-by:add_transfered_raw_materials_in_items` · applies to Stock Entry · confidence high

Without reservation support use all transferred batches. Otherwise query automatic availability for item, warehouse, transferred batch names and posting date and time, ignoring the cached list of submitted Work Order reservations naming this order. Keep positive transferred batches present in results capped at returned balances. Use the restricted set only if summed quantity covers demand after both round at detail entered precision. Otherwise revert to the full transferred set.

**Conditions**

- The transferred material has batches.

**Settings**

- Stock Settings `enable_stock_reservation` enables this preference.
- Stock Settings `enable_stock_reservation` defaults to off.

**Formula**

Preferred batch quantity = minimum of transferred and unreserved quantity.

**Evidence** [stock_entry.py L5413–5428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5413-L5428) `StockEntry.get_batches_to_consume`; [stock_entry.py L5430–5443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5430-L5443) `StockEntry.get_unreserved_batch_qty`; [stock_entry.py L5446–5451](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5446-L5451) `StockEntry.work_order_reservations`; [stock_settings.json L329–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L329-L335) `<module>`

---

<a id="e-stk-entry-205"></a>

### E-STK-ENTRY-205 · Consume batches by name

`calculation` · trigger `called-by:add_transfered_raw_materials_in_items,add_batchwise_finished_good` · applies to Stock Entry · confidence high

Sort candidate batches by name and skip nonpositive demand or balances. Accumulate shares by batch and subtract from demand and any supplied batch details. For a named batch with serials select candidate Serial No names of that batch without warehouse ordered by creation, take at most integer share and remove each from the row list.

**Conditions**

- The caller supplies a batch pool and demand.

**Formula**

Batch share = minimum of remaining demand and positive batch quantity.

**Evidence** [stock_entry.py L5453–5477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5453-L5477) `StockEntry.update_batches_to_be_consume`; [stock_entry.py L5527–5534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5527-L5534) `StockEntry.get_serial_nos_based_on_transferred_batch`

**Tests cited** `TestStockEntry.test_disassembly_after_material_transfer_returns_consumed_batches`

---

<a id="e-stk-entry-206"></a>

### E-STK-ENTRY-206 · Transferred row tracking mode

`defaulting` · trigger `called-by:add_transfered_raw_materials_in_items` · applies to Stock Entry · confidence high

Ignore zero quantity. Issue from the material warehouse with a blank destination, or with the original source as destination on a return. Carry item name, description, stock unit, expense account, buying cost center and original item. Unless direct mode applies, create an outward tracking bundle for the row under [E-STK-ENTRY-258](/kb/rules/e-stk-entry-3/#e-stk-entry-258) before the detail is appended. Set newline serial text only when serials remain and no batches were selected. In direct mode with selected batches and a blank singular serial field, append one detail per batch with that batch and its quantity, and, while serials remain, take the first integer batch quantity of them and remove the taken names. Otherwise append once with the whole quantity.

**Conditions**

- The material demand is nonzero.

**Settings**

- Stock Settings `use_serial_batch_fields` selects direct tracking.
- Stock Settings `use_serial_batch_fields` defaults to on.

**Edge cases**

- Serial text is taken from the remaining list in list order and is not filtered to the batch of the detail.
- Once the serial list is exhausted a later batch detail keeps the serial text set for an earlier batch, because one detail map is reused.

**Porting notes**

- The same detail dictionary is reused for successive batches.

**Evidence** [stock_entry.py L5479–5524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5479-L5524) `StockEntry.update_item_in_stock_entry_detail`; [stock_settings.json L411–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L411-L417) `<module>`

---

<a id="e-stk-entry-207"></a>

### E-STK-ENTRY-207 · Pending transfer request

`calculation` · trigger `called-by:get_items` · applies to Stock Entry · confidence high

For grouped requirements compute pending as target requirement less transferred. Permit excess when transferred production coverage plus requested completion is at most the order target quantity plus the extra allowance. The target quantity is the order quantity, plus its process loss when `complete_work_order_based_on` is Manufactured Qty. If desired fits pending, or desired is positive under transferred backflush, or excess is permitted, request desired when positive and otherwise pending. In other cases request positive pending or zero. Delete falsy quantities and alert when nothing remains. No quantity is rounded here.

**Conditions**

- A manufacturing transfer needs pending order materials.

**Settings**

- Manufacturing Settings `transfer_extra_materials_percentage` when nonzero overrides `overproduction_percentage_for_work_order` for this limit.
- Manufacturing Settings `overproduction_percentage_for_work_order` has no explicit metadata default.
- Manufacturing Settings `transfer_extra_materials_percentage` has no explicit metadata default.

**Edge cases**

- A negative pending balance is kept as the requested quantity when excess is permitted and desired is not positive.
- A zero order quantity is used as a divisor without a guard when any requirement exists.

**Formula**

Desired = completion × required / order quantity. Extra allowance = order quantity × selected percentage / 100.

**Evidence** [stock_entry.py L5536–5593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5536-L5593) `StockEntry.get_pending_raw_materials`; [manufacturing_settings.json L93–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L93-L99) `<module>`; [manufacturing_settings.json L234–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L234-L240) `<module>`; [work_order.py L229–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L229-L233) `WorkOrder.target_qty`

**Tests cited** `TestStockEntry.test_material_transfer_for_manufacture_qty_precision`

---

<a id="e-stk-entry-208"></a>

### E-STK-ENTRY-208 · Eligible order material rows

`defaulting` · trigger `called-by:get_pending_raw_materials` · applies to Stock Entry · confidence high

Load the order and suppress group work-in-progress warehouses. If transfer is against Job Card with a linked card, restrict to distinct item codes on that card and match operation. When both integer operation row identifiers are nonzero require equality, otherwise allow blank requirement operation or matching operation names, accepting all without operation context. Keep only manufacturing-included rows with [E-STK-ENTRY-083](/kb/rules/e-stk-entry-1/#e-stk-entry-083) allowed requirement above transferred or transferred-material backflush.

**Conditions**

- Manufacturing transfer generation has a work order.

**Evidence** [stock_entry.py L5595–5637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5595-L5637) `StockEntry.get_pro_order_required_items`; [stock_entry.py L5669–5676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5669-L5676) `StockEntry.get_job_card_item_codes`; [stock_entry.py L6760–6767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6760-L6767) `is_row_of_job_card_operation`

---

<a id="e-stk-entry-209"></a>

### E-STK-ENTRY-209 · Group order requirements

`calculation` · trigger `called-by:get_pro_order_required_items` · applies to Stock Entry · confidence high

Group by item and source warehouse. Sum numeric requirements, individually target-adjusted requirements and transferred quantities. For the first row retain metadata, assign consecutive index starting at one and, when using a card, look up one child by parent and code. Set a non-group source when present and the chosen work-in-progress target. Enable alternatives only with both order and cached item approval.

**Conditions**

- An eligible requirement passes [E-STK-ENTRY-208](/kb/rules/e-stk-entry-2/#e-stk-entry-208).

**Formula**

Target total = sum of each target-scaled requirement before extra allowance under [E-STK-ENTRY-083](/kb/rules/e-stk-entry-1/#e-stk-entry-083).

**Evidence** [stock_entry.py L5639–5667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5639-L5667) `StockEntry.add_required_item_row`

---

<a id="e-stk-entry-210"></a>

### E-STK-ENTRY-210 · Create stock details

`defaulting` · trigger `called-by:get_items,set_secondary_items,set_secondary_items_from_job_card,add_finished_goods,get_unconsumed_raw_materials,update_item_in_stock_entry_detail,external` · applies to Stock Entry · confidence high

Round input quantity at detail entered precision and skip nonpositive amounts unless the entry is a return, the row has a secondary or valuation type, or the purpose is Receive from Customer or Send to Subcontractor. Clamp the retained entered quantity to a zero minimum, on returns too. Use the supplied code or string key and the supplied stock unit or an Item lookup by key, default entered unit to stock unit, and use header warehouses only for null sides, preserving explicit blanks. Use the supplied cost center, else the default chosen from the row map and company: project center, then item, item group and brand defaults when the row names an item, then the row or company center. Set the supplied bill argument and copy the card detail only when the header has a card.

**Conditions**

- A generated item map is appended.

**Edge cases**

- A retained row with negative input gets zero entered quantity but a negative stock quantity until later recalculation or validation.

**Formula**

Stock quantity = unrounded, unclamped input quantity × numeric factor defaulting to one, rounded at entered quantity precision.

**Evidence** [stock_entry.py L5678–5705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5678-L5705) `StockEntry.add_to_stock_entry_detail`; [stock_entry.py L5735–5747](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5735-L5747) `StockEntry.add_to_stock_entry_detail`; [get_item_details.py L1239–1285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1239-L1285) `get_default_cost_center`

**Tests cited** `TestStockEntry.test_stock_entry_qty`, `TestStockEntry.test_conversion_factor_change`

---

<a id="e-stk-entry-211"></a>

### E-STK-ENTRY-211 · Generated detail metadata

`defaulting` · trigger `called-by:get_items,set_secondary_items,set_secondary_items_from_job_card,add_finished_goods,get_unconsumed_raw_materials,update_item_in_stock_entry_detail,external` · applies to Stock Entry · confidence high

Default alternative, finished and sample fields to zero. Copy main item as subcontracted item, all three order details, secondary type and valuation mode. Manual mode enables manual pricing and assigns numeric manual rate. Prefer explicit secondary bill link, otherwise use input row name only for typed secondaries. Copy populated configured supply link, original code, account, description, name, bundle, zero permission, direct mode, batch and serial fields.

**Conditions**

- A generated detail survives [E-STK-ENTRY-210](/kb/rules/e-stk-entry-2/#e-stk-entry-210).

**Evidence** [stock_entry.py L5701–5733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5701-L5733) `StockEntry.add_to_stock_entry_detail`

**Tests cited** `TestStockEntry.test_only_secondary_rows_keep_a_bom_secondary_item`, `TestStockEntry.test_explicit_bom_secondary_item_is_kept_without_a_type`, `TestStockEntry.test_manual_secondary_item_of_foreign_currency_bom_uses_company_currency_cost`

---

<a id="e-stk-entry-212"></a>

### E-STK-ENTRY-212 · Material request item consistency

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Start from each row’s request and detail. For Material Transfer linked to outgoing stock use its original detail’s request pair if found. Look up the request child by both name and parent and compare item even when adding to transit. Warehouse is fetched but not compared.

**Conditions**

- The resolved request is populated.

**Refused when**

- Reject different item codes as a request mapping mismatch and identify the row.

**Porting notes**

- An absent child is dereferenced without an explicit null check.

**Evidence** [stock_entry.py L5749–5777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5749-L5777) `StockEntry.validate_with_material_request`

---

<a id="e-stk-entry-213"></a>

### E-STK-ENTRY-213 · Picked quantities and origin

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Skip returns or no references. Fetch picked items by distinct referenced names and skip missing rows. Require matching code except a work order substitution whose original equals the picked code for Manufacture, manufacturing transfer or consumption. Check populated source and aggregate stock transfers by pick row in encounter order. Round prior transferred plus running total and allowed quantities separately at Pick List Item transferred precision.

**Conditions**

- A nonreturn row matches a pick detail.

**Settings**

- Manufacturing Settings `transfer_extra_materials_percentage` extends work order picks.
- Manufacturing Settings `transfer_extra_materials_percentage` has no explicit metadata default.

**Refused when**

- Reject an unqualified code mismatch and identify both codes and pick list.
- Reject a populated source differing from the picked warehouse and name both locations.
- Reject a rounded cumulative excess and identify item, row and limit.

**Edge cases**

- A referenced pick row is not checked for belonging to the header pick list; the header value only appears in messages.
- The work order allowance depends on the header work order alone, whatever the purpose.

**Formula**

Allowed = picked quantity, plus picked quantity × extra percentage / 100 only with work order.

**Evidence** [stock_entry.py L5779–5833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5779-L5833) `StockEntry.validate_against_pick_list`; [stock_entry.py L170–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L170-L174) `<module>`; [work_order.py L3900–3908](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3900-L3908) `get_allowed_transfer_qty`; [manufacturing_settings.json L234–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L234-L240) `<module>`

---

<a id="e-stk-entry-214"></a>

### E-STK-ENTRY-214 · Direct batch date

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Check populated direct batches only on Material Transfer for Manufacture, Manufacture, Repack and Send to Subcontractor. Only a disabled value equal to zero proceeds to expiry comparison. A missing expiry or posting on expiry day passes.

**Conditions**

- The purpose qualifies and a direct batch is present.

**Refused when**

- Reject posting strictly after expiry and identify expired batch and item.
- Reject any other disabled value as a disabled batch for that item.

**Evidence** [stock_entry.py L5835–5857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5835-L5857) `StockEntry.validate_batch`

**Tests cited** `TestStockEntry.test_batch_expiry`

---

<a id="e-stk-entry-215"></a>

### E-STK-ENTRY-215 · Inspection reference

`validation` · trigger `validate` · applies to Stock Entry · confidence high

When the document requires inspection check every populated inspection reference before row exemptions. Skip absent inspection records here. Compare reference type and name then item code.

**Conditions**

- Header `inspection_required` is enabled and the linked record exists.

**Refused when**

- Reject a reference to a different document and identify the required type and name.
- Reject a mismatched item and identify the required code.

**Evidence** [stock_entry.py L424–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L424-L424) `StockEntry.validate`; [stock_controller.py L2081–2102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2081-L2102) `StockController.validate_inspection`; [quality_inspection.py L741–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L741-L766) `validate_qi_reference`

**Tests cited** `TestStockEntry.test_quality_check`

---

<a id="e-stk-entry-216"></a>

### E-STK-ENTRY-216 · Inspection scope

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Exempt secondary or valuation rows only on Manufacture, Repack and Disassemble. Inspect finished rows on Manufacture and target rows on Material Receipt, Repack, Receive from Customer and Subcontracting Return. Inspect source rows whose target differs on Material Issue, Material Transfer, Material Transfer for Manufacture, Send to Subcontractor, Subcontracting Delivery and Disassemble. Other purposes have no presence requirement. Missing inspection warns in blue before submission.

**Conditions**

- Header inspection is enabled and the row qualifies.

**Refused when**

- At submitted status reject a missing inspection and identify row and item.

**Evidence** [stock_entry.py L424–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L424-L424) `StockEntry.validate`; [stock_controller.py L65–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L65-L88) `<module>`; [stock_controller.py L91–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L91-L99) `is_inspection_exempt_secondary_row`; [stock_controller.py L102–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L102-L112) `stock_entry_row_requires_inspection`; [stock_controller.py L2098–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2098-L2119) `StockController.validate_inspection`; [stock_controller.py L2121–2130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2121-L2130) `StockController.validate_qi_presence`

**Tests cited** `TestStockEntry.test_quality_check_for_secondary_item`, `TestStockEntry.test_quality_inspection_across_stock_entry_purposes`, `TestStockEntry.test_quality_inspection_required_for_manufacture`, `TestStockEntry.test_quality_inspection_required_for_material_transfer_for_manufacture`, `TestStockEntry.test_quality_inspection_required_for_send_to_subcontractor`, `TestStockEntry.test_quality_inspection_required_for_disassemble`

---

<a id="e-stk-entry-217"></a>

### E-STK-ENTRY-217 · Inspection submission policy

`validation` · trigger `validate` · applies to Stock Entry · confidence high

On submission check the inspection document status then its acceptance status independently. Each failed check warns in orange unless its specific setting says Stop.

**Conditions**

- [E-STK-ENTRY-216](/kb/rules/e-stk-entry-2/#e-stk-entry-216) requires inspection and document status is 1.

**Settings**

- Stock Settings `action_if_quality_inspection_is_not_submitted` controls submission status.
- Stock Settings `action_if_quality_inspection_is_rejected` controls acceptance.
- Stock Settings `action_if_quality_inspection_is_not_submitted` defaults to Stop.
- Stock Settings `action_if_quality_inspection_is_rejected` defaults to Stop.

**Refused when**

- With the first action set to Stop, reject any inspection status code other than 1 and request submission.
- With the second set to Stop, reject any state other than Accepted and identify inspection and item.

**Evidence** [stock_entry.py L424–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L424-L424) `StockEntry.validate`; [stock_controller.py L2116–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2116-L2119) `StockController.validate_inspection`; [stock_controller.py L2132–2145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2132-L2145) `StockController.validate_qi_submission`; [stock_controller.py L2147–2160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2147-L2160) `StockController.validate_qi_rejection`; [stock_settings.json L131–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L131-L137) `<module>`; [stock_settings.json L268–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L268-L274) `<module>`

**Tests cited** `TestStockEntry.test_quality_check`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-218"></a>

### E-STK-ENTRY-218 · Supplier reservation consumption lock

`validation` · trigger `on_cancel` · applies to Stock Entry · confidence high

Before reversing a linked Send to Subcontractor check submitted reservations originating from this entry. If allowed, load the selected order with a row lock, recalculate its consumed quantities on the surviving supplies and persist changed values under [E-STK-ENTRY-454](/kb/rules/e-stk-entry-4/#e-stk-entry-454), then check batch coverage before item coverage.

**Conditions**

- The cancelled entry is a dispatch with its configured order link.

**Refused when**

- Reject any originating reservation with positive consumption and request cancellation of consuming receipts first.

**Porting notes**

- The order row serializes concurrent dispatch cancellations.

**Evidence** [stock_entry.py L5859–5869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5859-L5869) `StockEntry.update_consumed_qty_in_order`; [stock_entry.py L5902–5917](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5902-L5917) `StockEntry.validate_reservation_is_not_consumed`; [subcontracting_controller.py L1724–1735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1724-L1735) `SubcontractingController.set_consumed_qty_in_subcontract_order`

---

<a id="e-stk-entry-219"></a>

### E-STK-ENTRY-219 · Batch coverage after cancellation

`validation` · trigger `on_cancel` · applies to Stock Entry · confidence high

Union nonempty direct batches and batch keys from all row bundles. For each unsupplied item and batch balance returned by the order round the shortage at supplied detail consumption precision, ignoring an absent shortage map or unrelated batch.

**Conditions**

- [E-STK-ENTRY-218](/kb/rules/e-stk-entry-2/#e-stk-entry-218) has recomputed order consumption.

**Refused when**

- Reject positive rounded shortage for a sent batch and report order, shortage, batch and item.

**Evidence** [stock_entry.py L5884–5895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5884-L5895) `StockEntry.validate_consumed_batches_are_supplied`; [stock_entry.py L5897–5900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5897-L5900) `StockEntry.get_batches_sent`

---

<a id="e-stk-entry-220"></a>

### E-STK-ENTRY-220 · Net supplier item coverage

`validation` · trigger `on_cancel` · applies to Stock Entry · confidence high

For distinct current actual item codes sum converted quantities by code across submitted dispatches and Material Transfer returns for the configured order, negating return rows. Separately join submitted Subcontracting Receipt Supplied Item rows by reference to receipt details for the same subcontracting order and sum signed raw consumption by code. Default missing totals to zero and round the difference at supplied consumption precision.

**Conditions**

- Linked dispatch cancellation passed batch checks.

**Refused when**

- Reject a positive rounded difference and identify order, item and shortfall.

**Edge cases**

- The consumption query matches the receipt detail `subcontracting_order` field, so when the order is a Purchase Order its name matches nothing and consumption reads zero.

**Formula**

Shortage = receipt consumption − net supplied.

**Evidence** [stock_entry.py L5871–5882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5871-L5882) `StockEntry.update_consumed_qty_in_order`; [stock_entry.py L5919–5941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5919-L5941) `StockEntry.get_net_qty_sent`; [stock_entry.py L7690–7707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7690-L7707) `get_consumed_qty_by_item`

---

<a id="e-stk-entry-221"></a>

### E-STK-ENTRY-221 · Refresh order supplies and bins

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Fetch all supplied children by order parent. From every submitted entry for the configured order, without purpose filtering, accumulate stock quantities (`transfer_qty`) by populated supply link, separately for returns and other entries, without rounding. Write supplied, returned and net totals on each order row, or zero all three when the row has none. Map raw codes to reserve warehouses, the last order row winning for a repeated code. Then for each current row whose original item, or else item, has a mapped warehouse, recalculate subcontract reservation in that bin under [E-STK-ENTRY-453](/kb/rules/e-stk-entry-4/#e-stk-entry-453). Only submitted entries count, rows with an empty supply link are ignored, rows of return entries (`is_return`) accumulate into `returned_qty` and all others into `supplied_qty`, and the net total can be negative because it is not clamped at zero.

**Conditions**

- A configured order exists and purpose is Send to Subcontractor or Material Transfer, or a return is flagged with that order.

**Porting notes**

- The inward metadata family provides a received table rather than the supplied field this path expects.

**Formula**

`total_supplied_qty` = `supplied_qty` − `returned_qty`.

**Evidence** [stock_entry.py L5943–5981](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5943-L5981) `StockEntry.update_subcontract_order_supplied_items`; [stock_entry.py L6898–6933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6898-L6933) `get_supplied_items`; [stock_entry.py L6898–6933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6898-L6933) `get_supplied_items`

---

<a id="e-stk-entry-222"></a>

### E-STK-ENTRY-222 · Dispatched quantity cap

`validation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

For rows with both original entry and detail references fetch outward details by name and aggregate all submitted referencing detail stock quantities by original detail. Default missing totals and missing outward quantities to numeric zero. Return quantities by parent and detail together with original detail names, or empty collections when unlinked.

**Conditions**

- Material Transfer references an outgoing entry. Only submitted rows enforce the cap.

**Refused when**

- If cumulative receipts exceed original transferred stock quantity reject and identify the excess row.

**Edge cases**

- The cap compares the summed and original stock quantities without rounding either.

**Evidence** [stock_entry.py L5983–6004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5983-L6004) `StockEntry.get_stock_in_transferred_qty`; [stock_entry.py L6770–6778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6770-L6778) `get_outward_rows`; [stock_entry.py L6781–6789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6781-L6789) `get_transferred_qty_map`

**Tests cited** `TestStockEntry.test_transferred_qty_in_material_transfer`, `TestStockEntry.test_second_end_transit_maps_only_the_serial_and_batch_still_in_transit`

---

<a id="e-stk-entry-223"></a>

### E-STK-ENTRY-223 · Transit receipt progress

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Skip without [E-STK-ENTRY-222](/kb/rules/e-stk-entry-2/#e-stk-entry-222) totals. Bulk update transferred quantities for referenced detail names using parent and name cases, then update each distinct populated referenced parent’s `per_transferred`, derived status and modification time with notification. For all that parent’s details cap absolute transferred quantity at absolute requested stock quantity per row. Round the percentage to 6 places using native nearest rounding and snap values at least 99.999999 to 100.

**Conditions**

- Material Transfer has an outgoing entry and linked receipt details.

**Porting notes**

- An unmatched parent case has no explicit default. The read and bulk update show no explicit locking.

**Formula**

Percentage = 100 × sum of capped quantities / sum of absolute requested quantities, or zero for zero denominator.

**Evidence** [stock_entry.py L6006–6045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6006-L6045) `StockEntry.update_transferred_qty`; [status_updater.py L729–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L729-L753) `StatusUpdater._calculate_target_parent_percentage`; [status_updater.py L756–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L756-L758) `StatusUpdater.snap_full_percentage`; [status_updater.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L12-L12) `<module>`; [status_updater.py L769–785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L769-L785) `StatusUpdater._update_percent_field_in_targets`; [status_updater.py L787–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L787-L830) `StatusUpdater._update_percent_field`

**Tests cited** `TestStockEntry.test_add_to_transit_entry`, `TestStockEntry.test_transferred_qty_in_material_transfer`

---

<a id="e-stk-entry-224"></a>

### E-STK-ENTRY-224 · Inspection link lifecycle

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

For each populated inspection on an inspection-required entry persist reference type Stock Entry and current name at submitted status. Otherwise write empty strings to both fields on cancellation. Leave all inspections unchanged when the header flag is off.

**Conditions**

- Header `inspection_required` is on and a row references an inspection.

**Evidence** [stock_entry.py L6047–6060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6047-L6060) `StockEntry.update_quality_inspection`

**Tests cited** `TestStockEntry.test_quality_check`

---

<a id="e-stk-entry-225"></a>

### E-STK-ENTRY-225 · Request transit state

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

For Material Transfer take each request once. When the outgoing entry added to transit, resolve the original detail request if the row’s own request has not been seen. Skip empty or repeated references. Apply the requested state from [E-STK-ENTRY-027](/kb/rules/e-stk-entry-1/#e-stk-entry-027) or [E-STK-ENTRY-028](/kb/rules/e-stk-entry-1/#e-stk-entry-028), downgrading Completed to In Transit when summed requested movement exceeds summed completed movement. Persist `transfer_status` directly. The two sums are compared without rounding. Any excess of requested over completed movement, however small, therefore keeps the request In Transit. The sums cover every submitted detail row that names the request, with no filter on purpose, warehouse or company, so receiving-leg rows that carry the request add the same amount to both sums and only transit rows (`add_to_transit` set on the parent) can create a difference, through `transferred_qty`.

**Conditions**

- A transfer lifecycle action requested a state change.

**Formula**

Across submitted details for this request, requested movement sums stock quantities and completed movement sums transferred quantities for transit parents and full stock quantities otherwise.

**Evidence** [stock_entry.py L6062–6083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6062-L6083) `StockEntry.set_material_request_transfer_status`; [stock_entry.py L7249–7267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7249-L7267) `get_transferred_qty`; [stock_entry.py L7249–7267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7249-L7267) `get_transferred_qty`; [stock_entry.py L6076–6083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6076-L6083) `StockEntry.set_material_request_transfer_status`

**Tests cited** `TestStockEntry.test_add_to_transit_entry`

---

<a id="e-stk-entry-226"></a>

### E-STK-ENTRY-226 · Finished order serial selection

`defaulting` · trigger `called-by:reset_serial_batch_on_fg_row,make_stock_entry` · applies to Stock Entry · confidence high

For each unbundled finished row matching the production item, query Inactive Serial No records with that item and order and no warehouse, earliest creation first. If any exist, take the first integer entered quantity of them, request a bundle for the target warehouse under [E-STK-ENTRY-258](/kb/rules/e-stk-entry-3/#e-stk-entry-258), assign the returned name and disable direct mode. Leave rows alone when no serials exist.

**Conditions**

- The order item has serial or batch tracking and Manufacturing Settings `make_serial_no_batch_from_work_order` is enabled.
- It runs when finished row tracking is reset for a serialized item, and after items are generated for a new work order entry of any purpose other than Disassemble.

**Settings**

- Manufacturing Settings `make_serial_no_batch_from_work_order` defaults to off.

**Edge cases**

- A batch-only item without serial records gets nothing from this step.
- An entered quantity below one selects no serials, yet the row bundle link is still overwritten with an empty value and direct mode disabled.

**Porting notes**

- Each matching row queries the same pool independently.

**Evidence** [stock_entry.py L6085–6114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6085-L6114) `StockEntry.set_serial_no_batch_for_finished_good`; [stock_entry.py L6116–6133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6116-L6133) `StockEntry.get_available_serial_nos`; [manufacturing_settings.json L162–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L162-L168) `<module>`; [stock_entry.py L603–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L603-L604) `StockEntry.reset_serial_batch_on_fg_row`; [work_order.py L3783–3784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3783-L3784) `make_stock_entry`

---

<a id="e-stk-entry-227"></a>

### E-STK-ENTRY-227 · Supplier order state

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

For linked subcontract dispatch or Material Transfer call the trusted order update without a separate order write check. Submitted Draft becomes Open, otherwise receipts at least 100 percent yield Completed and positive partial receipts yield Partially Received. With no receipts sum net supplied and required quantities by raw code. No nonzero supply gives Open, any shortage at net supply precision gives Partial Material Transferred, otherwise Material Transferred. Cancelled orders become Cancelled. Persist changed status and refresh requests, ordered and reserved balances and subcontract work order quantities. The status is recomputed from progress even when the order was Closed, provided its purchase order passes the status check. Reservations are released only when the resulting status is Closed.

**Conditions**

- A Subcontracting Order is linked on either applicable purpose.

**Refused when**

- For a Closed subcontracting order refuse when its purchase order is Closed or On Hold, naming the document and status.

**Porting notes**

- A closed order invokes an additional purchase order status check before recomputation.

**Evidence** [stock_entry.py L6135–6143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6135-L6143) `StockEntry.update_subcontracting_order_status`; [subcontracting_order.py L782–786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L782-L786) `set_subcontracting_order_status`; [subcontracting_order.py L423–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L423-L450) `SubcontractingOrder.update_status`; [subcontracting_order.py L452–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L452-L467) `SubcontractingOrder.get_transfer_status`; [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `check_on_hold_or_closed_status`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-228"></a>

### E-STK-ENTRY-228 · Pick progress propagation

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

When a pick list is linked, first set each referenced Pick List Item `transferred_qty` to the sum of `transfer_qty` over submitted stock details that reference it, including this entry rows on submission and excluding them on cancellation, using the binding in [E-STK-ENTRY-006](/kb/rules/e-stk-entry-1/#e-stk-entry-006). Then refresh bundle delivery quantities, list status and picked work order quantity in that order. Nothing happens for an empty link.

**Conditions**

- A pick list is linked.

**Evidence** [stock_entry.py L6145–6151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6145-L6151) `StockEntry.update_pick_list_status`; [stock_entry.py L268–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L268-L276) `StockEntry.__init__`; [pick_list.py L1218–1223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1218-L1223) `update_pick_list_status`; [status_updater.py L634–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L634-L649) `StatusUpdater.update_qty`; [status_updater.py L687–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L687-L726) `StatusUpdater._update_children`

---

<a id="e-stk-entry-229"></a>

### E-STK-ENTRY-229 · Complete mapped rows

`defaulting` · trigger `called-by:make_stock_in_entry,external` · applies to Stock Entry · confidence high

Recalculate stock quantities first, then historical availability and then rates and amounts with default flags. This sequence does not itself fetch work order details.

**Conditions**

- A mapper or other document builder calls this handler on a new entry.

**Evidence** [stock_entry.py L6153–6157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6153-L6157) `StockEntry.set_missing_values`

**Tests cited** `TestStockEntry.test_mapped_stock_entry`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-230"></a>

### E-STK-ENTRY-230 · Prepare retention transfer

`integration` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.move_sample_to_retention_warehouse` · applies to Stock Entry · confidence high

Decode text items as JSON, resolve the authorized company retention warehouse under [E-STK-ENTRY-251](/kb/rules/e-stk-entry-3/#e-stk-entry-251) and create a Material Transfer with the standard type. Only process inputs having both sample quantity and bundle. Copy each bundle as an unsaved outward bundle at the row target warehouse, else its warehouse. For every batch of the original bundle check the requested sample under [E-STK-ENTRY-250](/kb/rules/e-stk-entry-3/#e-stk-entry-250), against stock quantity or else entered quantity, and locate the first matching entry of the copy.

**Conditions**

- A company and candidate items are supplied, from the Sample Retention Stock Entry action of a submitted receipt or manufacture entry, or of a purchase receipt.

**Edge cases**

- Only entries carrying a batch produce the batch list, so a bundle holding serial numbers without batches is skipped silently.
- Each batch is checked against the whole row sample quantity; the request is not split or reduced across batches.

**Evidence** [stock_entry.py L6221–6261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6221-L6261) `move_sample_to_retention_warehouse`; [stock_entry.js L544–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L544-L556) `<module>`; [stock_entry.js L839–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L839-L852) `<module>`; [purchase_receipt.js L347–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L347-L362) `<module>`

**Tests cited** `TestStockEntry.test_sample_retention_stock_entry`

---

<a id="e-stk-entry-231"></a>

### E-STK-ENTRY-231 · Save selected sample bundles

`integration` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.move_sample_to_retention_warehouse` · applies to Stock Entry · confidence high

For serialized batches keep up to the integer allowed sample of matching entries whose Serial No exists at the source warehouse, counting the actual selections. For nonserialized batches change the quantity of the first matching entry and accumulate the allowed amount. Remove the first matching entry for a zero allowance. When the total is nonzero, replace the entries with the selected serial entries if any, save the bundle and append a transfer row to the retention warehouse with the total as quantity, the input valuation rate as basic rate, the input units, the conversion factor defaulting to one and the bundle. The bundle is saved although the returned entry is not. Return the entry as a dictionary only when rows exist.

**Conditions**

- [E-STK-ENTRY-230](/kb/rules/e-stk-entry-2/#e-stk-entry-230) prepared a sample bundle.

**Edge cases**

- A negative allowance, possible when retained stock already exceeds the item maximum, is truthy: it slices entries from the end for serialized batches and adds a negative quantity otherwise.
- The sample total is written as the entered quantity together with the input unit and factor, without conversion.

**Evidence** [stock_entry.py L6221–6226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6221-L6226) `move_sample_to_retention_warehouse`; [stock_entry.py L6260–6299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6260-L6299) `move_sample_to_retention_warehouse`

**Tests cited** `TestStockEntry.test_sample_retention_stock_entry`

---

<a id="e-stk-entry-232"></a>

### E-STK-ENTRY-232 · Map outstanding dispatch rows

`integration` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.make_stock_in_entry` · applies to Stock Entry · confidence high

Map a submitted Material Transfer with `add_to_transit` equal to 1 into the optional target. Set the outgoing reference from its name and copy original detail and parent references, serials and batch for rows with a strictly positive stock remainder after rounding. Return the mapped document. The mapper checks source read permission, and target create permission when strict user permissions are not applied.

**Conditions**

- The caller supplies a source name and optionally an existing target.
- The form offers it as End Transit on a submitted transit transfer whose `per_transferred` is below 100, and as a Transit Entry item source on a draft.

**Refused when**

- Mapping validation excludes draft, cancelled, nontransfer or nontransit sources and requires a submitted transit transfer.

**Formula**

Stock remainder = stock quantity − transferred quantity rounded at detail stock precision.

**Evidence** [stock_entry.py L6303–6308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6303-L6308) `make_stock_in_entry`; [stock_entry.py L6306–6308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6306-L6308) `make_stock_in_entry.get_remaining_transfer_qty`; [stock_entry.py L6358–6387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6358-L6387) `make_stock_in_entry`; [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`; [stock_entry.js L342–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L342-L354) `<module>`; [stock_entry.js L577–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L577-L599) `<module>`

**Tests cited** `TestStockEntry.test_add_to_transit_entry`, `TestStockEntry.test_end_transit_maps_smallest_remaining_qty`

---

<a id="e-stk-entry-233"></a>

### E-STK-ENTRY-233 · Transit unit round trip

`calculation` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.make_stock_in_entry` · applies to Stock Entry · confidence high

Compute a candidate entered remainder by subtracting transferred stock divided by factor from original entered quantity, rounding at row entered precision. Use it only when multiplying back and rounding at stock precision reproduces [E-STK-ENTRY-232](/kb/rules/e-stk-entry-2/#e-stk-entry-232). Otherwise return the stock remainder divided by factor without further rounding.

**Conditions**

- A mapped row has positive rounded stock remainder.

**Porting notes**

- A nonzero factor is assumed.

**Formula**

Candidate = round(entered − transferred / factor, entered precision).

**Evidence** [stock_entry.py L6303–6308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6303-L6308) `make_stock_in_entry`; [stock_entry.py L6306–6308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6306-L6308) `make_stock_in_entry.get_remaining_transfer_qty`; [stock_entry.py L6346–6356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6346-L6356) `make_stock_in_entry`; [stock_entry.py L6346–6356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6346-L6356) `make_stock_in_entry.get_remaining_qty_in_row_uom`

**Tests cited** `TestStockEntry.test_end_transit_qty_with_inexact_uom_conversion`, `TestStockEntry.test_end_transit_after_a_partial_receipt_in_an_inexact_uom`, `TestStockEntry.test_end_transit_qty_with_uom_conversion`, `TestStockEntry.test_end_transit_maps_smallest_remaining_qty`

---

<a id="e-stk-entry-234"></a>

### E-STK-ENTRY-234 · Transit direction and dimensions

`defaulting` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.make_stock_in_entry` · applies to Stock Entry · confidence high

Blank the new target unless both request fields exist and the source added to transit, then use the request item warehouse. Set source from original destination and quantity by [E-STK-ENTRY-233](/kb/rules/e-stk-entry-2/#e-stk-entry-233). For every inventory dimension whose source name lacks the to_ prefix and has a corresponding destination field, copy original destination into new source and clear new destination.

**Conditions**

- The mapper selected an outstanding dispatch detail.

**Evidence** [stock_entry.py L6303–6303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6303-L6303) `make_stock_in_entry`; [stock_entry.py L6318–6344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6318-L6344) `make_stock_in_entry`; [stock_entry.py L6318–6331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6318-L6331) `make_stock_in_entry.update_item`; [stock_entry.py L6333–6344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6333-L6344) `make_stock_in_entry.map_target_dimensions_to_source`

**Tests cited** `TestStockEntry.test_add_to_transit_entry`

---

<a id="e-stk-entry-235"></a>

### E-STK-ENTRY-235 · Complete the transit mapping

`defaulting` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.make_stock_in_entry` · applies to Stock Entry · confidence high

Set the target stock entry type to Material Transfer, disable `add_to_transit` and run [E-STK-ENTRY-229](/kb/rules/e-stk-entry-2/#e-stk-entry-229). Only when direct tracking is disabled rebuild the transit package using [E-STK-ENTRY-138](/kb/rules/e-stk-entry-2/#e-stk-entry-138).

**Conditions**

- The mapped document is ready for postprocessing.

**Settings**

- Stock Settings `use_serial_batch_fields` suppresses bundle rebuilding.
- Stock Settings `use_serial_batch_fields` defaults to on.

**Evidence** [stock_entry.py L6303–6303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6303-L6303) `make_stock_in_entry`; [stock_entry.py L6310–6316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6310-L6316) `make_stock_in_entry`; [stock_entry.py L6310–6316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6310-L6316) `make_stock_in_entry.set_missing_values`; [stock_settings.json L411–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L411-L417) `<module>`

**Tests cited** `TestStockEntry.test_second_end_transit_maps_only_the_serial_and_batch_still_in_transit`

---

<a id="e-stk-entry-236"></a>

### E-STK-ENTRY-236 · Search open production balances

`permission` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.get_pending_work_orders` · applies to Stock Entry · confidence high

After search sanitization return work order names and production items for submitted orders of the filter company whose name contains the supplied text. Enforce query permissions, order by name and apply integer start offset and page length. Disassemble requires produced above disassembled quantity. Every other search requires ordered above produced quantity, without a separate status test.

**Conditions**

- The caller requests the work order search.

**Evidence** [stock_entry.py L6392–6411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6392-L6411) `get_pending_work_orders`

**Tests cited** `TestStockEntry.test_get_pending_work_orders`

---

<a id="e-stk-entry-237"></a>

### E-STK-ENTRY-237 · Read work order defaults

`defaulting` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.get_work_order_details` · applies to Stock Entry · confidence high

Load the named order and check read permission. Return enabled bill mode, order bill, multilevel flag, work-in-progress and finished warehouses and the purpose-specific pending quantity under [E-STK-ENTRY-238](/kb/rules/e-stk-entry-2/#e-stk-entry-238). The company argument is not used for filtering. The work order form calls this when a work order is chosen without a job card, writes bill mode, bill, completion quantity and multilevel flag, fills a blank target with work-in-progress for material transfer and with finished goods for Manufacture, fills a blank source with work-in-progress for Manufacture and consumption, and then fetches items.

**Conditions**

- A work order name is supplied.

**Refused when**

- Deny an unreadable work order before returning defaults.

**Evidence** [stock_entry.py L6415–6426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6415-L6426) `get_work_order_details`; [stock_entry.js L1756–1795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1756-L1795) `<module>`

---

<a id="e-stk-entry-238"></a>

### E-STK-ENTRY-238 · Default completion by purpose

`calculation` · trigger `called-by:get_work_order_details` · applies to Stock Entry · confidence high

Disassemble uses produced less disassembled. Material Transfer for Manufacture uses the target quantity less transferred coverage. Manufacture starts from the target quantity, capped at transferred coverage only when transfer is required and coverage is nonzero, and subtracts produced and process loss. All other purposes use order quantity less produced. The target quantity is order quantity, plus process loss when `complete_work_order_based_on` is Manufactured Qty. Round at order quantity precision before clamping to zero.

**Conditions**

- The caller requests remaining production for a work order.

**Formula**

Default = maximum of zero and rounded purpose balance.

**Evidence** [stock_entry.py L6429–6445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6429-L6445) `get_pending_fg_qty`; [work_order.py L229–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L229-L233) `WorkOrder.target_qty`

---

<a id="e-stk-entry-239"></a>

### E-STK-ENTRY-239 · Operating component utilization

`calculation` · trigger `called-by:get_remaining_operating_cost,_get_operation_cost_and_qty` · applies to Stock Entry · confidence high

Join landed charges to submitted Manufacture entries matching order and bill. Restrict to flagged operating charges for the requested operation. Group by operation and component and return both sums alongside component identity.

**Conditions**

- The caller requests consumption by operation.

**Formula**

Consumed cost = sum of charge amounts. Consumed quantity = sum of charge quantities.

**Evidence** [stock_entry.py L6448–6470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6448-L6470) `get_consumed_operating_cost`

---

<a id="e-stk-entry-240"></a>

### E-STK-ENTRY-240 · Nested operating cost

`calculation` · trigger `called-by:get_remaining_operating_cost` · applies to Stock Entry · confidence high

With a supplied bill and multilevel work order under nested costing, immediately return recursive unit operating cost multiplied by root conversion rate defaulting to one. At each bill include operating cost plus child unit costs extended by stock quantities on submitted BOM Item children with a bill link and matching bill parent type. Memoize each computed bill and default zero quantity to one.

**Conditions**

- Work order and bill exist and the order uses multiple levels.

**Settings**

- Manufacturing Settings `set_op_cost_and_secondary_items_from_sub_assemblies` selects direct tree costing.
- Manufacturing Settings `set_op_cost_and_secondary_items_from_sub_assemblies` defaults to off.

**Formula**

Unit cost = (operating cost + sum of child unit cost × stock quantity) / bill quantity.

**Evidence** [stock_entry.py L6473–6480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6473-L6480) `uses_sub_assembly_operating_cost`; [stock_entry.py L6483–6489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6483-L6489) `get_remaining_operating_cost`; [bom.py L2646–2650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2646-L2650) `get_op_cost_from_sub_assemblies`; [bom.py L2653–2672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2653-L2672) `_get_unit_operating_cost`; [manufacturing_settings.json L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L248-L254) `<module>`

---
