---
title: "E-CTL-TRADE: rules 242 to 361"
description: "Rule catalogue for Buying, selling, returns and status tracking controllers, part 3 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 5 for [Buying, selling, returns and status tracking controllers](/kb/trade/e-ctl-trade/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-trade-242"></a>

### E-CTL-TRADE-242 · Purchase receipt billing state

`state` · trigger `called-by:StatusUpdater.get_status` · applies to Purchase Receipt · confidence high

Preserve Closed unless cancelled. Cancellation gives Cancelled. Progress requires submission. Choose Completed at `per_billed` at least 100 or for a zero `grand_total` non-return with `per_returned` unequal to 100. Next choose Return Issued at exactly 100 returned, then Return for an unbilled return. Otherwise use Partly Billed strictly between zero and 100 billed or To Bill at zero. Unmatched cases give Draft.

**Conditions**

- Preserve Closed unless cancelled. Cancellation gives Cancelled. Progress requires submission.

**Evidence** [status_updater.py L120–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L120-L132) `<module>`; [status_updater.py L260–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L281) `StatusUpdater.get_status`

---

<a id="e-ctl-trade-243"></a>

### E-CTL-TRADE-243 · Request progress

`state` · trigger `called-by:StatusUpdater.get_status` · applies to Material Request · confidence high

Progress requires submission and a status other than Stopped. Evaluate partial outcomes first. For `per_ordered` strictly between zero and 100 choose Partially Ordered outside Material Transfer and Customer Provided if `per_received` is below 100. For those two types choose Partially Received on partial ordering. Purchases also get Partially Received when receipts lie strictly between zero and 100 and no higher rule matched. Choose Received for purchases at exactly 100 received or Customer Provided at exactly 100 ordered. At exactly 100 ordered choose Issued for Material Issue, Transferred for Material Transfer or Ordered for Purchase, Manufacture and Subcontracting. Zero ordered gives Pending. Outside matching progress choose Cancelled on cancellation, preserve Stopped next and otherwise choose Draft.

**Conditions**

- Progress requires submission and a status other than Stopped. Evaluate partial outcomes first.

**Steps**

1. For `per_ordered` strictly between zero and 100 choose Partially Ordered outside Material Transfer and Customer Provided if `per_received` is below 100. For those two types choose Partially Received on partial ordering. Purchases also get Partially Received when receipts lie strictly between zero and 100 and no higher rule matched.
2. Choose Received for purchases at exactly 100 received or Customer Provided at exactly 100 ordered. At exactly 100 ordered choose Issued for Material Issue, Transferred for Material Transfer or Ordered for Purchase, Manufacture and Subcontracting.
3. Zero ordered gives Pending. Outside matching progress choose Cancelled on cancellation, preserve Stopped next and otherwise choose Draft.

**Evidence** [status_updater.py L133–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L133-L166) `<module>`; [status_updater.py L260–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L281) `StatusUpdater.get_status`

---

<a id="e-ctl-trade-244"></a>

### E-CTL-TRADE-244 · POS opening state

`state` · trigger `called-by:StatusUpdater.get_status` · applies to POS Opening Entry · confidence high

A cancelled POS opening is Cancelled. Otherwise progress requires submission. A submitted opening is Closed when `pos_closing_entry` exists and Open otherwise. Remaining openings are Draft.

**Conditions**

- A cancelled POS opening is Cancelled. Otherwise progress requires submission.

**Evidence** [status_updater.py L167–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L167-L172) `<module>`; [status_updater.py L260–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L281) `StatusUpdater.get_status`

---

<a id="e-ctl-trade-245"></a>

### E-CTL-TRADE-245 · POS closing state

`state` · trigger `called-by:StatusUpdater.get_status` · applies to POS Closing Entry · confidence high

Cancellation takes precedence over processing state. Keep Failed or Queued if present. Otherwise a submitted closing becomes Submitted and the fallback is Draft.

**Conditions**

- Cancellation takes precedence over processing state.

**Evidence** [status_updater.py L173–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L173-L179) `<module>`; [status_updater.py L260–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L281) `StatusUpdater.get_status`

---

<a id="e-ctl-trade-246"></a>

### E-CTL-TRADE-246 · Deletion record progress

`state` · trigger `called-by:StatusUpdater.get_status` · applies to Transaction Deletion Record · confidence high

A Transaction Deletion Record has a submitted test only. Use Completed on submission and Draft for every other document state, including cancellation.

**Conditions**

- A Transaction Deletion Record has a submitted test only.

**Evidence** [status_updater.py L180–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L180-L183) `<module>`; [status_updater.py L260–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L281) `StatusUpdater.get_status`

---

<a id="e-ctl-trade-247"></a>

### E-CTL-TRADE-247 · Pick list progress

`state` · trigger `called-by:StatusUpdater.get_status` · applies to Pick List · confidence high

Cancellation wins. Delivery purpose consults `delivery_status`. Other purposes need nonzero total `picked_qty` and positive total `transferred_qty` for transfer progress. For delivery use Completed on Fully Delivered and Partly Delivered on that delivery state. Otherwise for qualifying transfers choose Completed when every location transferred at least its picked units, Partially Transferred otherwise. Fall back to Open when submitted or Draft.

**Conditions**

- Cancellation wins. Delivery purpose consults `delivery_status`. Other purposes need nonzero total `picked_qty` and positive total `transferred_qty` for transfer progress.

**Evidence** [status_updater.py L184–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L184-L195) `<module>`; [status_updater.py L260–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L281) `StatusUpdater.get_status`; [pick_list.py L562–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L562-L582) `PickList.get_transfer_status`; [pick_list.py L584–585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L584-L585) `PickList.is_fully_transferred`; [pick_list.py L587–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L587-L588) `PickList.is_partially_transferred`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-248"></a>

### E-CTL-TRADE-248 · Previous document update sequence

`state` · trigger `called-by:StatusUpdater.update_prevdoc_status` · applies to status-tracked documents · confidence high

For each `status_updater` configuration, submission includes the current parent even if child status is stale. Other states exclude this parent. Update child aggregates, then parent percentages when either percent join key exists. Refresh affected blanket orders after the configuration loop. Only then run quantity validation through `update_prevdoc_status`.

**Conditions**

- For each `status_updater` configuration, submission includes the current parent even if child status is stale. Other states exclude this parent.

**Porting notes**

- The caller needs rollback if validation fails after earlier writes.

**Evidence** [status_updater.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L211-L213) `StatusUpdater.update_prevdoc_status`; [status_updater.py L634–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L634-L655) `StatusUpdater.update_qty`

---

<a id="e-ctl-trade-249"></a>

### E-CTL-TRADE-249 · Quantity direction across children

`validation` · trigger `called-by:StatusUpdater.validate_qty` · applies to status-tracked documents · confidence high

For each configuration containing `target_ref_field` clear per-item and global allowances. Check every child exposing quantity before filtering by source type. Zero is acceptable in either direction. Linked and unrelated child tables participate alike.

**Conditions**

- For each configuration containing `target_ref_field` clear per-item and global allowances. Check every child exposing quantity before filtering by source type.

**Refused when**

- Outside returns reject any negative quantity and identify the item needing positive units.
- On returns reject positive quantity and identify the item needing negative units.

**Evidence** [status_updater.py L283–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L283-L312) `StatusUpdater.validate_qty`

---

<a id="e-ctl-trade-250"></a>

### E-CTL-TRADE-250 · Negative price switch

`validation` · trigger `called-by:StatusUpdater.validate_qty` · applies to status-tracked documents · confidence high

A configuration contains `target_ref_field` and a child has both `item_code` and rate. Apply Selling Settings to sales orders, invoices and deliveries and Buying Settings to purchase orders, invoices and receipts. With the corresponding allowance disabled, require nonnegative rates even on returns. Other types and enabled allowances skip this check.

**Conditions**

- A configuration contains `target_ref_field` and a child has both `item_code` and rate. Apply Selling Settings to sales orders, invoices and deliveries and Buying Settings to purchase orders, invoices and receipts.

**Settings**

- Selling Settings.`allow_negative_rates_for_items` permits negative sales prices.
- Buying Settings.`allow_negative_rates_for_items` permits negative purchase prices.

**Refused when**

- Reject a negative rate when disabled and show the item and applicable switch.

**Evidence** [status_updater.py L283–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L283-L290) `StatusUpdater.validate_qty`; [status_updater.py L299–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L299-L307) `StatusUpdater.validate_qty`; [status_updater.py L314–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L314-L330) `StatusUpdater.validate_qty`

---

<a id="e-ctl-trade-251"></a>

### E-CTL-TRADE-251 · Candidates for overflow

`validation` · trigger `called-by:StatusUpdater.validate_qty` · applies to status-tracked documents · confidence high

Only process configurations containing `target_ref_field`. For each `source_dt` child with a populated `join_field`, retain the linked key, the child object, its index and `production_plan_sub_assembly_item`. For billing returns drop all candidates when a configured `billing_flag` is off, including at cancellation. Otherwise on a billing return outside cancellation keep only strictly positive products of the live numeric quantity and rate, treating missing operands as zero. Skip empty selections, explicit false `validate_overflow` and installation cancellation. Route surviving keys to the ordinary or subcontract lookup of [E-CTL-TRADE-252](/kb/rules/e-ctl-trade-3/#e-ctl-trade-252).

**Conditions**

- The configuration has `target_ref_field` and children match its source and join.
- Overflow validation is not explicitly false and the action is not installation cancellation.
- Billing returns require any configured flag and, outside cancellation, positive live quantity times rate.

**Edge cases**

- Sign checks occur separately from this filter.

**Evidence** [status_updater.py L332–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L332-L363) `StatusUpdater.validate_qty`; [status_updater.py L288–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L288-L290) `StatusUpdater.validate_qty`; [status_updater.py L364–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L364-L407) `StatusUpdater.validate_qty`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-ctl-trade-252"></a>

### E-CTL-TRADE-252 · Resolve planned subcontract targets

`defaulting` · trigger `called-by:StatusUpdater.validate_qty` · applies to status-tracked documents · confidence high

Candidate children can reference `production_plan_sub_assembly_item`. Identify those manufactured as Subcontract. Fetch ordinary pending rows by `item_code`. Fetch subcontract rows by `production_item` only when `target_dt` is Production Plan Sub Assembly Item. Index results by name and attach the child index and humanized reference field to matches. Skip missing results.

**Conditions**

- Candidate children can reference `production_plan_sub_assembly_item`.

**Evidence** [status_updater.py L364–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L364-L407) `StatusUpdater.validate_qty`

---

<a id="e-ctl-trade-253"></a>

### E-CTL-TRADE-253 · Pending limit query

`calculation` · trigger `called-by:StatusUpdater.validate_qty` · applies to status-tracked documents · confidence high

Only submitted requested target rows whose current target exceeds the reference qualify. A quantity check is identified by the substring qty in `target_ref_field`. For installation subtract returned stock units divided by `conversion_factor` from the reference and allow all item types. Other quantity checks join Item and require stock status, an enabled product bundle or a Purchase Order Item with populated `fg_item`. Amount checks need no item restriction.

**Conditions**

- Only submitted requested target rows whose current target exceeds the reference qualify. A quantity check is identified by the substring qty in `target_ref_field`.

**Edge cases**

- The query does not guard a zero conversion factor.

**Formula**

Installation limit equals target reference minus `returned_qty` / `conversion_factor`.

**Evidence** [status_updater.py L427–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L427-L474) `StatusUpdater.fetch_items_with_pending_qty`

---

<a id="e-ctl-trade-254"></a>

### E-CTL-TRADE-254 · Strict and empty limits

`validation` · trigger `called-by:StatusUpdater.validate_qty` · applies to status-tracked documents · confidence high

A pending target matches. The `no_allowance` branch precedes ordinary allowance logic. Without allowances report a quantity breach only for the signed target minus reference above 0.01. Otherwise pass a nonzero reference to percentage checking. For zero reference on the allowance path report a quantity breach only for positive installation, with the full target as excess.

**Conditions**

- A pending target matches. The `no_allowance` branch precedes ordinary allowance logic.

**Refused when**

- Strict excess above 0.01 invokes the limit error for the difference.
- Positive installation against zero remaining units invokes the limit error for the entire installed amount.

**Evidence** [status_updater.py L402–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L402-L425) `StatusUpdater.validate_qty`

---

<a id="e-ctl-trade-255"></a>

### E-CTL-TRADE-255 · Choose overflow allowance

`calculation` · trigger `called-by:StatusUpdater.validate_qty` · applies to status-tracked documents · confidence high

Treat a reference field containing qty as quantity and others as amounts. Reuse only truthy cached item allowances. Read the configured item quantity allowance and `over_billing_allowance`. For a missing or zero relevant item value use the respective global value, fetching only if the global cache is null. Store missing cache entries and return the allowance with all caches. The same lookup also supplies the billing allowance to the Sales Order to Sales Invoice mapping and to the multiple billing check of invoices, both asking for the amount allowance.

**Conditions**

- Treat a reference field containing qty as quantity and others as amounts. Reuse only truthy cached item allowances.

**Settings**

- Stock Settings.`over_delivery_receipt_allowance` and the same Item field are quantity defaults. `global_allowance_field`, `global_allowance_doctype` and `item_allowance_field` override them.
- Accounts Settings.`over_billing_allowance` supplies the fallback for Item.`over_billing_allowance`.

**Formula**

Effective percentage equals the relevant nonzero item allowance or its global fallback.

**Evidence** [status_updater.py L476–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L476-L501) `StatusUpdater.check_overflow_with_allowance`; [status_updater.py L901–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L901-L967) `get_allowance_for`; [sales_order.py L1686–1692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1686-L1692) `make_sales_invoice.is_amount_billable`; [accounts_controller.py L2626–2628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2626-L2628) `AccountsController.validate_multiple_billing`

---

<a id="e-ctl-trade-256"></a>

### E-CTL-TRADE-256 · Percentage limit and bypass

`permission` · trigger `called-by:StatusUpdater.validate_qty` · applies to status-tracked documents · confidence high

Classify a nonzero reference as quantity if `target_ref_field` contains `qty`, otherwise as amount. Use the nonzero item allowance or its global fallback. For quantity default to `over_delivery_receipt_allowance` on Item and Stock Settings with overrides `item_allowance_field`, `global_allowance_field` and `global_allowance_doctype`. For amounts use `over_billing_allowance` on Item or Accounts Settings. Act only when signed excess percentage exceeds allowance by more than 0.01. A user holding the configured delivery or receipt quantity role or the amount billing role gets an orange alert with reference field, reduction, item and role. Other cases enter the limit handler, which exempts only amounts for internal customers on Sales Invoice or Delivery Note and internal suppliers on Purchase Invoice or Purchase Receipt.

**Conditions**

- A pending target with nonzero reference uses allowances.
- Only delivery and receipt quantity checks select a bypass role. Amount checks always select the billing role.
- The percentage above allowance must exceed 0.01.

**Settings**

- Stock Settings.`over_delivery_receipt_allowance` and the same Item field are quantity defaults. `global_allowance_field`, `global_allowance_doctype` and `item_allowance_field` override them.
- Accounts Settings.`over_billing_allowance` supplies the fallback for Item.`over_billing_allowance`.
- Stock Settings.`role_allowed_to_over_deliver_receive` permits a quantity bypass.
- Accounts Settings.`role_allowed_to_over_bill` permits an amount bypass.

**Refused when**

- For a nonexempt violation raise OverAllowanceError showing item, field, reduction and transaction types and flag possible duplicate processing.

**Formula**

`overflow_percent` equals (target minus reference) / reference × 100. `max_allowed` equals reference × (100 + allowance) / 100. `reduce_by` equals target minus `max_allowed`.

**Evidence** [status_updater.py L476–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L476-L483) `StatusUpdater.check_overflow_with_allowance`; [status_updater.py L502–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L502-L520) `StatusUpdater.check_overflow_with_allowance`; [status_updater.py L617–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L617-L632) `StatusUpdater.warn_about_bypassing_with_role`; [status_updater.py L411–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L411-L417) `StatusUpdater.validate_qty`; [status_updater.py L485–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L485-L501) `StatusUpdater.check_overflow_with_allowance`; [status_updater.py L901–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L901-L967) `get_allowance_for`; [status_updater.py L522–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L522-L565) `StatusUpdater.limits_crossed_error`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-ctl-trade-257"></a>

### E-CTL-TRADE-257 · Limit refusal and internal exceptions

`validation` · trigger `called-by:StatusUpdater.validate_qty` · applies to status-tracked documents · confidence high

Exempt amount violations for internal customers on Sales Invoice or Delivery Note and internal suppliers on Purchase Invoice or Purchase Receipt. Quantity violations have no such exemption. For Material Request Item advise changing the buying order allowance. For other targets except Packed Item indicate stock or item allowance for quantity and accounts or item allowance for billing. Give no setting recommendation for Packed Item.

**Conditions**

- Exempt amount violations for internal customers on Sales Invoice or Delivery Note and internal suppliers on Purchase Invoice or Purchase Receipt. Quantity violations have no such exemption.

**Refused when**

- For a nonexempt violation raise OverAllowanceError showing item, field, reduction and transaction types and flag possible duplicate processing.

**Evidence** [status_updater.py L522–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L522-L565) `StatusUpdater.limits_crossed_error`

---

<a id="e-ctl-trade-258"></a>

### E-CTL-TRADE-258 · Advisory excess by target

`calculation` · trigger `called-by:StatusUpdater.warn_about_overflow` · applies to status-tracked documents · confidence high

The configuration enables `warn_on_overflow` and at least one item has the join link. Group items by target and process targets by first contributing index. Add grouped reference quantities to stored ordered units only in draft. Round excess at the target reference precision. For positive excess issue an orange warning naming the first row, item, target and units, using stock unit for `stock_qty` and transaction unit otherwise. No operation is refused. Select targets by linked name without a status restriction. Sales and purchase orders request warnings during draft validation and when editing lines changes quantities, membership or conversion factors.

**Conditions**

- The configuration enables `warn_on_overflow` and at least one item has the join link.

**Formula**

Excess equals round(stored ordered quantity plus draft contributions minus target reference).

**Evidence** [status_updater.py L567–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L567-L571) `StatusUpdater.warn_about_overflow`; [status_updater.py L573–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L573-L615) `StatusUpdater.warn_about_rows_over_target_qty`; [sales_order.py L308–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L308-L310) `SalesOrder.validate`; [purchase_order.py L235–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L235-L237) `PurchaseOrder.validate`; [accounts_controller.py L5416–5421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5416-L5421) `update_child_qty_rate`; [accounts_controller.py L5453–5455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5453-L5455) `update_child_qty_rate`

---

<a id="e-ctl-trade-259"></a>

### E-CTL-TRADE-259 · Refresh child aggregates

`calculation` · trigger `called-by:StatusUpdater.update_qty` · applies to status-tracked documents · confidence high

For each child of `source_dt`, a populated join link is required for the main calculation. A second source requires its type, field and join field. Sum the optional second expression for matching submitted rows subject to its extra condition, defaulting to zero. Sum the primary expression by detail with `extra_cond`, admitting submitted rows or current parent on submission, otherwise only submitted rows outside the parent. Add the secondary sum if nonzero. Clear the second result per child and run its configured query even before checking the join value. A missing join prevents the main read and target write. Repeated links are processed repeatedly. Purchase Order also calls this child update directly, with an empty condition, to recount Sales Order rows after lines are removed through the item update.

**Conditions**

- For each child of `source_dt`, a populated join link is required for the main calculation. A second source requires its type, field and join field.

**Porting notes**

- The second lookup precedes the nonempty link guard. SQL fragments come from configuration and must remain trusted.

**Formula**

`source_dt_value` equals primary sum or zero plus the optional second sum.

**Evidence** [status_updater.py L657–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L657-L706) `StatusUpdater._update_children`; [status_updater.py L639–646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L639-L646) `StatusUpdater.update_qty`; [purchase_order.py L820–825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L820-L825) `PurchaseOrder.update_ordered_qty_in_so_for_removed_items`

---

<a id="e-ctl-trade-260"></a>

### E-CTL-TRADE-260 · Store child totals

`calculation` · trigger `called-by:StatusUpdater.update_qty` · applies to status-tracked documents · confidence high

A linked detail has a computed aggregate. `round_to_target_precision` may be a flag or a callable evaluated on the source row. If enabled round the combined total to target field precision. Divide afterward by `target_conversion_factor` when configured. Write the target row directly by name. Include current time and session user in modified and `modified_by` only when `update_modified` is true.

**Conditions**

- A linked detail has a computed aggregate. `round_to_target_precision` may be a flag or a callable evaluated on the source row.

**Porting notes**

- The calculation and update are separate queries. Concurrent updates to a common target can lose progress.

**Formula**

Written value equals optionally rounded `source_dt_value` divided by the configured target factor or one.

**Evidence** [status_updater.py L687–690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L687-L690) `StatusUpdater._update_children`; [status_updater.py L707–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L707-L726) `StatusUpdater._update_children`; [status_updater.py L832–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L832-L839) `StatusUpdater._update_modified`

---

<a id="e-ctl-trade-261"></a>

### E-CTL-TRADE-261 · Capped parent progress

`calculation` · trigger `called-by:StatusUpdater.update_qty` · applies to status-tracked documents · confidence high

Select all target children by parent and parent type. For an expression reference use its alias. Sum absolute reference values. If positive, cap each absolute actual at that row's absolute reference, sum and convert to a percentage rounded to 6 places. Return zero without a positive denominator. Divide before multiplying by 100. Use native nearest rounding with ties to even, independently of the configured server rounding method. There is no child status filter.

**Conditions**

- Select all target children by parent and parent type. For an expression reference use its alias.

**Formula**

Percentage equals round(sum(min(abs(actual), abs(reference))) / sum(abs(reference)) × 100, 6) for positive reference total.

**Evidence** [status_updater.py L729–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L729-L753) `StatusUpdater._calculate_target_parent_percentage`

---

<a id="e-ctl-trade-262"></a>

### E-CTL-TRADE-262 · Completion boundary

`state` · trigger `called-by:StatusUpdater.update_qty` · applies to status-tracked documents · confidence high

A calculated or supplied percentage is being classified. Snap numeric values at least 99.999999 to 100 and keep lower values unchanged. Prefix the keyword with Not below 0.001, Fully at or above 99.999999 and Partly between those boundaries including 0.001.

**Conditions**

- A calculated or supplied percentage is being classified.

**Evidence** [status_updater.py L756–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L756-L758) `StatusUpdater.snap_full_percentage`; [status_updater.py L761–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L761-L767) `StatusUpdater._determine_status`; [status_updater.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L12-L12) `<module>`

---

<a id="e-ctl-trade-263"></a>

### E-CTL-TRADE-263 · Parent update destinations

`state` · trigger `called-by:StatusUpdater.update_qty` · applies to status-tracked documents · confidence high

A configured `percent_join_field_parent` has priority. Update only its populated header reference, with no child fallback when empty. Otherwise update each distinct nonempty `percent_join_field` from children of the source type.

**Conditions**

- A configured `percent_join_field_parent` has priority.

**Evidence** [status_updater.py L769–785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L769-L785) `StatusUpdater._update_percent_field_in_targets`

---

<a id="e-ctl-trade-264"></a>

### E-CTL-TRADE-264 · Persist parent status

`state` · trigger `called-by:StatusUpdater.update_qty` · applies to status-tracked documents · confidence high

A `target_parent_field` must exist in the configuration. A supplied `billing_percentage` overrides calculation even at zero but not when null. Snap progress and derive a keyword status if `status_field` is configured. Use the supplied target or load lazily. Snapshot prior values and apply proposed fields in memory before asking the target for its status. Merge all returned fields only if status is truthy. Skip persistence only when `update_modified` is false and values are identical. Otherwise persist together with notification and the caller's modification preference, defaulting true. Besides the quantity updater, this persistence step is called directly to refresh `per_billed` and `per_ordered` on several documents.

**Conditions**

- A `target_parent_field` must exist in the configuration. A supplied `billing_percentage` overrides calculation even at zero but not when null.

**Steps**

1. Snap progress and derive a keyword status if `status_field` is configured. Use the supplied target or load lazily. Snapshot prior values and apply proposed fields in memory before asking the target for its status. Merge all returned fields only if status is truthy.
2. Skip persistence only when `update_modified` is false and values are identical. Otherwise persist together with notification and the caller's modification preference, defaulting true.

**Porting notes**

- The optional target must represent current stored data. Skipping an identical write avoids another full load and lock.

**Evidence** [status_updater.py L787–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L787-L830) `StatusUpdater._update_percent_field`; [stock_controller.py L2056–2064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2056-L2064) `StockController.update_billing_percentage`; [material_request.py L549–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L549-L557) `MaterialRequest.update_per_ordered`; [sales_order.py L861–867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L861-L867) `SalesOrder.update_billing_percentage`

---

<a id="e-ctl-trade-265"></a>

### E-CTL-TRADE-265 · Billing for zero-value originals

`calculation` · trigger `called-by:StatusUpdater.update_billing_status_for_zero_amount_refdoc` · applies to status-tracked documents · confidence high

Collect references from items using the normalized original type. Only submitted originals with `base_net_total` equal to zero qualify. Sum all original child quantities and all submitted billing child quantities linked to each original. Default missing sums to zero. Divide the smaller total by original quantity with zero on zero divisor, rounding the ratio to 2 places before multiplying by 100. Snap at 99.999999. Persist `per_billed` and, if supported, Not Billed below 0.001, Fully Billed at or above the completion threshold or Partly Billed otherwise. Then request a persisted status update. Only non-return invoice submission and cancellation invoke these refreshes here. Sales processes Delivery Note then Sales Order, purchases process Purchase Receipt then Purchase Order. There is no stock flag test. Ratio rounding uses [E-CTL-TRADE-407](/kb/rules/e-ctl-trade-4/#e-ctl-trade-407).

**Conditions**

- The invoice is not a return and at least one item links a submitted zero base net original.

**Steps**

1. Sum all original child quantities and all submitted billing child quantities linked to each original. Default missing sums to zero. Divide the smaller total by original quantity with zero on zero divisor, rounding the ratio to 2 places before multiplying by 100. Snap at 99.999999.
2. Persist `per_billed` and, if supported, Not Billed below 0.001, Fully Billed at or above the completion threshold or Partly Billed otherwise. Then request a persisted status update.

**Formula**

Percentage before snapping equals 100 × round(min(`ref_doc_qty`, `billed_qty`) / `ref_doc_qty`, 2) with zero fallback.

**Evidence** [status_updater.py L841–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L841-L863) `StatusUpdater.update_billing_status_for_zero_amount_refdoc`; [status_updater.py L865–898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L865-L898) `StatusUpdater.update_billing_status`; [status_updater.py L756–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L756-L758) `StatusUpdater.snap_full_percentage`; [status_updater.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L12-L12) `<module>`; [data.py L1353–1364](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1353-L1364) `safe_div`; [sales_invoice.py L619–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L619-L621) `SalesInvoice.on_submit`; [sales_invoice.py L747–749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L747-L749) `SalesInvoice.on_cancel`; [purchase_invoice.py L998–1001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L998-L1001) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2112–2114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2112-L2114) `PurchaseInvoice.on_cancel`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-266"></a>

### E-CTL-TRADE-266 · Buying form initialization

`defaulting` · trigger `client` · applies to buying transactions · confidence high

On setup run inherited setup. On load install purchase queries before inherited load. Use the purchase stock unit editing setting, `contact_email` for mail and project `cost_center` for automatic fetch. Restrict shipping rules to Buying and header and child projects to the company. For a new local form supporting `disable_rounded_total` set it to the integer field default or, if false, the integer system default.

**Conditions**

- On setup run inherited setup. On load install purchase queries before inherited load.

**Settings**

- `allow_to_edit_stock_uom_qty_for_purchase` controls unit editing.
- The field and system `disable_rounded_total` defaults combine by logical OR.

**Evidence** [buying.js L9–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L9-L46) `<module>`

---

<a id="e-ctl-trade-267"></a>

### E-CTL-TRADE-267 · Buying party searches

`defaulting` · trigger `client` · applies to buying transactions · confidence high

Install conditional queries only when their fields exist. Shipping addresses use customer-linked addresses if a customer exists, otherwise company addresses. Dispatch and supplier addresses use the party query and billing uses company addresses. Use supplier and contact queries and initialize dimension filters. Restrict price lists to enabled buying lists and terms to active buying templates.

**Conditions**

- Install conditional queries only when their fields exist.

**Evidence** [buying.js L48–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L48-L90) `<module>`

---

<a id="e-ctl-trade-268"></a>

### E-CTL-TRADE-268 · Purchase item picker

`defaulting` · trigger `client` · applies to buying transactions · confidence high

Every item query carries company and supplier. For ordinary buying require `is_purchase_item` and exclude variant templates. For subcontracting require `is_sub_contracted_item` in the old flow or non-stock status in the new flow. Restrict manufacturer by item and delegate tax templates when the grid has an item code field.

**Conditions**

- Every item query carries company and supplier.

**Evidence** [buying.js L92–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L92-L130) `<module>`

---

<a id="e-ctl-trade-269"></a>

### E-CTL-TRADE-269 · Purchase refresh restrictions

`state` · trigger `client` · applies to buying transactions · confidence high

Refresh sets supplier as the dynamic link. Only draft purchase orders and material requests get product bundle import. Show a supplier name only when populated and different from the link. On purchase receipts and invoices prevent supplied row addition and deletion. Make `consumed_qty` read-only for an onload `backflush_based_on` of BOM. Then refresh inherited controls.

**Conditions**

- Refresh sets supplier as the dynamic link. Only draft purchase orders and material requests get product bundle import.

**Evidence** [buying.js L133–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L133-L163) `<module>`

---

<a id="e-ctl-trade-270"></a>

### E-CTL-TRADE-270 · Supplier and company changes

`defaulting` · trigger `client` · applies to buying transactions · confidence high

Selecting a supplier requests party details. Changing company first runs the common handler and requires `billing_address` for further work. Apply the price list after supplier retrieval. For company changes request addresses with existing selections and set letterhead. On a response use primary address or blank for billing. Replace supported shipping address with returned value or blank only if no item has `delivered_by_supplier`. The company lookup requires select access. Keep an existing enabled address linked to that company. Otherwise choose the first maximum of the primary flag for billing or the shipping flag for shipping without explicit tie ordering. An empty result gives no address. Set letterhead only when supported and a company default exists.

**Conditions**

- Selecting a supplier requests party details. Changing company first runs the common handler and requires `billing_address` for further work.

**Refused when**

- The address request fails if the user cannot select the named company.

**Evidence** [buying.js L165–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L165-L199) `<module>`; [company.py L1171–1199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1171-L1199) `get_default_company_address`; [company.py L1203–1207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1203-L1207) `get_billing_shipping_address`; [utils.js L583–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L583-L591) `<module>`

---

<a id="e-ctl-trade-271"></a>

### E-CTL-TRADE-271 · Purchase address and terms events

`defaulting` · trigger `client` · applies to buying transactions · confidence high

Supplier, shipping, dispatch or billing address changes trigger rendering. Reassess taxes for supplier changes using dispatch if supported or supplier otherwise. Dispatch changes also reassess taxes with supplier and dispatch. Shipping and billing handlers only update display here. A terms selection requests the terms.

**Conditions**

- Supplier, shipping, dispatch or billing address changes trigger rendering.

**Evidence** [buying.js L201–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L201-L213) `<module>`; [buying.js L347–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L347-L384) `<module>`

---

<a id="e-ctl-trade-272"></a>

### E-CTL-TRADE-272 · Purchase discount precedence

`calculation` · trigger `client` · applies to buying transactions · confidence high

A price list change reapplies prices. Editing either discount input gives it priority. Clear the amount on a percentage edit or the percentage on an amount edit. Run `price_list_rate` afterward.

**Conditions**

- A price list change reapplies prices. Editing either discount input gives it priority.

**Formula**

The alternative discount input becomes zero before recalculation.

**Evidence** [buying.js L215–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L215-L229) `<module>`

---

<a id="e-ctl-trade-273"></a>

### E-CTL-TRADE-273 · Recalculate received quantities

`calculation` · trigger `client` · applies to buying transactions · confidence high

Accepted edits recalculate for receipts and stock-updating purchase invoices before common quantity handling. Rejected edits always recalculate. Round accepted and rejected inputs. On a non-return warn for the first negative input and abandon this calculation. Otherwise round their sum to `received_qty` precision and multiply by the factor rounded to `conversion_factor` precision to set `received_stock_qty`. Apply [E-CTL-TRADE-451](/kb/rules/e-ctl-trade-4/#e-ctl-trade-451) and [E-CTL-TRADE-452](/kb/rules/e-ctl-trade-4/#e-ctl-trade-452) separately to each input at its own precision. Model setters write both results without another stock quantity rounding. The common quantity handler still follows an aborted accepted edit.

**Conditions**

- Accepted edits recalculate for receipts and stock-updating purchase invoices before common quantity handling. Rejected edits always recalculate.

**Refused when**

- The client stops recalculation for a negative ordinary input and names the item and field.

**Formula**

`received_stock_qty` equals rounded `conversion_factor` times rounded `received_qty`.

**Evidence** [buying.js L231–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L231-L262) `<module>`; [buying.js L268–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L268-L289) `<module>`; [model.js L818–831](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/model.js#L818-L831) `<module>`; [buying.js L264–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L264-L266) `<module>`

---

<a id="e-ctl-trade-274"></a>

### E-CTL-TRADE-274 · Purchase row propagation

`defaulting` · trigger `client` · applies to buying transactions · confidence high

Warehouse lookup needs both item and location. Project copying needs a populated project. Only parent invoice or receipt rejection location events autofill. Fetch bin details including child warehouses for company. Copy projects to rows missing them. Pass parent `rejected_warehouse` to common autofill. Recalculate totals for child category changes and any `add_deduct_tax` change. The browser bin call needs Item select permission and warehouse user access. Its sums and null handling follow [E-CTL-TRADE-162](/kb/rules/e-ctl-trade-2/#e-ctl-trade-162).

**Conditions**

- Warehouse lookup needs both item and location. Project copying needs a populated project. Only parent invoice or receipt rejection location events autofill.

**Refused when**

- Deny the bin query without Item select access.
- Deny the query when the selected warehouse is outside user permissions.

**Evidence** [buying.js L291–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L291-L334) `<module>`; [get_item_details.py L1933–1941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1933-L1941) `get_bin_details`

---

<a id="e-ctl-trade-275"></a>

### E-CTL-TRADE-275 · Repeat link update

`integration` · trigger `client` · applies to buying transactions · confidence high

The purchase form carries `auto_repeat`. Request a repeat reference change to the current document. Show success only for the success response and a failure alert otherwise. Skip without the link. Require write access to both Auto Repeat and the named target of the repeat’s reference type. Persist `reference_document` as the supplied name before reporting success.

**Conditions**

- The purchase form carries `auto_repeat`.

**Refused when**

- Lack of write access to the automation prevents changing its reference.
- Lack of write access to the target prevents linking it.

**Evidence** [buying.js L386–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L386-L409) `<module>`; [auto_repeat.py L643–648](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L643-L648) `update_reference`

---

<a id="e-ctl-trade-276"></a>

### E-CTL-TRADE-276 · Validate selected manufacturer part

`validation` · trigger `client` · applies to buying transactions · confidence high

On manufacturer selection fetch the part for that item and maker. Only a populated result changes the part field. Whenever `manufacturer_part_no` is populated query Item Manufacturer by item, maker and number. Blank parts are ignored. The lookup checks Item permission and takes one matching manufacturer part without explicit ordering.

**Conditions**

- On manufacturer selection fetch the part for that item and maker. Only a populated result changes the part field.

**Refused when**

- If the combination has no record, stop the edit and identify the invalid part number.
- Deny the lookup without permission for this item.

**Evidence** [buying.js L411–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L411-L456) `<module>`; [item_manufacturer.py L84–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L84-L86) `get_item_manufacturer_part_no`; [item_manufacturer.py L89–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L89-L94) `_get_item_manufacturer_part_no`

---

<a id="e-ctl-trade-277"></a>

### E-CTL-TRADE-277 · Accepted package picker

`calculation` · trigger `client` · applies to buying transactions · confidence high

Only an item with batch or serial tracking opens the picker. The user returns a selection. Copy tracking flags, mark acceptance and choose inward for positive quantity or outward otherwise. Store the package, disable direct fields, apply its populated warehouse and use negative absolute units on returns or positive otherwise. Set tracking flags and direction before selection. On confirmation default the divisor before rounding it, with no second fallback if it rounds to zero. Write through the model without rounding the quotient.

**Conditions**

- Only an item with batch or serial tracking opens the picker. The user returns a selection.

**Formula**

qty equals signed absolute `total_qty` divided by `conversion_factor` or one rounded at factor precision.

**Evidence** [buying.js L458–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L458-L499) `<module>`

---

<a id="e-ctl-trade-278"></a>

### E-CTL-TRADE-278 · Rejected package picker

`calculation` · trigger `client` · applies to buying transactions · confidence high

Only tracked items open the rejected selector. The user returns a selection. Copy tracking flags and mark rejection, outward on returns and inward otherwise. Store `rejected_serial_and_batch_bundle`, disable direct fields and use the returned rejection warehouse when present. Set tracking flags and direction before selection. On confirmation default the divisor before rounding it, with no second fallback if it rounds to zero. Write through the model without rounding the quotient.

**Conditions**

- Only tracked items open the rejected selector. The user returns a selection.

**Formula**

`rejected_qty` equals absolute `total_qty`, negated for returns, divided by the rounded `conversion_factor` defaulting to one.

**Evidence** [buying.js L501–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L501-L542) `<module>`

---

<a id="e-ctl-trade-279"></a>

### E-CTL-TRADE-279 · Link pending material requests

`calculation` · trigger `client` · applies to buying transactions · confidence high

The form requests pending purchase request lines for the item codes of all its rows. It walks the form rows in order and, for each row, the returned lines in returned order. A line is used only when its remaining quantity and the row's remaining quantity are both positive, the item codes match and the row has no `material_request_item` yet. The row is then linked to the request and request line, its quantity becomes the assigned units, `stock_qty` becomes those units times `conversion_factor`, and both remaining balances are reduced. Because the row now carries a link, it takes at most one request line. If units remain, a copy of the row is appended with the remainder and empty `material_request` and `material_request_item`, and the live iteration can then link that copy to a later line.

**Conditions**

- The row has no `material_request_item`.
- Both the row quantity and the request line quantity are greater than zero and the item codes are equal.

**Steps**

1. Consume matches in returned order. Set request links, deduct assigned units from both balances and update quantity and `stock_qty`. Announce assignments.
2. For a remainder append a copy of every row property, assign a new index, recompute remaining units and clear both request links. The live iteration can process appended rows. Refresh the item table.

**Refused when**

- An empty response stops linking and reports that there are no pending requests.

**Edge cases**

- The appended copy carries every property of the original row, including identity fields, before the new index, quantity and cleared request links are applied.
- A row that finds no matching line keeps its quantity and gets no link.

**Formula**

Assigned units equal min(row remainder, request remainder). Stock units equal assigned units × `conversion_factor`.

**Evidence** [buying.js L547–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L547-L605) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-280"></a>

### E-CTL-TRADE-280 · Default bill lookup

`defaulting` · trigger `client` · applies to buying transactions · confidence high

The item code is populated and the bill field equals an empty string. Request the default bill for each such row and assign the returned message on a response. Null and populated bill fields skip the call. Select at most one active, default, submitted BOM by item without explicit sorting. If missing and this is a variant, repeat for its template. No match returns null.

**Conditions**

- The item code is populated and the bill field equals an empty string.

**Evidence** [buying.js L607–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L607-L624) `<module>`; [get_item_details.py L2129–2143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2129-L2143) `get_default_bom`

---

<a id="e-ctl-trade-281"></a>

### E-CTL-TRADE-281 · Import bundle components

`automation` · trigger `client` · applies to Purchase Order, Material Request · confidence high

The draft action requires an enabled bundle and quantity defaulting to one. Request components with parent, supplier, company, currency, conversion, buying list and its currency and conversion, subcontract flag, transaction date or posting date and pricing-rule choice. On a successful populated response remove only a blank leading item. Append returned rows copying non-null fields except type, trigger `price_list_rate` where supported and refresh. Failed calls leave the table alone. An empty returned array also reaches the leading-row removal. With no dialog arguments there is no call.

**Conditions**

- The draft action requires an enabled bundle and quantity defaulting to one.

**Steps**

1. Request components with parent, supplier, company, currency, conversion, buying list and its currency and conversion, subcontract flag, transaction date or posting date and pricing-rule choice.
2. On a successful populated response remove only a blank leading item. Append returned rows copying non-null fields except type, trigger `price_list_rate` where supported and refresh. Failed calls leave the table alone.

**Evidence** [buying.js L141–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L141-L146) `<module>`; [buying.js L336–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L336-L345) `<module>`; [buying.js L626–711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L626-L711) `<module>`

---

<a id="e-ctl-trade-282"></a>

### E-CTL-TRADE-282 · Schedule picker lower bound

`validation` · trigger `client` · applies to buying transactions · confidence high

The form has a transaction date and the schedule date picker exists. Set its earliest selectable date to `transaction_date`. Without a transaction date the helper leaves the picker as it was.

**Conditions**

- The form has a transaction date and the schedule date picker exists.

**Evidence** [buying.js L712–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L712-L718) `<module>`

---

<a id="e-ctl-trade-283"></a>

### E-CTL-TRADE-283 · Sales form searches

`defaulting` · trigger `client` · applies to selling transactions · confidence high

After common setup use `contact_email` for mail and the sales stock unit setting for edits. Install queries on load. Filter shipping rules to Selling and company, projects by customer and company, selling lists to enabled and selling terms to active. Use dedicated customer, lead, contact, company contact, party address, dispatch, company address and dimension queries when supported.

**Conditions**

- After common setup use `contact_email` for mail and the sales stock unit setting for edits. Install queries on load.

**Settings**

- `allow_to_edit_stock_uom_qty_for_sales` governs editing.

**Evidence** [sales_common.js L9–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L9-L70) `<module>`

---

<a id="e-ctl-trade-284"></a>

### E-CTL-TRADE-284 · Sales item search

`defaulting` · trigger `client` · applies to selling transactions · confidence high

The form needs an items grid. With its item code field, search sale-enabled items excluding variant templates by company and customer, substituting `party_name` on customer quotations, and install the item tax query. Independently install the packed batch query when the packed grid and batch field exist.

**Conditions**

- The form has an items grid. Item and tax queries require its code field. The packed query requires its own batch field.

**Evidence** [sales_common.js L72–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L72-L108) `<module>`

---

<a id="e-ctl-trade-285"></a>

### E-CTL-TRADE-285 · Sales refresh and return labels

`state` · trigger `client` · applies to selling transactions · confidence high

Refresh establishes Customer links and shows the name only when populated and distinct. Price editing needs the field, containing grid and enabled default. Make `price_list_rate` editable if permitted. On return swap displayed source and target meanings of `set_warehouse` and `set_target_warehouse`. Restore them when clearing return, with the delivery-specific source wording. Values stay in their original fields.

**Conditions**

- Refresh establishes Customer links and shows the name only when populated and distinct. Price editing needs the field, containing grid and enabled default.

**Settings**

- The `editable_price_list_rate` default enables the grid price field.

**Evidence** [sales_common.js L110–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L110-L122) `<module>`; [sales_common.js L353–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L353-L374) `<module>`; [sales_common.js L609–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L609-L634) `<module>`

---

<a id="e-ctl-trade-286"></a>

### E-CTL-TRADE-286 · Company details on sales forms

`defaulting` · trigger `client` · applies to selling transactions · confidence high

The company is selected and the respective fields exist. Skip company contact replacement during initial loading. After common company handling request the address using the existing address or blank and a 2000 millisecond debounce. Assign returned address or blank. Otherwise applicable contact changes assign `default_sales_contact` or blank. Render a populated company address to plain text on a response and clear display on removal. The company lookup requires select access. Keep an existing enabled address linked to that company. Otherwise choose the first maximum of the primary flag without explicit tie ordering. An empty result gives no address.

**Conditions**

- The company is selected and the respective fields exist. Skip company contact replacement during initial loading.

**Settings**

- Company.`default_sales_contact` supplies the contact.

**Refused when**

- The address request fails if the user cannot select the named company.

**Evidence** [sales_common.js L124–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L124-L172) `<module>`; [sales_common.js L455–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L455-L474) `<module>`; [company.py L1171–1199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1171-L1199) `get_default_company_address`

---

<a id="e-ctl-trade-287"></a>

### E-CTL-TRADE-287 · Customer change and taxes

`defaulting` · trigger `client` · applies to selling transactions · confidence high

Customer selection requests party details and reapplies the price list on completion. Render billing and shipping selections and request tax reassessment using both, identifying the changed one. Dispatch changes render only their display.

**Conditions**

- Customer selection requests party details and reapplies the price list on completion.

**Evidence** [sales_common.js L174–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L174-L203) `<module>`

---

<a id="e-ctl-trade-288"></a>

### E-CTL-TRADE-288 · Partner, campaign and list repricing

`defaulting` · trigger `client` · applies to selling transactions · confidence medium

Changing the sales partner reapplies pricing rules, and so does the handler named `campaign`. If the form has a `commission_rate` field, a partner change then fetches the partner's commission rate, using zero when the partner is cleared. The rate is applied only if the selected partner is still the same when the answer arrives, after which the commission is recalculated. Changing the selling price list reapplies the list and refreshes the currency labels. The rate lookup requires select permission on the named Sales Partner and returns its numeric commission rate.

**Conditions**

- The commission part runs only on forms with a `commission_rate` field.

**Refused when**

- Without select access to the Sales Partner the lookup is denied.

**Edge cases**

- The pricing request sends the campaign from the field `utm_campaign`, while this handler is bound to the name `campaign`. No field of that name was found on the sales transaction definitions, so editing `utm_campaign` does not by itself run this repricing.

**Open questions**

- Whether a customisation adds a field named `campaign` cannot be told from the code.

**Evidence** [sales_common.js L205–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L205-L232) `<module>`; [sales_partner.py L133–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L133-L136) `get_commission_rate`; [transaction.js L2364–2397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2364-L2397) `<module>`

---

<a id="e-ctl-trade-289"></a>

### E-CTL-TRADE-289 · Sales discounts and coupon resets

`state` · trigger `client` · applies to selling transactions · confidence high

On sales forms, editing an item row's discount percentage sets the row's discount amount to zero and reapplies the discount from the percentage. Editing an item row's discount amount sets the percentage to zero and reapplies from the amount. The same handler name fires for the header discount field, in which case the row name equals the document name and nothing is done here. A coupon change sets the document `discount_amount` and `additional_discount_percentage` to zero. This sales coupon handler replaces the common one of [E-CTL-TRADE-374](/kb/rules/e-ctl-trade-4/#e-ctl-trade-374), so on sales forms a coupon change does not itself remove and reapply pricing rules.

**Conditions**

- The form uses the selling controller.
- The amount handler does nothing when the row name equals the document name.

**Evidence** [sales_common.js L234–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L234-L248) `<module>`; [sales_common.js L604–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L604-L607) `<module>`; [transaction.js L3462–3474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3462-L3474) `<module>`

---

<a id="e-ctl-trade-290"></a>

### E-CTL-TRADE-290 · Commission editor

`calculation` · trigger `client` · applies to selling transactions · confidence high

A percentage change requests commission calculation only when the field exists and docstatus differs from one. A total edit requires a nonzero rounded eligible amount to infer a rate. Clamp invalid percentages to the nearest endpoint and stop. For valid rates sum `base_net_amount` only on items granting commission and round commission at `total_commission` precision. For an edited total first round total and basis and solve for `commission_rate`. The same commission calculation also runs after every browser totals calculation on quotations, sales orders, delivery notes and sales invoices.

**Conditions**

- A percentage change requests commission calculation only when the field exists and docstatus differs from one. A total edit requires a nonzero rounded eligible amount to infer a rate.

**Refused when**

- A percentage below 0 or above 100 is corrected and an error identifies the permitted range.

**Formula**

Commission equals round(eligible amount × percentage / 100). Reverse percentage equals rounded total × 100 / rounded basis.

**Evidence** [sales_common.js L250–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L250-L267) `<module>`; [sales_common.js L376–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L376-L403) `<module>`; [taxes_and_totals.js L72–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L72-L76) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-291"></a>

### E-CTL-TRADE-291 · Salesperson preview

`calculation` · trigger `client` · applies to selling transactions · confidence high

On a sales team row, a nonzero `allocated_percentage` edit rounds the percentage to its precision, sets `allocated_amount` to the eligible commission amount times that percentage divided by 100 at the amount's precision, and recalculates `incentives` as the allocated amount times `commission_rate` divided by 100 at incentive precision. Choosing a sales person fetches that person's commission rate, or zero when cleared, ignores the answer if the row's sales person has changed meanwhile, writes the rate and recalculates the incentive. A zero percentage edit changes nothing. The rate lookup requires select permission on the named Sales Person. A separate loop meant to refresh all team allocations after totals reads `sales_team` from the document type string instead of the document, so it never processes any row.

**Conditions**

- The allocation edit path needs a nonzero `allocated_percentage`.
- After totals on quotations, sales orders, delivery notes and sales invoices the all-rows loop is called.

**Refused when**

- Without select access to the Sales Person the lookup is denied.

**Edge cases**

- Because the all-rows loop finds nothing, a change in the document amounts does not refresh the previewed `allocated_amount` or `incentives` of existing team rows in the browser.

**Formula**

Allocation equals round(eligible amount × share / 100). Incentive equals round(`allocated_amount` × `commission_rate` / 100).

**Evidence** [sales_common.js L269–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L269-L307) `<module>`; [sales_common.js L405–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L405-L424) `<module>`; [sales_person.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L154-L157) `get_commission_rate`; [taxes_and_totals.js L72–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L72-L76) `<module>`

---

<a id="e-ctl-trade-292"></a>

### E-CTL-TRADE-292 · Propagate a sales warehouse

`defaulting` · trigger `client` · applies to selling transactions · confidence high

Warehouse edits on standalone draft returns clear `incoming_rate`. A coded row with a warehouse on sales invoices, deliveries, orders or quotations requests bin data including descendants. For nonpacked rows propagate the selected location to packed rows whose `parent_detail_docname` equals the row name or consists entirely of digits matching its numeric index. Other components retain their locations. The browser bin call needs Item select permission and warehouse user access. Its sums and null handling follow [E-CTL-TRADE-162](/kb/rules/e-ctl-trade-2/#e-ctl-trade-162).

**Conditions**

- Warehouse edits on standalone draft returns clear `incoming_rate`. A coded row with a warehouse on sales invoices, deliveries, orders or quotations requests bin data including descendants.

**Refused when**

- Deny the bin query without Item select access.
- Deny the query when the selected warehouse is outside user permissions.

**Evidence** [sales_common.js L309–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L309-L351) `<module>`; [get_item_details.py L1933–1941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1933-L1941) `get_bin_details`

---

<a id="e-ctl-trade-293"></a>

### E-CTL-TRADE-293 · Packing list guidance

`defaulting` · trigger `client` · applies to selling transactions · confidence high

The form has a packing section. Show it only when `packed_items` is nonempty. For deliveries and sales invoices explain component tracking and common location and batch entry while populated. Clear the help when empty.

**Conditions**

- The form has a packing section.

**Evidence** [sales_common.js L426–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L426-L453) `<module>`

---

<a id="e-ctl-trade-294"></a>

### E-CTL-TRADE-294 · Pick sales tracking

`calculation` · trigger `client` · applies to selling transactions · confidence high

The item tracks serials or batches and the user confirms the selector. Set tracking flags and use outward for positive quantity and inward otherwise. Save the selected bundle, disable direct fields and copy `avg_rate` to `incoming_rate`. Use absolute units negated for returns. Set tracking flags and direction before selection. On confirmation default the divisor before rounding it, with no second fallback if it rounds to zero. Write through the model without rounding the quotient. Leave the warehouse unchanged.

**Conditions**

- The item tracks serials or batches and the user confirms the selector.

**Formula**

qty equals signed absolute `total_qty` divided by `conversion_factor` defaulted to one and rounded at factor precision.

**Evidence** [sales_common.js L484–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L484-L522) `<module>`

---

<a id="e-ctl-trade-295"></a>

### E-CTL-TRADE-295 · Sales repeat reference

`integration` · trigger `client` · applies to selling transactions · confidence high

The transaction has `auto_repeat`. Request the automation service to point the repeat record at the current document. A success response gives a green alert and other responses show failure. Require write access to both Auto Repeat and the named target of the repeat’s reference type. Persist `reference_document` as the supplied name before reporting success.

**Conditions**

- The transaction has `auto_repeat`.

**Refused when**

- Lack of write access to the automation prevents changing its reference.
- Lack of write access to the target prevents linking it.

**Evidence** [sales_common.js L524–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L524-L547) `<module>`; [auto_repeat.py L643–648](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L643-L648) `update_reference`

---

<a id="e-ctl-trade-296"></a>

### E-CTL-TRADE-296 · Sales project and cost center

`defaulting` · trigger `client` · applies to selling transactions · confidence high

Project propagation requires a nonempty header or edited row project. Cost center retrieval requires a header project on a delivery, sales invoice or order. Copy the edited project only to rows without one, using the header when child context is incomplete. On a successful populated cost center response overwrite every item's `cost_center` and notify, even on rows with different projects. The lookup requires select permission on the named Project and returns its cost center.

**Conditions**

- Project propagation requires a nonempty header or edited row project. Cost center retrieval requires a header project on a delivery, sales invoice or order.

**Refused when**

- Without select access to the Project the lookup is denied.

**Evidence** [sales_common.js L549–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L549-L602) `<module>`; [project.py L599–601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L599-L601) `get_cost_center_name`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-297"></a>

### E-CTL-TRADE-297 · Record a lost enquiry

`state` · trigger `client` · applies to Opportunity, Quotation · confidence high

The loss dialog requires a reason selection using Opportunity Lost Reason Detail on opportunities and Quotation Lost Reason Detail otherwise. Collect optional competitors and detail text. Call `declare_enquiry_lost` with selected reasons, competitor rows defaulting to an empty list and the detailed reason. Hide the dialog and reload the document in the callback.

**Conditions**

- The loss dialog requires a reason selection using Opportunity Lost Reason Detail on opportunities and Quotation Lost Reason Detail otherwise.

**Evidence** [sales_common.js L639–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L639-L695) `<module>`

---

<a id="e-ctl-trade-298"></a>

### E-CTL-TRADE-298 · Inspection direction and eligible stock rows

`defaulting` · trigger `client` · applies to Stock Entry, Quality Inspection · confidence high

Exclude rows with an inspection. For Manufacture, Repack and Disassemble also exclude `secondary_item_type` or `valuation_type` rows. Purchase invoices and purchase or subcontracting receipts are incoming. For Stock Entry treat Manufacture as incoming and inspect finished rows only. Incoming Material Receipt, Repack, Receive from Customer and Subcontracting Return require `t_warehouse`. Outgoing Material Issue, Material Transfer, Material Transfer for Manufacture, Send to Subcontractor, Subcontracting Delivery and Disassemble require `s_warehouse` distinct from target. Other stock purposes do not qualify. Other document types default outgoing and unlinked non-stock-entry rows pass.

**Conditions**

- Exclude rows with an inspection. For Manufacture, Repack and Disassemble also exclude `secondary_item_type` or `valuation_type` rows.

**Steps**

1. Purchase invoices and purchase or subcontracting receipts are incoming. For Stock Entry treat Manufacture as incoming and inspect finished rows only. Incoming Material Receipt, Repack, Receive from Customer and Subcontracting Return require `t_warehouse`.
2. Outgoing Material Issue, Material Transfer, Material Transfer for Manufacture, Send to Subcontractor, Subcontracting Delivery and Disassemble require `s_warehouse` distinct from target. Other stock purposes do not qualify. Other document types default outgoing and unlinked non-stock-entry rows pass.

**Evidence** [transaction.js L7–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L7-L35) `<module>`; [transaction.js L3212–3229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3212-L3229) `<module>`

---

<a id="e-ctl-trade-299"></a>

### E-CTL-TRADE-299 · Tracking and new row defaults

`defaulting` · trigger `client` · applies to all transactions · confidence high

During setup initialize scanning, initially hide tracking selection and exclude Serial and Batch Bundle from bulk cancellation. New rows inherit only missing warehouses. Copy warehouse, target and source from their populated header defaults and request dimensions from the first row. For added rows and rows on a new form, enable direct fields on drafts when supported and the user default equals one. Disabling them clears serial, batch and rejected serial values. Apply the requested stock editing flag to the stock quantity grid when returned. Request each configured dimension from the first item only with table metadata and available accounting dimensions.

**Conditions**

- During setup initialize scanning, initially hide tracking selection and exclude Serial and Batch Bundle from bulk cancellation. New rows inherit only missing warehouses.

**Settings**

- User default `use_serial_batch_fields` selects direct entry.

**Evidence** [transaction.js L37–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L37-L46) `<module>`; [transaction.js L205–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L205-L230) `<module>`; [transaction.js L355–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L355-L389) `<module>`; [dimension_tree_filter.js L112–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/dimension_tree_filter.js#L112-L119) `<module>`

---

<a id="e-ctl-trade-300"></a>

### E-CTL-TRADE-300 · Interpret a manual rate

`calculation` · trigger `client` · applies to all transactions · confidence high

Round rate, list rate, margin and both discount inputs on rate edits. A populated list price and no blanket rate enable comparison. Start with list price, adding a fixed margin or multiplying by one plus percentage divided by 100, rounding adjusted price at rate precision. Convert a nonzero percentage discount to rounded amount. If rounded adjusted price less discount differs from the edit, treat a rate above list as an Amount margin rounded to margin precision and remove discounts. Otherwise clear margin and percentage and set rounded discount to list minus rate. Without comparison clear margin, adjusted rate and discounts. Update company-currency margin price, gross profit, totals and stock-unit price. An absent margin type uses the rounded list value unchanged. On a mismatch above list store entered rate as the adjusted price, otherwise store list price. Equality retains the existing adjustments after input rounding and percentage handling. For `rate_with_margin` round at its own precision before multiplying by the document conversion rate, then round the company value to its own precision. Apply [E-CTL-TRADE-451](/kb/rules/e-ctl-trade-4/#e-ctl-trade-451) and [E-CTL-TRADE-452](/kb/rules/e-ctl-trade-4/#e-ctl-trade-452).

**Conditions**

- Round rate, list rate, margin and both discount inputs on rate edits. A populated list price and no blanket rate enable comparison.

**Steps**

1. Start with list price, adding a fixed margin or multiplying by one plus percentage divided by 100, rounding adjusted price at rate precision. Convert a nonzero percentage discount to rounded amount.
2. If rounded adjusted price less discount differs from the edit, treat a rate above list as an Amount margin rounded to margin precision and remove discounts. Otherwise clear margin and percentage and set rounded discount to list minus rate.
3. Without comparison clear margin, adjusted rate and discounts. Update company-currency margin price, gross profit, totals and stock-unit price.

**Formula**

Expected rate equals round(adjusted list price minus `discount_amount`, rate precision).

**Evidence** [transaction.js L47–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L47-L104) `<module>`; [transaction.js L3637–3645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3637-L3645) `<module>`; [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `<module>`; [transaction.js L1942–1949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1942-L1949) `<module>`; [transaction.js L2952–2963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2952-L2963) `<module>`

---

<a id="e-ctl-trade-301"></a>

### E-CTL-TRADE-301 · Price-dependent tax lookup

`defaulting` · trigger `client` · applies to all transactions · confidence high

A rate edit leaves both item code and rate populated. Request the item tax template using company, base net rate, category, current template and posting, bill and transaction dates. Set the returned template. A zero rate skips the request. Use the model setter even for an empty reply, without checking whether a newer edit has superseded the original rate.

**Conditions**

- A rate edit leaves both item code and rate populated.

**Evidence** [transaction.js L105–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L105-L127) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-302"></a>

### E-CTL-TRADE-302 · Tax and document discount events

`state` · trigger `client` · applies to all transactions · confidence high

Changing a tax rate rebuilds item tax rates. Tax amount and row reference edits recalculate totals. Print inclusion also updates labels. Changing discount basis clears mapped item allocations unless the new basis is Net Total. Reapply a populated additional percentage or recalculate totals. Editing discount amount refreshes labels, zeros mapped allocations and clears additional percentage unless the percentage handler is active. Then recompute totals.

**Conditions**

- Changing a tax rate rebuilds item tax rates. Tax amount and row reference edits recalculate totals. Print inclusion also updates labels.

**Steps**

1. Changing discount basis clears mapped item allocations unless the new basis is Net Total. Reapply a populated additional percentage or recalculate totals.
2. Editing discount amount refreshes labels, zeros mapped allocations and clears additional percentage unless the percentage handler is active. Then recompute totals.

**Evidence** [transaction.js L129–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L129-L156) `<module>`; [transaction.js L185–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L185-L194) `<module>`; [taxes_and_totals.js L185–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L185-L189) `<module>`

---

<a id="e-ctl-trade-303"></a>

### E-CTL-TRADE-303 · Additional percentage discount

`calculation` · trigger `client` · applies to all transactions · confidence high

An additional percentage edit requires `apply_discount_on`. Mark the percentage-driven change. For nonzero percentage clear mapped discounts, and if a discount amount already exists zero it and recompute totals first. Read the normalized basis field and set the rounded discount, then release the flag after the write resolves.

**Conditions**

- An additional percentage edit requires `apply_discount_on`.

**Refused when**

- If the basis is missing, request a discount basis and stop the calculation.

**Formula**

`discount_amount` equals round(selected total × `additional_discount_percentage` / 100, discount precision).

**Evidence** [transaction.js L158–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L158-L183) `<module>`

---

<a id="e-ctl-trade-304"></a>

### E-CTL-TRADE-304 · Withholding preview

`calculation` · trigger `client` · applies to Tax Withholding Entry · confidence high

A `taxable_amount` or `tax_rate` change has an existing draft row. Calculate immediately with the cached category rounding choice. With a category retrieve `round_off_tax_amount` again, update the cache and repeat the calculation only if that flag changed. Skip rows no longer in draft.

**Conditions**

- A `taxable_amount` or `tax_rate` change has an existing draft row.

**Settings**

- Tax Withholding Category.`round_off_tax_amount` selects whole amounts.

**Formula**

`withholding_amount` equals round(`taxable_amount` × `tax_rate` / 100, zero places for rounding categories or `withholding_amount` precision otherwise).

**Evidence** [transaction.js L196–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L196-L203) `<module>`; [transaction.js L766–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L766-L768) `<module>`; [utils.js L596–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L596-L629) `<module>`

---

<a id="e-ctl-trade-305"></a>

### E-CTL-TRADE-305 · Common link filters

`defaulting` · trigger `client` · applies to all transactions · confidence high

Install each picker only for an available field. Limit bundles to uncancelled records for the item and voucher type with this voucher number or blank. Use item-specific units and delegate batch search. Restrict recurring print formats to document type and return sources to submitted non-returns for company and any selected supported customer or supplier. Limit expense accounts to company profit and loss leaves and tax templates to company records outside cancellation. With the Stock Settings unit restriction, an inaccessible or missing item gives no units. Filter the permitted units of [E-CTL-TRADE-381](/kb/rules/e-ctl-trade-4/#e-ctl-trade-381) by case-insensitive text and return unit-factor pairs in the requested slice. Otherwise return the requested page of enabled, permitted unit names matching the text.

**Conditions**

- Install each picker only for an available field.

**Settings**

- Stock Settings `allow_uom_with_conversion_rate_defined_in_item` restricts the unit list.

**Evidence** [transaction.js L232–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L232-L263) `<module>`; [transaction.js L283–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L283-L317) `<module>`; [transaction.js L343–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L343-L352) `<module>`; [queries.py L1268–1287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1268-L1287) `get_item_uom_query`

---

<a id="e-ctl-trade-306"></a>

### E-CTL-TRADE-306 · Schedule startup and blanket lookup

`defaulting` · trigger `client` · applies to all transactions · confidence high

During setup trigger the payment template only if the form’s own `docstatus` is below 2, both payment controls exist, the template is selected and the schedule has no rows. An undefined form property fails this comparison even for a draft document. Bind tax removal to totals and item removal to totals followed by summing remaining row weights and applying any shipping rule, each only for an existing table. With `pricing_rules` metadata show applied rules in green and others in red. Only when the grid supports `blanket_order` query by company, currency, item and quotation target. Use Selling and customer or `party_name` for Sales Order and Quotation, otherwise Purchasing and supplier.

**Conditions**

- Schedule initialization needs form status below 2, both fields, a selected template and empty schedule.
- Removal bindings require the respective tables. The formatter needs pricing metadata and blanket search needs its grid field.

**Open questions**

- No assignment of a `docstatus` property on the form object was found in the framework form code, so the startup trigger of the payment terms template may never fire; this was not confirmed by running it.

**Evidence** [transaction.js L265–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L265-L281) `<module>`; [transaction.js L319–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L319-L341) `<module>`; [transaction.js L1987–2002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1987-L2002) `<module>`; [transaction.js L1672–1685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1672-L1685) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-ctl-trade-307"></a>

### E-CTL-TRADE-307 · Common form lifecycle

`defaulting` · trigger `client` · applies to all transactions · confidence high

Set party details on load and refresh. Only a local document receives initial defaults. Trigger internal warehouse selection. Fill supported empty currency and price list currency with user currency, status with Draft and subcontract flag with zero. Trigger company only for a selected company outside amendments. Refresh saves currency, schedule basis and numeric rate for change detection, sets up labels, naming, company display, SMS, inspection, item presence, route options and tracking controls. The common return handler clears `return_against` when return is turned off. Loading and refreshing record the current party marker only. Prefer customer outside Purchase Order or the named party on Quotation or Opportunity, otherwise supplier. The selling override for return changes only relabels warehouses and does not call the common return handler.

**Conditions**

- Set party details on load and refresh. Only a local document receives initial defaults.

**Steps**

1. Trigger internal warehouse selection. Fill supported empty currency and price list currency with user currency, status with Draft and subcontract flag with zero. Trigger company only for a selected company outside amendments.
2. Refresh saves currency, schedule basis and numeric rate for change detection, sets up labels, naming, company display, SMS, inspection, item presence, route options and tracking controls. The common return handler clears `return_against` when return is turned off.

**Settings**

- User currency supplies both initial currencies.

**Evidence** [transaction.js L391–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L391-L424) `<module>`; [transaction.js L661–679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L661-L679) `<module>`; [party.js L155–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L155-L160) `<module>`; [party.js L426–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L426-L430) `<module>`; [sales_common.js L609–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L609-L634) `<module>`

---

<a id="e-ctl-trade-308"></a>

### E-CTL-TRADE-308 · Inspection creation and linking

`permission` · trigger `client` · applies to Quality Inspection · confidence high

Enable inspection setup for deliveries, sales invoices, purchase receipts and invoices and subcontracting receipts. The action needs a saved document, draft or `allow_to_make_qc_after_submission`, create permission and stock updating for invoices. Offer creation under those conditions. Independently restrict the item lookup to status below 2, direction, document name, item and row. For a saved reference prefill direction, type, name, row, item, description, first newline-delimited serial and batch. New forms pass no route defaults.

**Conditions**

- Enable inspection setup for deliveries, sales invoices, purchase receipts and invoices and subcontracting receipts. The action needs a saved document, draft or `allow_to_make_qc_after_submission`, create permission and stock updating for invoices.

**Evidence** [transaction.js L426–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L426-L489) `<module>`

---

<a id="e-ctl-trade-309"></a>

### E-CTL-TRADE-309 · Payment request direction

`integration` · trigger `client` · applies to Payment Request · confidence high

The ordinary payment request action uses the current transaction and `contact_email`. Sales orders and sales invoices produce inward customer requests. Other types request outward supplier payment. Include the appropriate party identifier and display name. Synchronize and open the returned form only on success.

**Conditions**

- The ordinary payment request action uses the current transaction and `contact_email`.

**Evidence** [transaction.js L491–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L491-L516) `<module>`

---

<a id="e-ctl-trade-310"></a>

### E-CTL-TRADE-310 · Payment request installments

`integration` · trigger `client` · applies to Payment Request · confidence high

Available schedules must exist and `fetch_payment_schedule_in_payment_request` must be enabled. Otherwise create an ordinary request. Preselect every schedule in document currency. Allow selection without adding, deleting or editing rows. Submit the checked rows with reference type and form document name, contact, and inward customer details for sales orders or sales invoices or outward supplier details otherwise. Synchronize and open the request. Read schedules before checking the setting. Require permission on the reference and preserve schedule order. No schedule or any Payment Entry below cancellation linked by reference name alone suppresses the list. Otherwise exclude schedule IDs on Payment Requests for that name below cancellation in Draft, Requested, Initiated, Partially Paid, Payment Ordered or Paid state. The existence check takes one entry without ordering.

**Conditions**

- Available schedules must exist and `fetch_payment_schedule_in_payment_request` must be enabled. Otherwise create an ordinary request.

**Steps**

1. Preselect every schedule in document currency. Allow selection without adding, deleting or editing rows.
2. Submit the checked rows with reference type and form document name, contact, and inward customer details for sales orders or sales invoices or outward supplier details otherwise. Synchronize and open the request.

**Settings**

- Accounts Settings.`fetch_payment_schedule_in_payment_request` enables installment selection.

**Refused when**

- If no row is checked, warn that a schedule must be selected and keep the dialog open.
- The schedule query denies access without permission to read the referenced document.

**Evidence** [transaction.js L517–639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L517-L639) `<module>`; [payment_request.py L1492–1505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1492-L1505) `get_available_payment_schedules`; [payment_request.py L1508–1530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1508-L1530) `get_existing_payment_references`; [payment_request.py L1037–1052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1037-L1052) `get_existing_payment_entry`

---

<a id="e-ctl-trade-311"></a>

### E-CTL-TRADE-311 · Default tax loading

`defaulting` · trigger `client` · applies to all transactions · confidence high

After rendering a local document without taxes or mapping load, request defaults after outstanding calls. Otherwise for local non-POS records with company and items schedule totals. Enable multiple item entry when item codes exist. Skip default retrieval for linked returns, manually populated taxes without a template and missing template fields. Request defaults with template type, existing template or blank and company using 2000 millisecond debounce. Set a returned template silently and assign returned taxes, then refresh labels and totals. The multiple-entry switch checks item code metadata independently of row presence. The separate selector setup returns immediately.

**Conditions**

- After rendering a local document without taxes or mapping load, request defaults after outstanding calls. Otherwise for local non-POS records with company and items schedule totals. Enable multiple item entry when item codes exist.

**Evidence** [transaction.js L640–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L640-L659) `<module>`; [transaction.js L703–749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L703-L749) `<module>`; [transaction.js L2965–2972](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2965-L2972) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-312"></a>

### E-CTL-TRADE-312 · Barcode and item presence

`defaulting` · trigger `client` · applies to all transactions · confidence high

Scanning resets the dialog marker. Manual barcode entry requires a populated barcode and no scanner-origin flag. Invoke the scanner for scans or resolve a manual barcode and set returned code and quantity one. The `has_items` indicator tests only the first row's quantity and code in a nonempty table.

**Conditions**

- Scanning resets the dialog marker. Manual barcode entry requires a populated barcode and no scanner-origin flag.

**Evidence** [transaction.js L681–701](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L681-L701) `<module>`

---

<a id="e-ctl-trade-313"></a>

### E-CTL-TRADE-313 · SMS availability

`permission` · trigger `client` · applies to all transactions · confidence high

The gateway is enabled, the document is submitted, its status is outside Lost, Stopped and Closed, and its type is neither Purchase Invoice nor BOM. Offer the SMS manager for this document. Otherwise omit the menu action.

**Conditions**

- The gateway is enabled, the document is submitted, its status is outside Lost, Stopped and Closed, and its type is neither Purchase Invoice nor BOM.

**Settings**

- The boot flag `sms_gateway_enabled` controls availability.

**Evidence** [transaction.js L751–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L751-L764) `<module>`; [transaction.js L770–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L770-L772) `<module>`

---

<a id="e-ctl-trade-314"></a>

### E-CTL-TRADE-314 · Item selection mode

`integration` · trigger `client` · applies to all transactions · confidence high

Every item code change resets the dialog marker. When legacy reactivity is off call `process_item_selection` with row index, `reset_item_details` true and parent field. On success refresh fields and consider batch selection. Otherwise run the browser selection path. Failure of the server request does not fall back to legacy processing.

**Conditions**

- Every item code change resets the dialog marker.

**Settings**

- System default `use_legacy_js_reactivity` selects browser processing.

**Evidence** [transaction.js L774–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L774-L800) `<module>`

---

<a id="e-ctl-trade-315"></a>

### E-CTL-TRADE-315 · Legacy item prerequisites

`validation` · trigger `client` · applies to all transactions · confidence high

Legacy selection first resets weight, weight unit, unit, factor and barcode. A nonzero mapped discount is dropped and header discount cleared if it was the last. Continue only for a code or serial. Require supported company and customer fields unless `ignore_company_party_validation` applies or the document is a purchase order or invoice. A valid row clears prior pricing rules. The resets set unit weight and factor to zero, weight unit to blank and unit and barcode to null. They precede even the empty code and serial exit.

**Conditions**

- Legacy selection first resets weight, weight unit, unit, factor and barcode. A nonzero mapped discount is dropped and header discount cleared if it was the last.

**Refused when**

- For each missing required value identify the prerequisite for item lookup and remove the invalid grid row.

**Evidence** [transaction.js L802–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L802-L819) `<module>`; [transaction.js L2705–2731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2705-L2731) `<module>`; [taxes_and_totals.js L176–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L176-L183) `<module>`

---

<a id="e-ctl-trade-316"></a>

### E-CTL-TRADE-316 · Legacy item context

`integration` · trigger `client` · applies to all transactions · confidence high

A code or serial passed company and party checks. Send the document and child identity, code, barcode, tracking fields and bundle, warehouses, customer or party name, quotation target, supplier, company, order and internal flags. Include currencies and conversions, selling list before buying list, invoice-only stock update, POS profile only in POS mode, return and subcontract flags, pricing and blanket choices. Include row or header project, quantity or one, rates, stock units, weight, manufacturer, cost center and tax context. The request carries cleared barcode, unit, factor and weight values. It sends the row rate as `net_rate` and the existing `base_net_rate` separately.

**Conditions**

- A code or serial passed company and party checks.

**Evidence** [transaction.js L802–805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L802-L805) `<module>`; [transaction.js L814–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L814-L874) `<module>`

---

<a id="e-ctl-trade-317"></a>

### E-CTL-TRADE-317 · Legacy item response

`automation` · trigger `client` · applies to all transactions · confidence high

An item details call succeeded. For supported draft rows apply direct tracking when absent and the user preference is one. Import tax rates and any free items. Prefer enabled internal valuation to list-rate handling and recalculate totals for internal parties. Toggle conversion editing, consider tracking, refresh conversion without fetching prices, remove obsolete rule effects and propagate requested cross-item rules. Only the internal setting request is awaited before deciding whether to trigger list pricing. The valuation response itself can arrive later. The cross-item call passes a single literal key containing the row.

**Conditions**

- An item details call succeeded.

**Steps**

1. For supported draft rows apply direct tracking when absent and the user preference is one. Import tax rates and any free items. Prefer enabled internal valuation to list-rate handling and recalculate totals for internal parties.
2. Toggle conversion editing, consider tracking, refresh conversion without fetching prices, remove obsolete rule effects and propagate requested cross-item rules.

**Evidence** [transaction.js L876–922](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L876-L922) `<module>`; [transaction.js L1041–1058](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1041-L1058) `<module>`; [transaction.js L1080–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1080-L1099) `<module>`

---

<a id="e-ctl-trade-318"></a>

### E-CTL-TRADE-318 · Automatic tracking prompt

`defaulting` · trigger `client` · applies to all transactions · confidence high

A coded item is on a purchase receipt, delivery or stock-updating sales or purchase invoice and direct entry is not exactly one. Outside scanner handling load tracking flags, unhide the selector for tracked items and suppress untracked items. Apply the system disable switch. Open only when eligible, visible and no prior dialog marker. Clear batch for dual tracking and set the marker. The alternative clears the marker. Scanner-origin calls skip the tracking flag read without explicitly resetting eligibility. The visibility flag therefore still matters.

**Conditions**

- A coded item is on a purchase receipt, delivery or stock-updating sales or purchase invoice and direct entry is not exactly one.

**Steps**

1. Outside scanner handling load tracking flags, unhide the selector for tracked items and suppress untracked items. Apply the system disable switch.
2. Open only when eligible, visible and no prior dialog marker. Clear batch for dual tracking and set the marker. The alternative clears the marker.

**Settings**

- System default `disable_serial_no_and_batch_selector` suppresses automatic selection.

**Edge cases**

- The caller supplies quantity, warehouse and repricing callbacks, but the displayed selector implementation never invokes that argument.

**Evidence** [transaction.js L924–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L924-L989) `<module>`; [transaction.js L3570–3584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3570-L3584) `<module>`

---

<a id="e-ctl-trade-319"></a>

### E-CTL-TRADE-319 · Price and margin recalculation

`calculation` · trigger `client` · applies to all transactions · confidence high

List-rate edits round list and percentage. A truthy child type selects pricing by the comma expression. Margin edits also request pricing. Clearing margin type zeroes its value. Use list rate unless an order on either side or a quotation has `blanket_order_rate`, then multiply it by `conversion_factor` or one. Apply percentage margin multiplicatively or add a flat margin and round at `rate_with_margin` precision. Recompute a nonzero percentage discount at discount precision. Subtract any discount and round at rate precision. A false child type instead discounts the list directly by percentage. List edits refresh profit and totals even if rate stays unchanged. A missing numeric margin contributes zero. Invoke the rate model setter for calculated pricing. Margin amount and populated margin type edits recalculate totals and refresh fields. Clearing the type invokes a model write of zero instead.

**Conditions**

- List-rate edits round list and percentage. A truthy child type selects pricing by the comma expression. Margin edits also request pricing. Clearing margin type zeroes its value.

**Steps**

1. Use list rate unless an order on either side or a quotation has `blanket_order_rate`, then multiply it by `conversion_factor` or one. Apply percentage margin multiplicatively or add a flat margin and round at `rate_with_margin` precision. Recompute a nonzero percentage discount at discount precision. Subtract any discount and round at rate precision.
2. A false child type instead discounts the list directly by percentage. List edits refresh profit and totals even if rate stays unchanged.

**Edge cases**

- The margin number is added as a flat amount whenever the margin type is anything other than Percentage, including when the margin type is empty.

**Porting notes**

- The comma operator discards the membership result if evaluation succeeds.

**Formula**

Percentage multiplier equals one plus margin / 100. Percentage discount equals rounded adjusted price × `discount_percentage` / 100.

**Evidence** [transaction.js L991–1019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L991-L1019) `<module>`; [transaction.js L1021–1039](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1021-L1039) `<module>`; [taxes_and_totals.js L16–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L16-L48) `<module>`

---

<a id="e-ctl-trade-320"></a>

### E-CTL-TRADE-320 · Asynchronous internal valuation

`calculation` · trigger `client` · applies to all transactions · confidence high

An internal customer or supplier and the Accounts Settings valuation switch are required. Request valuation for the posting or transaction date and time. Use `from_warehouse` on purchase invoices and receipts and warehouse otherwise. Send serial, batch, item, voucher type, company and zero allowance. Negate converted quantity only for a non-return internal customer. Only accept the newest request per row. Also discard an internal customer response if converted quantity changed. Set rate using the current factor. Here the public service defaults both missing-cost refusal and fallbacks on. The request passes `allow_zero_valuation_rate`, whereas the fallback reads `allow_zero_valuation`. The browser supplies no bundle or voucher number.

**Conditions**

- An internal customer or supplier and the Accounts Settings valuation switch are required.

**Steps**

1. Request valuation for the posting or transaction date and time. Use `from_warehouse` on purchase invoices and receipts and warehouse otherwise. Send serial, batch, item, voucher type, company and zero allowance. Negate converted quantity only for a non-return internal customer.
2. Only accept the newest request per row. Also discard an internal customer response if converted quantity changed. Set rate using the current factor.

**Settings**

- Accounts Settings.`fetch_valuation_rate_for_internal_transaction` enables this lookup.

**Formula**

Request magnitude uses qty × `conversion_factor`. Row rate equals returned stock rate × `conversion_factor`.

**Evidence** [transaction.js L1041–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1041-L1099) `<module>`; [utils.py L376–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L376-L412) `get_incoming_rate`; [utils.py L511–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L511-L554) `_get_incoming_rate`

---

<a id="e-ctl-trade-321"></a>

### E-CTL-TRADE-321 · Serial text quantity

`calculation` · trigger `client` · applies to all transactions · confidence high

Skip Purchase Receipt Item Supplied. A serial string enables direct fields. Without item code trigger item lookup. Otherwise replace commas with newlines and default the factor to one if absent with no unit or the stock unit. With a factor outside returns schedule counting after 300 milliseconds. Count nonempty lines without trimming or deduplication.

**Conditions**

- Skip Purchase Receipt Item Supplied. A serial string enables direct fields. Without item code trigger item lookup.

**Formula**

`stock_qty` equals line count. qty equals count divided by `conversion_factor`.

**Evidence** [transaction.js L1101–1129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1101-L1129) `<module>`; [transaction.js L1148–1165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1148-L1165) `<module>`

---

<a id="e-ctl-trade-322"></a>

### E-CTL-TRADE-322 · Reload tracking on submit

`automation` · trigger `client` · applies to all transactions · confidence high

Exclude purchase and sales invoices that do not update stock. Install an `after_submit` route hook to reload the form. Other qualifying types also reload regardless of tracking presence.

**Conditions**

- Exclude purchase and sales invoices that do not update stock.

**Evidence** [transaction.js L1131–1146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1131-L1146) `<module>`

---

<a id="e-ctl-trade-323"></a>

### E-CTL-TRADE-323 · Confirm resetting posting date

`validation` · trigger `client` · applies to all transactions · confidence high

On validation await totals with the false argument. Require a supported unchecked `set_posting_time` field, posting date different from today and confirmation enabled by the server. Ask before replacing the posting date. Acceptance sets today and refreshes the field. Without these guards this confirmation handler leaves the value alone.

**Conditions**

- On validation await totals with the false argument. Require a supported unchecked `set_posting_time` field, posting date different from today and confirmation enabled by the server.

**Settings**

- Accounts Settings.`confirm_before_resetting_posting_date` enables confirmation.

**Refused when**

- Declining the proposed reset rejects validation.

**Evidence** [transaction.js L1167–1195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1167-L1195) `<module>`; [accounts_settings.py L223–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L223-L226) `get_posting_date_confirmation`

---

<a id="e-ctl-trade-324"></a>

### E-CTL-TRADE-324 · Counterpart action and remaining units

`permission` · trigger `client` · applies to all transactions · confidence high

The user can create the target type. Fetch received stock by current name, target type and reference field. Suppress the action when a linked intercompany order or invoice has no received row map or no open item has positive remaining quantity. With zero received stock use transaction quantity unchanged, otherwise round the stock difference before unit conversion. Use only submitted counterparts matching the intercompany header reference. Include submitted returns linked to those Purchase Invoices. Read all their items without a child status filter, inheriting an absent invoice detail link through `purchase_invoice_item` from the original child. Sum signed numeric stock quantities by populated source key.

**Conditions**

- The user can create the target type. Fetch received stock by current name, target type and reference field.

**Refused when**

- Reject targets other than Purchase Invoice, Purchase Order and Sales Order.
- Require permission on the named source Sales Invoice, Sales Order or Purchase Order respectively.
- Reject an unexpected target link field. The required fields respectively are `sales_invoice_item`, `sales_order_item` and `purchase_order_item`.

**Formula**

Pending quantity equals round(round(`stock_qty` minus `received_stock_qty`, stock precision) / `conversion_factor`, quantity precision).

**Evidence** [transaction.js L1201–1236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1201-L1236) `<module>`; [sales_invoice.py L3499–3532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3499-L3532) `get_received_items`; [sales_invoice.py L3535–3556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3535-L3556) `get_inter_company_items`

---

<a id="e-ctl-trade-325"></a>

### E-CTL-TRADE-325 · Same-company transit defaults

`defaulting` · trigger `client` · applies to all transactions · confidence high

Stock-update changes trigger default warehouse handling. The internal party must represent the transaction company. Set `set_target_warehouse` for deliveries and stock-updating sales invoices with internal customer. Set `set_from_warehouse` for receipts and stock-updating purchase invoices with internal supplier. Other transactions retain existing defaults. New local forms also trigger this lookup before initial defaults. The callback does not require a blank destination or a nonempty returned default.

**Conditions**

- Stock-update changes trigger default warehouse handling. The internal party must represent the transaction company.

**Settings**

- Company.`default_in_transit_warehouse` supplies both sides.

**Evidence** [transaction.js L1197–1199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1197-L1199) `<module>`; [transaction.js L1238–1277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1238-L1277) `<module>`; [transaction.js L395–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L395-L407) `<module>`

---

<a id="e-ctl-trade-326"></a>

### E-CTL-TRADE-326 · Company change dependencies

`defaulting` · trigger `client` · applies to all transactions · confidence high

The company handler remembers a populated company. A purchase order, receipt or invoice supporting but missing `shipping_address` must first resolve shipping if no row is `delivered_by_supplier`. In that missing-address branch a drop shipment skips the remaining account and pricing calls. Otherwise continue after shipping lookup or directly. Sales and purchase invoices with company and party request `debit_to` or `credit_to` unless loading a mapped document with that account populated. After a successful populated response continue pricing. Without a required request continue immediately. With company and currency field initiate party currency, item tax mapping, default taxes, pricing, terms and letterhead in sequence. The missing shipping branch needs a company. Skip the address request and immediately continue for `inter_company_order_reference`, `internal_invoice_reference` or `internal_order_reference`. Otherwise copy the returned address and display when present and continue even on an empty response. If the party account request returns an error or an empty value, the account is not set and the currency, tax, pricing, terms and letterhead chain does not run at all.

**Conditions**

- The company handler remembers a populated company. A purchase order, receipt or invoice supporting but missing `shipping_address` must first resolve shipping if no row is `delivered_by_supplier`.

**Steps**

1. In that missing-address branch a drop shipment skips the remaining account and pricing calls. Otherwise continue after shipping lookup or directly.
2. Sales and purchase invoices with company and party request `debit_to` or `credit_to` unless loading a mapped document with that account populated. After a successful populated response continue pricing. Without a required request continue immediately.
3. With company and currency field initiate party currency, item tax mapping, default taxes, pricing, terms and letterhead in sequence.

**Refused when**

- Without a company the shipping helper requests company selection and does not continue.

**Evidence** [transaction.js L1279–1292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1279-L1292) `<module>`; [transaction.js L1365–1418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1365-L1418) `<module>`; [party.js L392–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L392-L424) `<module>`

---

<a id="e-ctl-trade-327"></a>

### E-CTL-TRADE-327 · Party currency on company change

`defaulting` · trigger `client` · applies to all transactions · confidence high

Skip mapped documents and `load_after_mapping`. For a customer quotation use `party_name`. Otherwise choose supplier if the type supports it and customer otherwise. Fetch `default_currency` for a populated party. With a result, or without a party, use party currency or company currency. Update a different currency and set transaction and list conversion independently to one where the respective currency matches company. Trigger currency processing.

**Conditions**

- Skip mapped documents and `load_after_mapping`. For a customer quotation use `party_name`. Otherwise choose supplier if the type supports it and customer otherwise.

**Edge cases**

- The asynchronous party request is initiated without returning a promise to the enclosing sequence.

**Evidence** [transaction.js L1294–1341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1294-L1341) `<module>`

---

<a id="e-ctl-trade-328"></a>

### E-CTL-TRADE-328 · Company terms and print defaults

`defaulting` · trigger `client` · applies to all transactions · confidence high

A supported empty `tc_name` and a cached company template permit assignment. The letterhead only needs an available field and company default. Use sales terms for quotation, sales order, delivery and sales invoice, buying terms otherwise. Replace the letterhead from company when available even if it was already set.

**Conditions**

- A supported empty `tc_name` and a cached company template permit assignment. The letterhead only needs an available field and company default.

**Settings**

- Company.`default_selling_terms` and `default_buying_terms` supply terms. Company.`default_letter_head` supplies the print header.

**Evidence** [transaction.js L1343–1363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1343-L1363) `<module>`

---

<a id="e-ctl-trade-329"></a>

### E-CTL-TRADE-329 · Date change effects

`calculation` · trigger `client` · applies to all transactions · confidence high

A transaction or posting date is present. A bill date change runs posting date processing. Remember the changed date and consume the schedule base shift. Transaction dates start rate refresh and term recalculation. Posting changes on sales invoices with customer or purchase invoices with supplier request a due date by posting date, bill date, party and company. Only a populated response sets due date and triggers both refreshes. Other posting changes refresh rates alone. Await currency processing during rate refresh and apply pricing separately only if the numeric exchange rate stayed unchanged.

**Conditions**

- A transaction or posting date is present. A bill date change runs posting date processing.

**Steps**

1. Remember the changed date and consume the schedule base shift. Transaction dates start rate refresh and term recalculation. Posting changes on sales invoices with customer or purchase invoices with supplier request a due date by posting date, bill date, party and company. Only a populated response sets due date and triggers both refreshes. Other posting changes refresh rates alone.
2. Await currency processing during rate refresh and apply pricing separately only if the numeric exchange rate stayed unchanged.

**Formula**

Days moved equals the difference between current and previous schedule basis, defaulting prior to current. Basis priority is `bill_date`, `posting_date`, `transaction_date`.

**Evidence** [transaction.js L1420–1472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1420-L1472) `<module>`; [transaction.js L1537–1552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1537-L1552) `<module>`

---

<a id="e-ctl-trade-330"></a>

### E-CTL-TRADE-330 · Manual payment dates

`state` · trigger `client` · applies to all transactions · confidence high

A child discount date edit clears `discount_validity` and `discount_validity_based_on`. A child due date edit clears `due_date_based_on`, `credit_days` and `credit_months`. A header due date edit copies directly to the only schedule row when there is exactly one. Otherwise with a due date outside POS and party updates, prompt if terms or rows exist. Only confirmation clears the template and schedule.

**Conditions**

- A child discount date edit clears `discount_validity` and `discount_validity_based_on`. A child due date edit clears `due_date_based_on`, `credit_days` and `credit_months`.

**Evidence** [transaction.js L1474–1481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1474-L1481) `<module>`; [transaction.js L1487–1535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1487-L1535) `<module>`

---

<a id="e-ctl-trade-331"></a>

### E-CTL-TRADE-331 · Move manual due dates

`calculation` · trigger `client` · applies to all transactions · confidence high

A document date change requests terms recalculation. If a template exists invoke the template handler. Otherwise refresh each row with a payment term through its own handler. For a manual row with `due_date` and nonzero day shift add those days, keeping the calendar date format. Skip undated rows.

**Conditions**

- A document date change requests terms recalculation.

**Formula**

New manual date equals former `due_date` plus `days_moved` calendar days.

**Evidence** [transaction.js L1554–1570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1554-L1570) `<module>`

---

<a id="e-ctl-trade-332"></a>

### E-CTL-TRADE-332 · Currency change or rate refresh

`defaulting` · trigger `client` · applies to all transactions · confidence high

Compare selected currency with the last tracked currency and retain the old rate. Request a foreign quote only for a selected currency different from company and either an unmapped load, intercompany reference, `use_transaction_date_exchange_rate` or actual currency change. Use transaction date before posting date. Convert monetary inputs only on a currency change and write the quote only when different. At company currency convert at parity if changed and set rate one. Otherwise invoke conversion processing with the existing rate. Selecting a contact independently requests contact details. Contact changes during party updates are ignored. Otherwise set returned contact details when present or, on removal, blank contact person, display, email, mobile, phone, designation and department.

**Conditions**

- Compare selected currency with the last tracked currency and retain the old rate. Request a foreign quote only for a selected currency different from company and either an unmapped load, intercompany reference, `use_transaction_date_exchange_rate` or actual currency change.

**Evidence** [transaction.js L1572–1630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1572-L1630) `<module>`; [party.js L344–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L344-L360) `<module>`; [party.js L380–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L380-L390) `<module>`

---

<a id="e-ctl-trade-333"></a>

### E-CTL-TRADE-333 · Exchange rate synchronization

`state` · trigger `client` · applies to all transactions · confidence high

Company currency forces parity. Update the rate tracker only when document and tracked currencies agree. When list currency equals transaction currency synchronize differing rates. For a positive `conversion_rate` recalculate totals on mapped loads or apply the price list outside an active list call, preserving the synchronized rate when currencies coincide. Disable rate editing unless stale rates are allowed.

**Conditions**

- Company currency forces parity. Update the rate tracker only when document and tracked currencies agree.

**Settings**

- The `allow_stale` system default permits rate editing.

**Evidence** [transaction.js L1632–1656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1632-L1656) `<module>`; [utils.js L144–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L144-L146) `<module>`

---

<a id="e-ctl-trade-334"></a>

### E-CTL-TRADE-334 · Discount without a list price

`calculation` · trigger `client` · applies to all transactions · confidence high

An item discount edit encounters a row with no `price_list_rate`. Zero the edited input. Otherwise recalculate list pricing. Refresh gross profit either way. Changing `disable_rounded_total` separately requests totals.

**Conditions**

- An item discount edit encounters a row with no `price_list_rate`.

**Formula**

The edited discount is zero without a list rate.

**Evidence** [transaction.js L1658–1670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1658-L1670) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-335"></a>

### E-CTL-TRADE-335 · Shipping application

`integration` · trigger `client` · applies to all transactions · confidence high

A `shipping_rule` is selected. Request its application on the document and recalculate discounted totals on callback. Clear the selected rule on request failure. An empty rule does nothing.

**Conditions**

- A `shipping_rule` is selected.

**Evidence** [transaction.js L1672–1685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1672-L1685) `<module>`

---

<a id="e-ctl-trade-336"></a>

### E-CTL-TRADE-336 · Convert stored currency amounts

`calculation` · trigger `client` · applies to all transactions · confidence high

Record the new numeric exchange rate first. Stop for either zero rate or equal rates. Multiply populated Amount margins, fixed item discounts without percentage and list price or fallback row rate by the conversion ratio. Round each to its own precision. Convert every Actual tax at `tax_amount` precision. Convert a populated document discount only without `additional_discount_percentage`, rounding at discount precision. Percentage inputs remain unchanged. Compute the ratio first, then use model setters for row and tax values and a form setter for the header discount, allowing subsequent change handling.

**Conditions**

- Record the new numeric exchange rate first. Stop for either zero rate or equal rates.

**Steps**

1. Multiply populated Amount margins, fixed item discounts without percentage and list price or fallback row rate by the conversion ratio. Round each to its own precision.
2. Convert every Actual tax at `tax_amount` precision. Convert a populated document discount only without `additional_discount_percentage`, rounding at discount precision. Percentage inputs remain unchanged.

**Formula**

Factor equals numeric `from_rate` divided by numeric `to_rate`. Each converted amount equals round(amount × factor, destination field precision).

**Evidence** [transaction.js L1687–1732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1687-L1732) `<module>`

---

<a id="e-ctl-trade-337"></a>

### E-CTL-TRADE-337 · Exchange quote direction

`integration` · trigger `client` · applies to all transactions · confidence high

Require a date and both currencies. Request `for_selling` on quotation, sales order, delivery, sales invoice and POS invoice. Request `for_buying` on supplier quotation, purchase order, receipt and purchase invoice. Leave direction unspecified for other types. Pass the numeric result to the callback. [E-CTL-TRADE-466](/kb/rules/e-ctl-trade-4/#e-ctl-trade-466) and [E-CTL-TRADE-467](/kb/rules/e-ctl-trade-4/#e-ctl-trade-467) determine the returned quote.

**Conditions**

- Require a date and both currencies.

**Evidence** [transaction.js L1734–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1734-L1766) `<module>`

---

<a id="e-ctl-trade-338"></a>

### E-CTL-TRADE-338 · List currency synchronization

`defaulting` · trigger `client` · applies to all transactions · confidence high

A change of `price_list_currency` refreshes the currency labels. For a list currency other than the company currency, outside a mapped-document load, the form asks for an exchange rate dated on `posting_date` and writes it to `plc_conversion_rate`. The request is silently skipped when that date is empty, which includes forms that only carry `transaction_date`. In all other cases list conversion processing runs: it sets `plc_conversion_rate` to one for the company currency, or, when the list currency equals the document currency and the list rate is populated, differs from one and differs from `conversion_rate`, copies the list rate into `conversion_rate`. Outside an active price request it then reapplies the price list keeping that conversion.

**Conditions**

- The rate lookup needs a foreign list currency, no `load_after_mapping` flag and a `posting_date`.

**Evidence** [transaction.js L1768–1806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1768-L1806) `<module>`; [transaction.js L1734–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1734-L1766) `<module>`

---

<a id="e-ctl-trade-339"></a>

### E-CTL-TRADE-339 · Unit selection response

`defaulting` · trigger `client` · applies to all transactions · confidence high

When a row's unit changes and both item code and unit are filled, the form requests the conversion factor with strict checking. A response is ignored if the row's item or unit has changed meanwhile. On success it sets `conversion_factor`, reapplies the price list keeping the list conversion and then requests internal valuation. On an error for the current item and unit it sets the factor to zero. In every case, including when code or unit is missing, the stock-unit price is refreshed immediately from the current rate and factor, without waiting for the response. The server returns one when the item is absent or the unit is the stock unit, otherwise uses the item or template conversion and then the general unit conversion, and returns one for an unresolved non-stock item.

**Conditions**

- The request needs both an item code and a unit.

**Refused when**

- The lookup requires a conversion and requests an error when it is missing.

**Evidence** [transaction.js L1808–1837](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1808-L1837) `<module>`; [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`

---

<a id="e-ctl-trade-340"></a>

### E-CTL-TRADE-340 · Recompute converted units and weight

`calculation` · trigger `client` · applies to all transactions · confidence high

The row supports `stock_qty`. Conversion editing requires different units and writable `conversion_factor` metadata. Round transaction quantity and factor then round their product at stock precision. Outside Material Request multiply by `weight_per_unit` and refresh net weight. The global `dont_fetch_price_list_rate` flag stops further work. Otherwise unless the caller suppresses fetching, request list pricing if list currency is supported then internal valuation. Refresh stock unit rate. The stock price calculation runs without waiting for the price and internal valuation sequence. Weight recomputation also requests shipping under [E-CTL-TRADE-345](/kb/rules/e-ctl-trade-3/#e-ctl-trade-345).

**Conditions**

- The row supports `stock_qty`. Conversion editing requires different units and writable `conversion_factor` metadata.

**Steps**

1. Round transaction quantity and factor then round their product at stock precision. Outside Material Request multiply by `weight_per_unit` and refresh net weight.
2. The global `dont_fetch_price_list_rate` flag stops further work. Otherwise unless the caller suppresses fetching, request list pricing if list currency is supported then internal valuation. Refresh stock unit rate.

**Formula**

`stock_qty` equals round(rounded qty × rounded `conversion_factor`). `total_weight` equals `stock_qty` × `weight_per_unit`.

**Evidence** [transaction.js L1839–1869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1839-L1869) `<module>`; [transaction.js L1896–1908](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1896-L1908) `<module>`; [transaction.js L1992–2002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1992-L2002) `<module>`

---

<a id="e-ctl-trade-341"></a>

### E-CTL-TRADE-341 · Detect mapped trade rows

`data-model` · trigger `client` · applies to all transactions · confidence high

Inspect the supplied row or only the first document item. Empty item tables fail the test. Delivery uses `si_detail`, `so_detail` or `dn_detail`. Sales invoices use `dn_detail`, `so_detail` or `sales_invoice_item`. Purchase receipts use `purchase_order_item`, `purchase_invoice_item` or `purchase_receipt_item`. Purchase invoices use `purchase_order_item`, `pr_detail` or `po_detail`. Sales orders use `prevdoc_docname` or `quotation_item` and purchase orders `supplier_quotation_item`. Any populated listed field counts, and unlisted types have no matches.

**Conditions**

- Inspect the supplied row or only the first document item. Empty item tables fail the test.

**Evidence** [transaction.js L1871–1894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1871-L1894) `<module>`

---

<a id="e-ctl-trade-342"></a>

### E-CTL-TRADE-342 · Quantity repricing order

`automation` · trigger `client` · applies to all transactions · confidence high

The row quantity changed. Mapped rows recalculate conversion without fetching and recalculate totals only. For unmapped rows remove the prior pricing rule, refresh conversion without fetching, reapply the list keeping conversion, update stock price and apply pricing rules with totals requested. Finally request internal valuation for internal customers.

**Conditions**

- The row quantity changed. Mapped rows recalculate conversion without fetching and recalculate totals only.

**Evidence** [transaction.js L1910–1927](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1910-L1927) `<module>`

---

<a id="e-ctl-trade-343"></a>

### E-CTL-TRADE-343 · Reverse conversion edits

`calculation` · trigger `client` · applies to all transactions · confidence high

A `stock_qty` edit sets `conversion_factor` to one and, when the stock quantity is nonzero, replaces it with `stock_qty` divided by `qty` rounded to factor precision. It refreshes only the factor field and writes it directly on the row, so this handler does not itself recalculate the stock-unit price or totals. The separate stock-unit price function, used by other edits, sets `stock_uom_rate` to rate divided by `conversion_factor` without explicit rounding, only when the rate is nonzero.

**Conditions**

- The factor edit applies to any `stock_qty` change. The stock-unit price is written only for a nonzero rate.

**Edge cases**

- Neither division checks its divisor, so a zero `qty` or a zero factor is not guarded.
- A zero rate leaves the earlier stock-unit price in place.

**Formula**

`stock_uom_rate` equals rate / `conversion_factor`. Edited `conversion_factor` equals round(`stock_qty` / qty).

**Evidence** [transaction.js L1929–1949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1929-L1949) `<module>`

---

<a id="e-ctl-trade-344"></a>

### E-CTL-TRADE-344 · Service coverage dates

`validation` · trigger `client` · applies to all transactions · confidence high

A populated `service_start_date` requests a calculated `service_end_date` using the child context. A populated `service_stop_date` triggers comparison of parsed dates. Allow a stop on either boundary or in between. Clear an invalid stop before raising the relevant error. Using parent type before child type, select `no_of_months` for Sales Invoice and `no_of_months_exp` otherwise. Add that integer month count to the service start or transaction date, subtracting one day only for positive months. An unparseable boundary does not satisfy its strict stop comparison.

**Conditions**

- A populated `service_start_date` requests a calculated `service_end_date` using the child context. A populated `service_stop_date` triggers comparison of parsed dates.

**Refused when**

- Refuse a stop preceding the service start and state the lower boundary.
- Refuse a stop following the service end and state the upper boundary.
- The date service refuses a nonstring item code as invalid.

**Evidence** [transaction.js L1950–1981](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1950-L1981) `<module>`; [get_item_details.py L1134–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1134-L1157) `calculate_service_end_date`

---

<a id="e-ctl-trade-345"></a>

### E-CTL-TRADE-345 · Item removal and weight

`calculation` · trigger `client` · applies to all transactions · confidence high

Before removal drop a nonzero `mapped_additional_discount_amount`. Clear header discount if no mapped amount remains. After removal trigger totals and net weight. Rebuild weight from zero over the remaining numeric row weights and invoke shipping rule handling.

**Conditions**

- Before removal drop a nonzero `mapped_additional_discount_amount`. Clear header discount if no mapped amount remains.

**Formula**

`total_net_weight` equals sum of `total_weight`.

**Evidence** [transaction.js L1983–2002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1983-L2002) `<module>`; [taxes_and_totals.js L176–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L176-L183) `<module>`

---

<a id="e-ctl-trade-346"></a>

### E-CTL-TRADE-346 · Currency labels and required exchange

`defaulting` · trigger `client` · applies to all transactions · confidence high

Require `plc_conversion_rate` only when `price_list_name` and `price_list_currency` are both populated. Skip subsequent label changes when document, list, party account and company currencies are unchanged. Match currency fields by metadata to document, company and party account currencies. Show base totals and conversion for foreign documents and list fields for foreign lists. Override tax totals to hide exact zero only on submitted forms. Show net totals only for a discount or included print tax, with base net also requiring foreign currency. Set the document exchange description to one document unit in company currency. Set the list description only for a populated foreign list currency. The print test requires inclusion exactly equal to numeric one.

**Conditions**

- Require `plc_conversion_rate` only when `price_list_name` and `price_list_currency` are both populated. Skip subsequent label changes when document, list, party account and company currencies are unchanged.

**Edge cases**

- The early exit for unchanged currencies also skips every visibility toggle, including the net total toggle that depends on `discount_amount` and print-inclusive tax, so a later discount edit does not by itself change what is shown.

**Evidence** [transaction.js L2004–2030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2004-L2030) `<module>`; [transaction.js L2053–2131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2053-L2131) `<module>`

---

<a id="e-ctl-trade-347"></a>

### E-CTL-TRADE-347 · Currency columns

`defaulting` · trigger `client` · applies to all transactions · confidence high

For supported children update currency labels for items, operations, secondary items, taxes, advances, schedules and team. Show base rates and amounts in item grids and base costs or payment values in populated related grids only for foreign currency. Show item net rate and amount only with a document discount or tax included in print price, and base equivalents only when foreign as well. Item base columns cover rate, list price, amount and margin price. Operations use cost and hourly rate, secondary rows rate and amount, and schedules payment, outstanding and paid amounts.

**Conditions**

- For supported children update currency labels for items, operations, secondary items, taxes, advances, schedules and team.

**Evidence** [transaction.js L2133–2181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2133-L2181) `<module>`; [transaction.js L2214–2240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2214-L2240) `<module>`

---

<a id="e-ctl-trade-348"></a>

### E-CTL-TRADE-348 · Batch price override

`defaulting` · trigger `client` · applies to all transactions · confidence high

A batch is selected. Enable direct tracking and query batch pricing with row context, selected batch, unit and item. Set both list and actual rates to a successful truthy result. A zero or absent response leaves prices unchanged. These are direct row assignments followed by field refresh, with no rate setter or stale response test.

**Conditions**

- A batch is selected.

**Evidence** [transaction.js L2183–2212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2183-L2212) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-349"></a>

### E-CTL-TRADE-349 · Disable pricing rules

`state` · trigger `client` · applies to all transactions · confidence high

Enabling `ignore_pricing_rule` processes coded rows. Clearing the flag reapplies rules. Remove free rows and send remaining child identifiers, parent, item, rules and list rate to the removal service. On successful results clear each rule's effects, apply returned values, recalculate totals and retrigger a configured discount basis. Independent recalculation and charge actions also refresh totals.

**Conditions**

- Enabling `ignore_pricing_rule` processes coded rows. Clearing the flag reapplies rules.

**Evidence** [transaction.js L2242–2295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2242-L2295) `<module>`

---

<a id="e-ctl-trade-350"></a>

### E-CTL-TRADE-350 · Remove a single pricing rule

`state` · trigger `client` · applies to all transactions · confidence high

The edited row has `pricing_rules`. Keep the original rules for free-item matching. Send row identity, parent, item and list rate for removal. With a successful populated response remove effects using original rules and row name, recalculate totals and retrigger a populated discount basis. Otherwise skip these updates.

**Conditions**

- The edited row has `pricing_rules`.

**Evidence** [transaction.js L2297–2328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2297-L2328) `<module>`

---

<a id="e-ctl-trade-351"></a>

### E-CTL-TRADE-351 · Apply pricing rules

`integration` · trigger `client` · applies to all transactions · confidence high

Skip Request for Quotation entirely. With no coded items or during `load_after_mapping` skip rule retrieval, recalculating totals only when requested. Otherwise send arguments and document to the pricing service. On successful populated results apply child changes, update gross profit for a supplied row and retrigger a populated discount basis.

**Conditions**

- Skip Request for Quotation entirely. With no coded items or during `load_after_mapping` skip rule retrieval, recalculating totals only when requested.

**Evidence** [transaction.js L2330–2362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2330-L2362) `<module>`

---

<a id="e-ctl-trade-352"></a>

### E-CTL-TRADE-352 · Price request inputs

`data-model` · trigger `client` · applies to all transactions · confidence high

Use a supplied item alone or all rows, excluding uncoded rows. Pass row and parent identity, group, brand, both quantities and units, rules, free flag, warehouse, serial, batch, list price, factor defaulting to one and both discounts. Add customer or party name, quotation target, customer and supplier groups, supplier, territory, currencies, conversions, selling before buying list, company, transaction before posting date, campaign, partner, ignore flag, voucher, return links, coupon and internal flags. Only sales and purchase invoices supply stock updates and only Sales Invoice supplies a POS profile. Pass each name also as `child_docname`, campaign from `utm_campaign`, the header factor separately and numeric return and stock flags. Stock updating defaults to zero outside those invoices.

**Conditions**

- Use a supplied item alone or all rows, excluding uncoded rows.

**Steps**

1. Pass row and parent identity, group, brand, both quantities and units, rules, free flag, warehouse, serial, batch, list price, factor defaulting to one and both discounts.
2. Add customer or party name, quotation target, customer and supplier groups, supplier, territory, currencies, conversions, selling before buying list, company, transaction before posting date, campaign, partner, ignore flag, voucher, return links, coupon and internal flags. Only sales and purchase invoices supply stock updates and only Sales Invoice supplies a POS profile.

**Evidence** [transaction.js L2364–2437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2364-L2437) `<module>`

---

<a id="e-ctl-trade-353"></a>

### E-CTL-TRADE-353 · Apply returned prices

`state` · trigger `client` · applies to all transactions · confidence high

For each returned child remember the existing rules. Skip type and name, and skip `discount_amount` for a truthy percentage. Silently assign `price_list_rate` on the local row when present and use the model setter for rate. Use the model setter for `pricing_rules` before checking cross-item eligibility. Then use ordinary model setters for every eligible key except `free_item_data`, including both special keys again unless a nonempty parsed cross-item list excludes this code. Changed values queue field handlers in sequence. Round list price and discount percentage at their respective precisions. If previous rules disappear while pricing is enabled, reapply the list retaining conversion, otherwise request cleanup for missing rules. Process nonempty free data and queue nonempty cross-item requests by child name. After all children apply the queued rules and recalculate totals.

**Conditions**

- The pricing response supplies child rows.
- Only the ordinary assignment pass depends on the parsed cross-item inclusion list. A truthy percentage suppresses discount amount assignment.

**Evidence** [transaction.js L2439–2498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2439-L2498) `<module>`; [model.js L555–572](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/model.js#L555-L572) `<module>`; [model.js L818–831](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/model.js#L818-L831) `<module>`

**Audit** round 1 (before the re-read): inaccurate

---

<a id="e-ctl-trade-354"></a>

### E-CTL-TRADE-354 · Cross-item promotions

`state` · trigger `client` · applies to all transactions · confidence high

A rule supplies a parseable target list containing the destination row's value for `apply_rule_on`. Accumulate `pricing_rules` and normalized `pricing_rule_for` fields across the loop. Copy only truthy values in that collection. Only Price promotions transfer fields beyond `pricing_rules`. Nonmatching rows are unchanged. Use model setters for these destination fields. The source key’s spelling does not affect target selection.

**Conditions**

- A rule supplies a parseable target list containing the destination row's value for `apply_rule_on`.

**Evidence** [transaction.js L2500–2524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2500-L2524) `<module>`

---

<a id="e-ctl-trade-355"></a>

### E-CTL-TRADE-355 · Free product rows

`defaulting` · trigger `client` · applies to all transactions · confidence high

The browser matches each product discount in `free_item_data` against the free rows present at the start of processing. It appends an item if the item code and pricing rules have no match. Otherwise it reuses the first matching free row. It copies all supplied fields, applies the point-of-sale cost center when available and requests the first row's expense and income accounts. It clears the temporary discount data to an empty string and refreshes the items table without waiting for profile lookups.

**Conditions**

- Only rows with `is_free_item` set enter the original candidate list. Both `item_code` and `pricing_rules` must match for reuse.
- The document must have its own truthy `is_pos` field to request the POS Profile. Only a populated `cost_center` from that profile overrides the copied value.

**Edge cases**

- The existence check allows type coercion but the row lookup requires strict equality. If only a coerced match exists, the lookup can leave no row to update.

**Porting notes**

- Asynchronous per-row profile lookups can finish after the refresh. Newly appended rows are absent from the match snapshot.

**Evidence** [transaction.js L2526–2570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2526-L2570) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-356"></a>

### E-CTL-TRADE-356 · Price list request guard

`integration` · trigger `client` · applies to all transactions · confidence high

Skip material requests and requests for quotation. Clear `plc_conversion_rate` unless `reset_plc_conversion` is true. Require coded items or a price list and no active call. Mark the request active and send pricing context and document. With a successful parent currency set it then assign its conversion even if zero. For a request containing items apply child results then run the percentage discount handler per returned row. Clear the guard after completion including failures.

**Conditions**

- Skip material requests and requests for quotation. Clear `plc_conversion_rate` unless `reset_plc_conversion` is true. Require coded items or a price list and no active call.

**Edge cases**

- The blanking of `plc_conversion_rate` happens before the checks for items or price list and for a running call, so it stays blank even when no request is made.

**Evidence** [transaction.js L2572–2640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2572-L2640) `<module>`

---

<a id="e-ctl-trade-357"></a>

### E-CTL-TRADE-357 · Clean obsolete promotions

`state` · trigger `client` · applies to all transactions · confidence high

An item result exists. A `remove_free_item` instruction takes priority over cross-item cleanup and direct replacement. Remove only free rows of the indicated code whose rules are included in the removed rule. Otherwise with `applied_on_items` and `apply_on` zero discounts, margin amount and adjusted rate on comma-list matches, clear rules and margin type, then trigger list rates on every row. Otherwise merge a nonfree result into its named row if supplied. The list splits on commas without trimming. Without the removed rule argument the free-item test cannot remove a row, and without a row name the final merge cannot run.

**Conditions**

- An item result exists. A `remove_free_item` instruction takes priority over cross-item cleanup and direct replacement.

**Evidence** [transaction.js L2642–2703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2642-L2703) `<module>`

---

<a id="e-ctl-trade-358"></a>

### E-CTL-TRADE-358 · Terms and charge retrieval

`defaulting` · trigger `client` · applies to all transactions · confidence high

Terms retrieval passes template and document and replaces terms on success. Charge retrieval requires a selected template. Fetch charges by field option type and template name. Fill missing charge cost centers from the header. With a shipping rule and existing tax table append and refresh. Otherwise replace the table and rebuild item rates. A blank terms template triggers no request or clearing. An empty existing tax array still counts as present for shipping-rule appends.

**Conditions**

- Terms retrieval passes template and document and replaces terms on success. Charge retrieval requires a selected template.

**Edge cases**

- The append path for a shipping rule keeps all existing rows, so fetching the same template again adds its rows a second time, and this handler neither rebuilds item tax rates nor recalculates totals on that path.

**Evidence** [transaction.js L2733–2779](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2733-L2779) `<module>`; [utils.js L309–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L309-L323) `<module>`

---

<a id="e-ctl-trade-359"></a>

### E-CTL-TRADE-359 · Tax category changes

`defaulting` · trigger `client` · applies to all transactions · confidence high

Skip category processing during party updates. Skip the item map for linked returns and without coded items. Send code and row-name pairs with corresponding base net rates, current templates, document and category. For named matching results with a populated template assign both template and `item_tax_rate` and add template taxes. Then request category taxes. Only the item map skips linked returns. The party template request still follows, as in [E-CTL-TRADE-458](/kb/rules/e-ctl-trade-4/#e-ctl-trade-458). The server skips empty pairs, repeated processed names and rows without an existing template. It calls the selection logic of [E-CTL-TRADE-472](/kb/rules/e-ctl-trade-4/#e-ctl-trade-472) with company, category, row base net rate and prior template, omitting the transaction dates. It builds a serialized map per processed row and checks select permission on each distinct selected template.

**Conditions**

- Skip category processing during party updates. Skip the item map for linked returns and without coded items.

**Refused when**

- Reject a nonstring item identifier as invalid.
- Deny a result containing an inaccessible item tax template.

**Edge cases**

- No transaction, bill or posting date is passed to the template selection, so the `validation_date` used for template validity is the current day rather than the document date.

**Evidence** [transaction.js L2781–2836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2781-L2836) `<module>`; [get_item_details.py L916–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L916-L958) `get_item_tax_info`; [get_item_details.py L1050–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1050-L1065) `get_applicable_item_taxes`; [data.py L119–133](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L133) `getdate`

---

<a id="e-ctl-trade-360"></a>

### E-CTL-TRADE-360 · Concurrent tax rate refresh

`calculation` · trigger `client` · applies to all transactions · confidence high

Refresh requests one mapping for each distinct item template including blank when present. Send company and tax accounts, rates and template-origin flags. Wait for all maps. Only the latest request updates rows by current template index. Recalculate totals even after an obsolete response or failure.

**Conditions**

- Refresh requests one mapping for each distinct item template including blank when present.

**Formula**

Each matched `item_tax_rate` equals the returned JSON map at its template index.

**Evidence** [transaction.js L2838–2875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2838-L2875) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-361"></a>

### E-CTL-TRADE-361 · Individual item tax changes

`defaulting` · trigger `client` · applies to all transactions · confidence high

Outside party updates, a populated template triggers a JSON map request against the document. On success assign `item_tax_rate`, add template taxes and recalculate totals. Clearing the template assigns an empty serialized object and recalculates totals.

**Conditions**

- Outside party updates, a populated template triggers a JSON map request against the document.

**Evidence** [transaction.js L2877–2904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2877-L2904) `<module>`

---
