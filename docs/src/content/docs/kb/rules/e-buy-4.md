---
title: "E-BUY: rules 371 to 446"
description: "Rule catalogue for Buying, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Buying](/kb/trade/e-buy/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-buy-371"></a>

### E-BUY-371 · Variable: received quantity

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Received items is the sum of `received_qty` over submitted purchase receipt lines of the supplier posted within the period, without unit conversion; zero when none.

**Edge cases**

- Submitted return receipts in the period carry negative quantities and reduce the figure.
- No company filter applies.

**Evidence** [supplier_scorecard_variable.py L280–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L280-L303) `get_total_received_items`

---

<a id="e-buy-372"></a>

### E-BUY-372 · Variable: rejected amount

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Rejected amount is the sum of `rejected_qty` times `base_rate` over submitted purchase receipt lines of the supplier posted within the period; zero when none.

**Edge cases**

- Submitted return receipts in the period carry negative quantities and reduce the figure.
- No company filter applies.

**Evidence** [supplier_scorecard_variable.py L306–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L306-L329) `get_total_rejected_amount`

---

<a id="e-buy-373"></a>

### E-BUY-373 · Variable: rejected quantity

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Rejected items is the sum of `rejected_qty` over submitted purchase receipt lines of the supplier posted within the period; zero when none.

**Edge cases**

- Submitted return receipts in the period carry negative quantities and reduce the figure.
- No company filter applies.

**Evidence** [supplier_scorecard_variable.py L332–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L332-L355) `get_total_rejected_items`

---

<a id="e-buy-374"></a>

### E-BUY-374 · Variable: accepted amount

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Accepted amount is the sum of the accepted `qty` times `base_rate` over submitted purchase receipt lines of the supplier posted within the period; zero when none.

**Edge cases**

- Submitted return receipts in the period carry negative quantities and reduce the figure.
- No company filter applies.

**Evidence** [supplier_scorecard_variable.py L358–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L358-L381) `get_total_accepted_amount`

---

<a id="e-buy-375"></a>

### E-BUY-375 · Variable: accepted quantity

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Accepted items is the sum of the accepted `qty` over submitted purchase receipt lines of the supplier posted within the period; zero when none.

**Edge cases**

- Submitted return receipts in the period carry negative quantities and reduce the figure.
- No company filter applies.

**Evidence** [supplier_scorecard_variable.py L384–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L384-L407) `get_total_accepted_items`

---

<a id="e-buy-376"></a>

### E-BUY-376 · Variable: total ordered quantity

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Total ordered is the sum of `total_qty` of submitted purchase orders of the supplier whose `transaction_date` is within the period, both ends included; zero when none.

**Edge cases**

- No company filter applies.

**Evidence** [supplier_scorecard_variable.py L436–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L436-L450) `get_ordered_qty`

---

<a id="e-buy-377"></a>

### E-BUY-377 · Variable: total invoiced quantity

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Total invoiced is the sum of `total_qty` of submitted purchase invoices of the supplier whose `posting_date` is within the period, both ends included; zero when none.

**Edge cases**

- Returns are submitted invoices with negative quantity and reduce the total.
- No company filter applies.

**Evidence** [supplier_scorecard_variable.py L453–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L453-L467) `get_invoiced_qty`

---

<a id="e-buy-378"></a>

### E-BUY-378 · Variable: number of requests for quotation

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

This is the number of distinct requests for quotation listing the supplier, dated within the period, that have submitted item lines.

**Evidence** [supplier_scorecard_variable.py L470–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L470-L489) `get_rfq_total_number`

**Tests cited** `TestSupplierScorecardVariable.test_rfq_and_quotation_counted_once_per_document`

---

<a id="e-buy-379"></a>

### E-BUY-379 · Variable: number of request lines

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

This is the number of submitted request-for-quotation item lines on requests dated within the period that list the supplier; zero when none. A supplier listed twice on one request would be counted twice by the join.

**Evidence** [supplier_scorecard_variable.py L492–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L492-L516) `get_rfq_total_items`

---

<a id="e-buy-380"></a>

### E-BUY-380 · Variable: number of supplier quotations

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

This is the number of distinct submitted supplier quotations of the supplier that have a line linked to an item line of a submitted request for quotation listing the supplier and dated within the period.

**Edge cases**

- The period is applied to the request date, not the quotation date.

**Evidence** [supplier_scorecard_variable.py L519–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L519-L546) `get_sq_total_number`

**Tests cited** `TestSupplierScorecardVariable.test_rfq_and_quotation_counted_once_per_document`

---

<a id="e-buy-381"></a>

### E-BUY-381 · Variable: number of quotation lines

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

This is the number of submitted supplier quotation lines of the supplier linked to item lines of submitted requests for quotation that list the supplier and are dated within the period; zero when none.

**Evidence** [supplier_scorecard_variable.py L549–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L549-L579) `get_sq_total_items`

---

<a id="e-buy-382"></a>

### E-BUY-382 · Variable: quotation response days

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

For every distinct pair of a request for quotation in the period and a submitted quotation of the supplier answering it, the days from the request date to the quotation date are taken, and these are summed. It is a total, not an average, and is zero when there is no response.

**Edge cases**

- A quotation dated before its request contributes a negative number.
- Unanswered requests add nothing.

**Formula**

sum over (request, quotation) pairs of (quotation date - request date) in days

**Evidence** [supplier_scorecard_variable.py L582–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L582-L608) `get_rfq_response_days`

---

<a id="e-buy-383"></a>

### E-BUY-383 · Item-wise purchase history report

`report` · trigger `report:Item-wise Purchase History` · applies to Purchase Order · confidence high

Running the report first checks the date range, then returns the columns, one row per submitted purchase order line matching the filters, no message, and a bar chart of purchase amount by item. Row selection, row figures and the chart are described by the rules for the report's data and chart functions. The report definition grants it to the roles Stock User, Purchase Manager and Purchase User and adds a total row.

**Refused when**

- The from date is later than the to date: refused saying the from date must come first (the shared range check).
- The second comparison of the two dates in the report itself also refuses a from date greater than the to date.

**Edge cases**

- The second check is effectively unreachable when the first one has already compared the same values.

**Evidence** [item_wise_purchase_history.py L14–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/item_wise_purchase_history/item_wise_purchase_history.py#L14-L25) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [item_wise_purchase_history.json L2–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/item_wise_purchase_history/item_wise_purchase_history.json#L2-L31) `<module>`

---

<a id="e-buy-384"></a>

### E-BUY-384 · Purchase history: company scope and row figures

`report` · trigger `report:Item-wise Purchase History` · applies to Purchase Order, Item, Supplier · confidence high

Rows cover the chosen company and all its descendant companies. Each submitted purchase order line returned by the line query becomes one row with item code, description, quantity and unit, `base_rate` and `base_amount` (company currency), order number, date, supplier, project, received quantity, billed amount and company. Item name and item group come from the Item master and supplier name and group from the Supplier master. Missing received quantity and billed amount show as 0, and the currency is the `default_currency` of the row's company.

**Edge cases**

- Rows of companies with different currencies appear side by side without conversion.
- A line whose item or supplier has no master record would make the report fail.
- Descendant companies come from a permission-checked list, so a descendant the user cannot list is silently left out; the same applies to descendant item groups in the line filter.
- `rate`, `amount` and `billed_amt` are formatted with the row currency held in the hidden `currency` column.

**Evidence** [item_wise_purchase_history.py L155–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/item_wise_purchase_history/item_wise_purchase_history.py#L155-L190) `get_data`; [nestedset.py L455–470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L455-L470) `get_descendants_of`; [item_wise_purchase_history.py L71–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/item_wise_purchase_history/item_wise_purchase_history.py#L71-L84) `get_columns`

**Tests cited** `TestItemWisePurchaseHistory.test_runs_without_dates`

---

<a id="e-buy-385"></a>

### E-BUY-385 · Purchase history: supplier and item master lookups

`report` · trigger `report:Item-wise Purchase History` · applies to Supplier, Item · confidence high

Before the rows are built, the name and group of every supplier and the name and group of every item are loaded into two maps keyed by record name, without any filter.

**Porting notes**

- Both master tables are read in full on every run, a cost that grows with the number of records.

**Evidence** [item_wise_purchase_history.py L193–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/item_wise_purchase_history/item_wise_purchase_history.py#L193-L201) `get_supplier_details`; [item_wise_purchase_history.py L204–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/item_wise_purchase_history/item_wise_purchase_history.py#L204-L209) `get_item_details`

---

<a id="e-buy-386"></a>

### E-BUY-386 · Purchase history: selection of order lines and billed amount

`report` · trigger `report:Item-wise Purchase History` · applies to Purchase Order · confidence high

The line query takes submitted purchase orders of the company list, joined to their lines, and applies each filter only when given: item code; item group including all its descendant groups; transaction date on or after the from date and on or before the to date; and supplier. The user's record-level permission conditions on purchase orders are added. The billed amount of a line is converted to company currency by multiplying `billed_amt` by the order `conversion_rate`. No ordering is imposed and closed orders are included.

**Formula**

billed amount = billed_amt * conversion_rate

**Evidence** [item_wise_purchase_history.py L212–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/item_wise_purchase_history/item_wise_purchase_history.py#L212-L258) `get_purchase_order_details`

**Tests cited** `TestItemWisePurchaseHistory.test_parent_item_group_filter_includes_child_groups`, `TestItemWisePurchaseHistory.test_restricted_user_sees_only_permitted_suppliers_in_rows_and_chart`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-387"></a>

### E-BUY-387 · Purchase history: chart of amount by item

`report` · trigger `report:Item-wise Purchase History` · applies to Purchase Order, Item · confidence high

The chart totals the row `amount` per item code, sorts items by total from largest to smallest and shows the first 30 as bars.

**Edge cases**

- Amounts of companies with different currencies are added together unconverted.

**Evidence** [item_wise_purchase_history.py L261–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/item_wise_purchase_history/item_wise_purchase_history.py#L261-L289) `get_chart_data`

---

<a id="e-buy-388"></a>

### E-BUY-388 · Procurement tracker: run and filters

`report` · trigger `report:Procurement Tracker` · applies to Purchase Order, Material Request · confidence high

The report checks the date range and returns columns and rows. The optional filters are company, cost center and project of the line, and transaction date from and to (inclusive) of the parent document. The same filter set is applied to the order lines and to the not-yet-ordered request lines. The report definition grants it to the roles Purchase Manager and Purchase User and adds a total row.

**Refused when**

- The from date is later than the to date: refused saying the from date must come first.

**Evidence** [procurement_tracker.py L14–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L14-L18) `execute`; [procurement_tracker.py L135–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L135-L151) `apply_filters_on_query`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [procurement_tracker.json L2–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.json#L2-L29) `<module>`

**Tests cited** `TestProcurementTracker.test_cost_center_and_project_filters_both_apply`

---

<a id="e-buy-389"></a>

### E-BUY-389 · Procurement tracker: order lines listed

`report` · trigger `report:Procurement Tracker` · applies to Purchase Order · confidence high

Order lines come from submitted purchase orders whose status is not Closed, Completed or Cancelled; when `show_completed_orders` is ticked only Cancelled is left out. The report filters apply to the order header and line. Each line also carries its quantity in the unit of its material request.

**Edge cases**

- The query applies no record-level permission condition of its own.
- No ordering is specified.

**Evidence** [procurement_tracker.py L337–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L337-L372) `get_po_entries`; [procurement_tracker.py L293–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L293-L296) `get_hidden_order_statuses`

**Tests cited** `TestProcurementTracker.test_completed_and_closed_orders_are_shown_on_request`

---

<a id="e-buy-390"></a>

### E-BUY-390 · Procurement tracker: linked and unordered material request lines

`report` · trigger `report:Procurement Tracker` · applies to Material Request · confidence high

Request lines are taken from submitted material requests of type Purchase or Subcontracting with `per_ordered` of at least 0. The lines linked from the listed order lines are fetched without applying the report filters. Separately, lines with `ordered_qty` equal to 0 that pass the report filters are listed as rows of their own, with request date and number, requester, item, quantity, unit, request status, project, cost center, the line `amount` as estimated cost, and zero actual cost and order amounts.

**Edge cases**

- A stopped request that is still submitted is included, since its status is not filtered.
- Unordered rows are listed even when only part of the request has been ordered.
- A request line that is partly ordered is not listed as unordered; if all its orders are hidden by status it does not appear at all.

**Evidence** [procurement_tracker.py L238–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L238-L290) `get_mapped_mr_details`

**Tests cited** `TestProcurementTracker.test_unordered_rows_of_a_partly_ordered_request_are_listed`, `TestProcurementTracker.test_transfer_request_is_not_listed`, `TestProcurementTracker.test_filters_do_not_drop_the_estimate_of_a_linked_request`

---

<a id="e-buy-391"></a>

### E-BUY-391 · Procurement tracker: rows per order line

`report` · trigger `report:Procurement Tracker` · applies to Purchase Order, Material Request · confidence high

The result lists the unordered request rows first, then one row per order line. A line row shows the request date and requester from the linked request line (the order owner as requester when there is none), the order's request number, item, quantity, unit, cost center, project, warehouse as requesting site, order status, date, number and supplier, the estimated and actual cost, the line `amount` (transaction currency) and `base_amount` (company currency), the line `schedule_date` as expected delivery and the latest receipt date as actual delivery.

**Edge cases**

- When the linked request is not a submitted Purchase or Subcontracting request, the request date is blank, the order owner is the requester and the estimated cost is 0.
- The estimated, actual and order amount columns are plain numbers without a currency; `amount` is in order currency, so the total row can add different currencies.

**Evidence** [procurement_tracker.py L154–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L154-L194) `get_data`; [procurement_tracker.py L100–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L100-L118) `get_columns`; [procurement_tracker.py L259–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L259-L269) `get_mapped_mr_details`

**Tests cited** `TestProcurementTracker.test_each_po_line_is_a_row`, `TestProcurementTracker.test_quantity_is_shown_in_its_order_unit`

---

<a id="e-buy-392"></a>

### E-BUY-392 · Procurement tracker: ordered quantity per request line

`report` · trigger `report:Procurement Tracker` · applies to Purchase Order, Material Request · confidence high

For the request lines referenced by the listed order lines, the quantities of all submitted order lines pointing to each are summed, regardless of report filters and order status. A line of a subcontracted order in the newer flow counts its finished-good quantity (`fg_item_qty`) and any other line its `stock_qty`. With no referenced request line nothing is queried.

**Formula**

quantity of a line = fg_item_qty when is_subcontracted = 1 and is_old_subcontracting_flow = 0, else stock_qty

**Evidence** [procurement_tracker.py L197–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L197-L211) `get_ordered_qty_by_request_item`; [procurement_tracker.py L214–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L214-L220) `get_request_qty_column`

**Tests cited** `TestProcurementTracker.test_filtered_out_order_keeps_its_share_of_the_estimate`

---

<a id="e-buy-393"></a>

### E-BUY-393 · Procurement tracker: estimated cost share

`report` · trigger `report:Procurement Tracker` · applies to Purchase Order, Material Request · confidence high

The estimated cost of an order line row is the linked request line's `amount` multiplied by this line's share of the total quantity ordered against that request line. When nothing is recorded as ordered the whole amount is used; a line without a request link gets 0.

**Edge cases**

- The divisor counts every submitted order line of the request line, including lines of Closed or Completed orders that are not listed, so the listed shares can add up to less than the request amount.

**Formula**

estimated = request amount * request_qty / ordered quantity for the request line

**Evidence** [procurement_tracker.py L230–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L230-L235) `get_estimated_cost`

**Tests cited** `TestProcurementTracker.test_request_item_ordered_on_two_lines_is_estimated_once`, `TestProcurementTracker.test_subcontracted_estimate_is_shared_by_finished_good_qty`

---

<a id="e-buy-394"></a>

### E-BUY-394 · Procurement tracker: actual cost

`report` · trigger `report:Procurement Tracker` · applies to Purchase Order, Purchase Invoice · confidence high

When submitted invoice lines exist for the order line, the actual cost is their total, even if it is zero. Without any, it is 0 for a Closed order and the order line's `base_amount` otherwise.

**Edge cases**

- Draft invoices do not count, and a partly invoiced line shows only the invoiced amount, not the remaining order value.

**Evidence** [procurement_tracker.py L223–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L223-L227) `get_actual_cost`

**Tests cited** `TestProcurementTracker.test_fully_returned_invoice_shows_zero_actual_cost`, `TestProcurementTracker.test_uninvoiced_actual_cost_is_in_company_currency`

---

<a id="e-buy-395"></a>

### E-BUY-395 · Procurement tracker: invoiced totals per order line

`report` · trigger `report:Procurement Tracker` · applies to Purchase Invoice, Purchase Order · confidence high

Invoiced totals are the sum of `base_amount` of submitted purchase invoice lines that name an order line (`po_detail`), grouped by that line, for orders whose status is not hidden. Returns are included with their negative amounts.

**Evidence** [procurement_tracker.py L299–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L299-L315) `get_mapped_pi_records`

**Tests cited** `TestProcurementTracker.test_actual_cost_adds_up_every_invoice`

---

<a id="e-buy-396"></a>

### E-BUY-396 · Procurement tracker: actual delivery date

`report` · trigger `report:Procurement Tracker` · applies to Purchase Receipt, Purchase Order · confidence high

The actual delivery date of an order line is the latest `posting_date` among submitted purchase receipts that are not returns and have a line for it. Stock-updating purchase invoices are not considered.

**Evidence** [procurement_tracker.py L318–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L318-L334) `get_mapped_pr_records`

**Tests cited** `TestProcurementTracker.test_billed_receipt_keeps_actual_delivery_date`

---

<a id="e-buy-397"></a>

### E-BUY-397 · Order analysis: run sequence

`report` · trigger `report:Purchase Order Analysis, dashboard chart Purchase Order Analysis` · applies to Purchase Order · confidence high

Without filters the report returns empty columns and data. A missing company filter is replaced by the default company. After validation the columns and order lines are built; with no lines the report returns empty results. Otherwise received amounts and billed quantities are attached and the rows are totalled, charted and optionally grouped. The report definition grants it to the roles Purchase Manager, Purchase User, Stock User and Supplier and adds a total row. The Buying dashboard chart of the same name runs it for the user's default company, the last month and no grouping by order, and shows the report's donut chart. The Purchase Orders Outstanding print format belongs to this report.

**Evidence** [purchase_order_analysis.py L18–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L18-L38) `execute`; [purchase_order_analysis.json L2–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.json#L2-L34) `<module>`; [purchase_order_analysis.json L2–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/dashboard_chart/purchase_order_analysis/purchase_order_analysis.json#L2-L23) `<module>`; [purchase_orders_outstanding.json L27–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/print_format/purchase_orders_outstanding/purchase_orders_outstanding.json#L27-L32) `<module>`

**Tests cited** `TestPurchaseOrderAnalysis.test_company_falls_back_to_the_default`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-398"></a>

### E-BUY-398 · Order analysis: filter validation

`validation` · trigger `report:Purchase Order Analysis` · applies to Purchase Order · confidence high

A company is required. The from and to dates are compared, with a missing date treated as today by the date conversion. A to date without a from date, a to date before the from date, and grouping by both order and item are refused.

**Refused when**

- No company after the default is applied: refused as mandatory.
- The converted from date is later than the converted to date: refused by the shared date range check.
- A to date is given without a from date: refused saying both dates are required.
- The to date is before the from date: refused.
- Both group by order and group by item are ticked: refused asking for only one.

**Edge cases**

- A past `to_date` given without a `from_date` is refused by the shared range check, because the missing date counts as today, before the both-dates message is reached.
- The later check that the to date is before the from date cannot fire after the shared check has passed.

**Evidence** [purchase_order_analysis.py L41–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L41-L54) `validate_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [data.py L345–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L345-L347) `days_diff`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

**Tests cited** `TestPurchaseOrderAnalysis.test_company_is_mandatory_without_a_default`, `TestPurchaseOrderAnalysis.test_group_by_filters_cannot_be_combined`

---

<a id="e-buy-399"></a>

### E-BUY-399 · Order analysis: order lines and money columns

`report` · trigger `report:Purchase Order Analysis` · applies to Purchase Order · confidence high

Lines come from submitted orders of the company whose status is not Stopped or On Hold, ordered by `transaction_date`, filtered optionally by a list of orders, a date range (only when both dates are given), a list of statuses and the line project, and restricted by the user's permission conditions on purchase orders. Pending quantity is `qty` minus `received_qty`. Amount is `base_amount`; billed amount is `billed_amt` times the order `conversion_rate` (1 when empty); pending amount is the difference. The warehouse shown is the order header `set_warehouse`.

**Edge cases**

- Over-receipt gives a negative pending quantity and billing above the line amount gives a negative pending amount.

**Formula**

pending_qty = qty - received_qty; billed_amount = billed_amt * conversion_rate; pending_amount = base_amount - billed_amount

**Evidence** [purchase_order_analysis.py L57–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L57-L108) `get_data`

**Tests cited** `TestPurchaseOrderAnalysis.test_restricted_user_sees_only_permitted_suppliers`

---

<a id="e-buy-400"></a>

### E-BUY-400 · Order analysis: received value per order line

`report` · trigger `report:Purchase Order Analysis` · applies to Purchase Receipt, Purchase Order · confidence high

The received amount of a line is the sum of `base_amount` of submitted purchase receipt lines linked to it, returns included with negative values, and 0 when there are none. With no order lines nothing is queried. Receipts made through stock-updating invoices are not counted.

**Evidence** [purchase_order_analysis.py L111–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L111-L115) `update_received_amount`; [purchase_order_analysis.py L148–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L148-L174) `get_received_amount_data`

---

<a id="e-buy-401"></a>

### E-BUY-401 · Order analysis: billed quantity per order line

`report` · trigger `report:Purchase Order Analysis` · applies to Purchase Invoice, Purchase Order · confidence high

Billed quantity is the sum of invoice line `qty` times its `conversion_factor`, divided by the order line `conversion_factor`, so it is in the order line unit. Only submitted invoices count, and a return counts only when `update_billed_amount_in_purchase_order` is set. Lines without invoices get 0.

**Formula**

billed_qty = sum(invoice qty * invoice conversion_factor) / order line conversion_factor

**Evidence** [purchase_order_analysis.py L118–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L118-L122) `update_billed_qty`; [purchase_order_analysis.py L125–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L125-L145) `get_billed_qty_data`

**Tests cited** `TestPurchaseOrderAnalysis.test_billed_qty_leaves_out_debit_notes_that_keep_the_order_billed`

---

<a id="e-buy-402"></a>

### E-BUY-402 · Order analysis: quantities to bill, closed orders and totals

`report` · trigger `report:Purchase Order Analysis` · applies to Purchase Order · confidence high

For every line the quantity to bill is ordered quantity minus billed quantity. For a Closed order the pending quantity, quantity to bill and pending amount are set to 0. The billed and pending amounts of all lines are totalled before any grouping and shown as a donut chart of amount to bill against billed amount. Grouping by order is applied first if ticked, else grouping by item.

**Edge cases**

- Over-billing gives a negative quantity to bill.

**Formula**

qty_to_bill = qty - billed_qty

**Evidence** [purchase_order_analysis.py L190–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L190-L208) `prepare_data`; [purchase_order_analysis.py L251–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L251-L258) `prepare_chart_data`

**Tests cited** `TestPurchaseOrderAnalysis.test_closed_order_has_nothing_pending`

---

<a id="e-buy-403"></a>

### E-BUY-403 · Order analysis: grouping by purchase order

`report` · trigger `report:Purchase Order Analysis` · applies to Purchase Order · confidence high

Lines of one order merge into a row that starts as a copy of the first line, keeps the earliest required date, and adds up quantity, received, pending, billed and to-bill quantities and the amount, received amount, billed and pending amounts.

**Edge cases**

- Quantities of different units are added together; item and project shown come from the first line.
- A missing required date would be read as today when lines are compared.

**Evidence** [purchase_order_analysis.py L211–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L211-L223) `group_by_purchase_order`; [purchase_order_analysis.py L177–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L177-L187) `<module>`; [purchase_order_analysis.py L246–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L246-L248) `add_aggregated_fields`

---

<a id="e-buy-404"></a>

### E-BUY-404 · Order analysis: grouping by item

`report` · trigger `report:Purchase Order Analysis` · applies to Purchase Order, Item · confidence high

Lines merge by the combination of company, item code and unit, adding the same aggregated quantity and amount fields, and the merged rows are sorted by company, item code and unit.

**Evidence** [purchase_order_analysis.py L226–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L226-L243) `group_by_item`

**Tests cited** `TestPurchaseOrderAnalysis.test_group_by_item_across_purchase_orders`, `TestPurchaseOrderAnalysis.test_group_by_item_keeps_each_uom_apart`, `TestPurchaseOrderAnalysis.test_group_by_item_keeps_each_company_apart`

---

<a id="e-buy-405"></a>

### E-BUY-405 · Order analysis: column sets

`report` · trigger `report:Purchase Order Analysis` · applies to Purchase Order · confidence high

Grouped by item, the columns are item, unit, the quantity and amount columns and company. Otherwise they are the order columns (date, required date, order, status, supplier, project), then the item column only when not grouped by order, the quantity and amount columns, warehouse and company.

**Edge cases**

- The amount columns are formatted in the default currency of the row company.

**Evidence** [purchase_order_analysis.py L261–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L261-L273) `get_columns`; [purchase_order_analysis.py L276–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L276-L281) `get_grouped_by_item_columns`; [purchase_order_analysis.py L284–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L284-L310) `get_purchase_order_columns`; [purchase_order_analysis.py L373–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L373-L407) `get_amount_columns`

---

<a id="e-buy-406"></a>

### E-BUY-406 · Purchase order trends: run and filter validation

`report` · trigger `report:Purchase Order Trends, dashboard chart Purchase Order Trends` · applies to Purchase Order · confidence high

The report uses the shared trend engine for purchase orders: it builds columns and conditions, fetches the data and derives a line chart. A missing fiscal year defaults to the current one and a missing company to the user's default company. The report is refused for incomplete or inconsistent filters. The report definition grants it to the roles Stock User, Purchase Manager and Purchase User and adds no total row of its own. The Buying dashboard chart of the same name runs it monthly, based on Item, for the user's default company and the current fiscal year.

**Refused when**

- Fiscal year, based on, period or company is still empty: refused as mandatory.
- The fiscal year does not exist: refused.
- Based on and group by are the same: refused.
- A period basis other than bill date or posting date is passed: refused.

**Evidence** [purchase_order_trends.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_trends/purchase_order_trends.py#L10-L17) `execute`; [trends.py L62–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L62-L83) `validate_filters`; [purchase_order_trends.json L2–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_trends/purchase_order_trends.json#L2-L36) `<module>`; [purchase_order_trends.json L2–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/dashboard_chart/purchase_order_trends/purchase_order_trends.json#L2-L24) `<module>`

---

<a id="e-buy-407"></a>

### E-BUY-407 · Purchase order trends: which orders are counted

`report` · trigger `report:Purchase Order Trends` · applies to Purchase Order · confidence high

Only submitted orders of the company with `transaction_date` inside the fiscal year are counted. Closed orders are left out unless `include_closed_orders` is ticked, the user's permission conditions apply, an item filter restricts the lines, and when based on Project lines with an empty project are left out. Quantities are the line `stock_qty` and amounts the company-currency `base_net_amount`.

**Evidence** [purchase_order_trends.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_trends/purchase_order_trends.py#L14-L15) `execute`; [trends.py L105–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L105-L129) `get_conditions`; [trends.py L132–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L132-L145) `get_base_query`; [trends.py L303–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L303-L306) `period_wise_columns_query`; [trends.py L93–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L93-L101) `get_trans_date`

**Tests cited** `TestPurchaseOrderTrends.test_restricted_user_sees_only_permitted_orders`, `TestPurchaseOrderTrends.test_item_filter_restricts_rows`, `TestPurchaseOrderTrends.test_based_on_project_leaves_out_rows_without_a_project`

---

<a id="e-buy-408"></a>

### E-BUY-408 · Purchase order trends: chart of amounts per period

`report` · trigger `report:Purchase Order Trends` · applies to Purchase Order · confidence high

With no data there is no chart. Otherwise the chart takes, from each row, the amount column of every period, skipping the leading descriptive columns (3 when based on Supplier, 2 for Item, 1 otherwise, plus 1 when grouped) and the two total columns. Empty values count as 0 and the values are summed per period. The grand total row is skipped, and when grouped, rows with an empty group value (the per-key subtotal rows) are skipped so nothing is counted twice. Labels are the period column titles with the amount suffix removed.

**Edge cases**

- The grand total row is recognised by its translated label.
- Removing the suffix matches only the English text of it.
- The shared engine always appends a total row, so the data is never empty and a chart of zeros is returned when no order matches.

**Evidence** [purchase_order_trends.py L20–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_trends/purchase_order_trends.py#L20-L70) `get_chart_data`; [trends.py L228–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L228-L245) `get_data`

---

<a id="e-buy-409"></a>

### E-BUY-409 · Requested items report: run sequence

`report` · trigger `report:Requested Items to Order and Receive` · applies to Material Request · confidence high

Without filters the report returns empty results. Otherwise it validates the dates, builds the columns, queries the rows, and prepares the chart and optional grouping. The report definition grants it to the roles Purchase Manager, Stock Manager, Stock User and Purchase User and adds a total row.

**Evidence** [requested_items_to_order_and_receive.py L15–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/requested_items_to_order_and_receive/requested_items_to_order_and_receive.py#L15-L27) `execute`; [requested_items_to_order_and_receive.json L2–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/requested_items_to_order_and_receive/requested_items_to_order_and_receive.json#L2-L35) `<module>`

---

<a id="e-buy-410"></a>

### E-BUY-410 · Requested items report: date validation

`validation` · trigger `report:Requested Items to Order and Receive` · applies to Material Request · confidence high

The from and to dates are compared, a missing date being converted to today. A to date without a from date, or a to date before the from date, is refused.

**Refused when**

- The converted from date is later than the converted to date: refused by the shared date range check.
- A to date is given without a from date: refused saying both dates are required.
- The to date is before the from date: refused.

**Edge cases**

- A past `to_date` given without a `from_date` is refused by the shared range check, because the missing date counts as today, before the both-dates message is reached.
- The later check that the to date is before the from date cannot fire after the shared check has passed.

**Evidence** [requested_items_to_order_and_receive.py L30–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/requested_items_to_order_and_receive/requested_items_to_order_and_receive.py#L30-L37) `validate_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [data.py L345–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L345-L347) `days_diff`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

**Tests cited** `TestRequestedItemsToOrderAndReceive.test_date_range`

---

<a id="e-buy-411"></a>

### E-BUY-411 · Requested items report: quantities per request and item

`report` · trigger `report:Requested Items to Order and Receive` · applies to Material Request · confidence high

Rows cover submitted Purchase material requests whose status is not Stopped and whose `per_received` is below 100, one row per request and item code, ordered by transaction date and schedule date. Quantity, stock quantity, ordered and received quantities are sums with empty values as 0. Quantity to receive is stock quantity minus received quantity, and quantity to order is stock quantity minus ordered quantity. Optional filters are the date range (only with both dates), company, request and item code.

**Edge cases**

- Other fields of a merged row, such as unit and description, come from one of its lines.
- No record-level permission condition is added.
- Over-ordering or over-receipt gives negative figures.
- The `per_received` test is made on the whole request, so fully received lines of a partly received request are still listed.

**Formula**

qty_to_receive = sum(stock_qty) - sum(received_qty); qty_to_order = sum(stock_qty) - sum(ordered_qty)

**Evidence** [requested_items_to_order_and_receive.py L40–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/requested_items_to_order_and_receive/requested_items_to_order_and_receive.py#L40-L80) `get_data`; [requested_items_to_order_and_receive.py L83–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/requested_items_to_order_and_receive/requested_items_to_order_and_receive.py#L83-L98) `get_conditions`

**Tests cited** `TestRequestedItemsToOrderAndReceive.test_ordered_received_material_requests`

---

<a id="e-buy-412"></a>

### E-BUY-412 · Requested items report: item totals and grouping by request

`report` · trigger `report:Requested Items to Order and Receive` · applies to Material Request, Item · confidence high

Item totals for the chart are kept per item code across requests: the first row is rounded to the default float precision (2 when unset) and later rows are added unrounded. When grouping by material request, rows of a request merge into a copy of its first row with the earliest required date and the six quantity fields added up; otherwise the rows are returned as queried.

**Settings**

- Default `float_precision` sets the rounding of the first item total.

**Edge cases**

- Grouping adds quantities of different items and units.

**Evidence** [requested_items_to_order_and_receive.py L107–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/requested_items_to_order_and_receive/requested_items_to_order_and_receive.py#L107-L150) `prepare_data`; [requested_items_to_order_and_receive.py L101–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/requested_items_to_order_and_receive/requested_items_to_order_and_receive.py#L101-L104) `update_qty_columns`

**Tests cited** `TestRequestedItemsToOrderAndReceive.test_group_by_material_request_leaves_out_request_uom_qty`

---

<a id="e-buy-413"></a>

### E-BUY-413 · Requested items report: chart

`report` · trigger `report:Requested Items to Order and Receive` · applies to Material Request, Item · confidence high

The chart is a stacked bar of quantity to order, ordered, received and to receive for at most 30 items, taken in the order they first appear in the rows rather than by size.

**Evidence** [requested_items_to_order_and_receive.py L153–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/requested_items_to_order_and_receive/requested_items_to_order_and_receive.py#L153-L181) `prepare_chart_data`

---

<a id="e-buy-414"></a>

### E-BUY-414 · Requested items report: columns

`report` · trigger `report:Requested Items to Order and Receive` · applies to Material Request · confidence high

Every view shows request, date, required date, stock-unit quantity, ordered, received, to receive, to order and company. Unless grouped by request it also shows item code, name, description, unit, stock unit and requested quantity.

**Edge cases**

- The requested quantity column is excluded from the total row.

**Evidence** [requested_items_to_order_and_receive.py L184–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/requested_items_to_order_and_receive/requested_items_to_order_and_receive.py#L184-L279) `get_columns`; [requested_items_to_order_and_receive.py L221–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/requested_items_to_order_and_receive/requested_items_to_order_and_receive.py#L221-L228) `get_columns`

---

<a id="e-buy-415"></a>

### E-BUY-415 · Subcontract summary: run and order selection

`report` · trigger `report:Subcontract Order Summary` · applies to Subcontracting Order, Purchase Order · confidence high

After the date range check, orders of the chosen `order_type` are read with the permission-checked list query: submitted, `transaction_date` between the from and to dates, optionally a given order and company, and for purchase orders only those of the older subcontracting flow (`is_old_subcontracting_flow`). One result is returned per order line with its order, item, quantity, received quantity, status and supplier. With no orders the report is empty. The report definition grants it to the roles Stock User, Purchase Manager and Purchase User and adds no total row. No filter is applied on order status, supplier or received percentage, so Closed and fully received orders are listed together with open ones. The order name and company restrict the list only when a value is supplied, each as an exact match.

**Conditions**

- The filters are built from `order_type`, `from_date`, `to_date`, `name` and `company`.

**Refused when**

- The from date is later than the to date: refused saying the from date must come first.

**Porting notes**

- The order type taken from the filter is used as the document type and table name without a server-side check of allowed values.

**Evidence** [subcontract_order_summary.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontract_order_summary/subcontract_order_summary.py#L11-L18) `execute`; [subcontract_order_summary.py L21–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontract_order_summary/subcontract_order_summary.py#L21-L30) `get_data`; [subcontract_order_summary.py L33–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontract_order_summary/subcontract_order_summary.py#L33-L47) `get_subcontracted_orders`; [subcontract_order_summary.py L50–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontract_order_summary/subcontract_order_summary.py#L50-L68) `get_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [subcontract_order_summary.json L2–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontract_order_summary/subcontract_order_summary.json#L2-L33) `<module>`

**Tests cited** `TestSubcontractOrderSummary.test_restricted_user_sees_only_permitted_suppliers`

---

<a id="e-buy-416"></a>

### E-BUY-416 · Subcontract summary: supplied materials of the orders

`report` · trigger `report:Subcontract Order Summary` · applies to Subcontracting Order, Purchase Order · confidence high

When the order list is not empty, the submitted supplied-material rows of those orders are read, without permission filtering, from Purchase Order Item Supplied for purchase orders and from Subcontracting Order Supplied Item otherwise. Each row carries the finished item, the raw material, the required, supplied, returned, total supplied and consumed quantities and the order line reference. The rows are grouped by order, `reference_name` and `main_item_code`. With no orders nothing is read.

**Conditions**

- Only rows with `docstatus` 1 whose parent is one of the listed orders are read.

**Edge cases**

- `total_supplied_qty` is read, but the report has no column for it; the Supplied Qty column shows `supplied_qty`.

**Evidence** [subcontract_order_summary.py L71–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontract_order_summary/subcontract_order_summary.py#L71-L100) `get_supplied_items`; [subcontract_order_summary.py L160–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontract_order_summary/subcontract_order_summary.py#L160-L171) `get_columns`

---

<a id="e-buy-417"></a>

### E-BUY-417 · Subcontract summary: joining materials to order lines

`report` · trigger `report:Subcontract Order Summary` · applies to Subcontracting Order, Purchase Order · confidence high

Order lines are keyed by order, line identifier and item code, and each takes the material rows with the matching key. A line with no material rows appears alone. Otherwise the first material row is merged into the line's row and each further material row appears on its own, carrying only the order number besides the material figures.

**Edge cases**

- A material row whose order, order line reference and finished item match no listed order line is left out of the report.
- Figures are shown as stored; no rounding, netting or totalling is applied by the report code.

**Evidence** [subcontract_order_summary.py L103–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontract_order_summary/subcontract_order_summary.py#L103-L116) `prepare_subcontracted_data`; [subcontract_order_summary.py L119–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontract_order_summary/subcontract_order_summary.py#L119-L131) `get_subcontracted_data`

**Tests cited** `TestSubcontractOrderSummary.test_every_raw_material_row_has_its_order`, `TestSubcontractOrderSummary.test_order_row_without_supplied_materials_is_listed`

---

<a id="e-buy-418"></a>

### E-BUY-418 · Finished goods pending from subcontractors: run and order selection

`report` · trigger `report:Subcontracted Item To Be Received` · applies to Subcontracting Order, Purchase Order · confidence high

After the date range check, submitted orders of the chosen `order_type` for the given supplier, with `transaction_date` within the range and status not Closed, are read without permission filtering; purchase orders must also be of the older subcontracting flow.

**Refused when**

- The from date is later than the to date: refused by the shared date range check.

**Edge cases**

- A second comparison of the two dates only shows a message and does not stop the report; the earlier refusal makes it practically unreachable.
- No company filter is applied and completed orders are not excluded by status, so the orders of every company for that supplier are considered.

**Evidence** [subcontracted_item_to_be_received.py L11–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontracted_item_to_be_received/subcontracted_item_to_be_received.py#L11-L19) `execute`; [subcontracted_item_to_be_received.py L82–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontracted_item_to_be_received/subcontracted_item_to_be_received.py#L82-L96) `get_subcontract_orders`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestSubcontractedItemToBeReceived.test_closed_order_is_not_listed`, `TestSubcontractedItemToBeReceived.test_one_day_range_is_accepted`

---

<a id="e-buy-419"></a>

### E-BUY-419 · Finished goods pending from subcontractors: pending lines

`report` · trigger `report:Subcontracted Item To Be Received` · applies to Subcontracting Order, Purchase Order · confidence high

All lines of the selected orders are read, and a line is listed only when its `received_qty` is strictly less than its `qty`. The row shows the order, its date (a hidden column), the supplier, the line's item code and name as the finished good, the required quantity `qty`, the received quantity and `qty` minus `received_qty` as the pending quantity. No rounding is applied, and with no selected orders the report is empty.

**Edge cases**

- Fully received and over-received lines are omitted.
- A very small binary remainder still counts as pending.
- For purchase orders every line of a qualifying order is considered.

**Formula**

pending_qty = qty - received_qty

**Evidence** [subcontracted_item_to_be_received.py L62–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontracted_item_to_be_received/subcontracted_item_to_be_received.py#L62-L79) `get_data`; [subcontracted_item_to_be_received.py L99–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontracted_item_to_be_received/subcontracted_item_to_be_received.py#L99-L104) `get_subcontract_order_supplied_item`; [subcontracted_item_to_be_received.py L31–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontracted_item_to_be_received/subcontracted_item_to_be_received.py#L31-L31) `get_columns`

**Tests cited** `TestSubcontractedItemToBeReceived.test_pending_and_received_qty`

---

<a id="e-buy-420"></a>

### E-BUY-420 · Materials to transfer: run and order selection

`report` · trigger `report:Subcontracted Raw Materials To Be Transferred` · applies to Subcontracting Order, Purchase Order · confidence high

After the date range check, the report reads, without permission filtering, the submitted orders of the chosen `order_type` for the given supplier whose `transaction_date` lies within the from and to dates (both included), whose status is not Closed and whose `per_received` is below 100; purchase orders must also be of the older subcontracting flow. The supplied-material table (Purchase Order Item Supplied for purchase orders, else Subcontracting Order Supplied Item) is joined to these orders with a left join, giving one row per supplied material with its raw material item, `required_qty`, `supplied_qty` and `returned_qty`. No company filter is applied.

**Refused when**

- The from date is later than the to date: refused by the shared date range check.

**Edge cases**

- A second comparison of the two dates only shows a message and does not stop the report.
- An order with no supplied-material row still produces one joined row whose material figures are empty. The pending-quantity step then compares a number with the empty required quantity, which the language does not allow, so the report fails with an error instead of returning.

**Evidence** [subcontracted_raw_materials_to_be_transferred.py L11–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontracted_raw_materials_to_be_transferred/subcontracted_raw_materials_to_be_transferred.py#L11-L19) `execute`; [subcontracted_raw_materials_to_be_transferred.py L66–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontracted_raw_materials_to_be_transferred/subcontracted_raw_materials_to_be_transferred.py#L66-L97) `get_order_items_to_supply`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [query.py L2243–2252](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L2243-L2252) `ChildTableField.apply_join`; [query.py L2155–2169](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L2155-L2169) `DynamicTableField.parse`; [subcontracted_raw_materials_to_be_transferred.py L56–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontracted_raw_materials_to_be_transferred/subcontracted_raw_materials_to_be_transferred.py#L56-L58) `get_data`

**Tests cited** `TestSubcontractedItemToBeTransferred.test_closed_order_is_not_listed`, `TestSubcontractedItemToBeTransferred.test_one_day_range_is_accepted`

---

<a id="e-buy-421"></a>

### E-BUY-421 · Materials to transfer: pending quantity

`report` · trigger `report:Subcontracted Raw Materials To Be Transferred` · applies to Subcontracting Order, Purchase Order · confidence high

For each material row the net transferred quantity is supplied minus returned quantity, empty values counting as 0. The row is listed only when that net figure is less than the required quantity, with the shortfall as pending quantity, never below 0.

**Edge cases**

- The transferred quantity column still shows the gross supplied quantity.
- The difference is not rounded, so a binary remainder can list a material as pending with a very small quantity.
- The returned quantity can make the net transferred figure lower than zero, in which case the pending quantity exceeds the required quantity.

**Formula**

pending = max(reqd_qty - (transferred_qty - returned_qty), 0)

**Evidence** [subcontracted_raw_materials_to_be_transferred.py L52–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontracted_raw_materials_to_be_transferred/subcontracted_raw_materials_to_be_transferred.py#L52-L63) `get_data`

**Tests cited** `TestSubcontractedItemToBeTransferred.test_pending_and_transferred_qty`

---

<a id="e-buy-422"></a>

### E-BUY-422 · Quotation comparison: run and filter defaults

`report` · trigger `report:Supplier Quotation Comparison` · applies to Supplier Quotation · confidence high

The report checks the date range, returns empty results without filters, and fills an empty `categorize_by` from the older `group_by` value by replacing the words Group by with Categorize by. It then returns columns, rows, a colour legend message about validity dates and the chart.

**Refused when**

- The from date is later than the to date: refused by the shared date range check.

**Evidence** [supplier_quotation_comparison.py L15–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L15-L28) `execute`; [supplier_quotation_comparison.py L31–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L31-L34) `validate_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-buy-423"></a>

### E-BUY-423 · Quotation comparison: quotation lines selected

`report` · trigger `report:Supplier Quotation Comparison` · applies to Supplier Quotation · confidence high

Lines of quotations of the company with `transaction_date` between the from and to dates are read with permission checks, ordered by date and item code. Status Draft keeps draft lines, Submitted keeps submitted lines and blank keeps both, never cancelled ones. Optional filters are item, a list of quotations, the request for quotation and a list of suppliers. Order status Not Ordered excludes quotations whose stored status is Partially Ordered or Ordered; another order status must equal the stored status. Quotations with stored status Expired are left out unless `include_expired` is set.

**Edge cases**

- A quotation past its validity but not yet marked Expired is still shown.
- The order status choice Not Ordered keeps every other stored status, for example Draft and Stopped quotations, subject to the other filters.
- The draft or submitted filter and the item, quotation and request filters are applied to the quotation lines; the supplier, company, date and order status filters to the quotation itself.

**Evidence** [supplier_quotation_comparison.py L37–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L37-L102) `get_data`

**Tests cited** `TestSupplierQuotationComparison.test_supplier_restricted_user_sees_only_that_suppliers_quotes`, `TestSupplierQuotationComparison.test_order_status_and_filter`

---

<a id="e-buy-424"></a>

### E-BUY-424 · Quotation comparison: row figures and grouping

`report` · trigger `report:Supplier Quotation Comparison` · applies to Supplier Quotation · confidence high

Rows are grouped by supplier only when `categorize_by` is Categorize by Supplier, and by item code in every other case. `price` is the line `amount`, and the company-currency `base_amount` and `base_rate` are taken from the line, each of these three rounded to the default `float_precision` (2 when unset or zero); the quantity is not rounded. Each row also carries the quotation, units, currencies, the company default currency, the request for quotation, `valid_till`, `lead_time_days` and the order status, which is Partially Ordered or Ordered when the stored status is one of those and Not Ordered otherwise. Only the first row of a group shows the group value; in the other rows that column is blank. Rows of one group stay in the query order (quotation date, then item code).

**Settings**

- Default `float_precision` controls the rounding.

**Edge cases**

- Groups are collected into a set, so the order of the groups in the result is not defined and can differ between runs.

**Evidence** [supplier_quotation_comparison.py L105–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L105-L174) `prepare_data`; [supplier_quotation_comparison.py L191–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L191-L192) `get_order_status`

**Tests cited** `TestSupplierQuotationComparison.test_order_status_and_filter`

---

<a id="e-buy-425"></a>

### E-BUY-425 · Quotation comparison: price per stock unit

`calculation` · trigger `report:Supplier Quotation Comparison` · applies to Supplier Quotation · confidence high

The price per stock unit is the line value divided by its `stock_qty`. For a line with a zero or empty stock quantity, such as a unit price line, it is the unit rate divided by `conversion_factor`, with an empty or zero factor counting as 1. It is computed once in quotation currency (`price_per_unit`) from the rounded `price` and the stored `rate`, and once in company currency (`base_price_per_unit`) from the rounded `base_amount` and rounded `base_rate`. The quotient itself is not rounded.

**Formula**

per unit = amount / stock_qty, else rate / (conversion_factor or 1)

**Evidence** [supplier_quotation_comparison.py L185–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L185-L188) `get_price_per_stock_unit`; [supplier_quotation_comparison.py L140–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L140-L141) `prepare_data`; [supplier_quotation_comparison.py L128–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L128-L136) `prepare_data`

**Tests cited** `TestSupplierQuotationComparison.test_unit_price_quote_is_compared_by_rate`

---

<a id="e-buy-426"></a>

### E-BUY-426 · Quotation comparison: cheapest quote flag

`report` · trigger `report:Supplier Quotation Comparison` · applies to Supplier Quotation, Item · confidence high

When rows are grouped by item, or an item filter is set, every row whose company-currency price per stock unit equals the minimum for its item is flagged as cheapest; ties are all flagged. The browser shows the flagged price per unit in green.

**Edge cases**

- The comparison uses the unrounded company-currency price per stock unit and exact equality; that figure has no column of its own, so the highlighted cell is the quotation-currency price per stock unit.
- Grouped by supplier without an item filter, no row is flagged. The flag is worked out over the rows that passed the report filters only.

**Evidence** [supplier_quotation_comparison.py L177–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L177-L182) `flag_cheapest_quotes`; [supplier_quotation_comparison.py L161–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L161-L162) `prepare_data`; [supplier_quotation_comparison.js L129–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.js#L129-L130) `<module>`

**Tests cited** `TestSupplierQuotationComparison.test_cheapest_quote_is_compared_in_company_currency`, `TestSupplierQuotationComparison.test_cheapest_quote_is_flagged_across_suppliers_when_categorized_by_supplier`

---

<a id="e-buy-427"></a>

### E-BUY-427 · Quotation comparison: chart for a single item

`report` · trigger `report:Supplier Quotation Comparison` · applies to Supplier Quotation · confidence high

Only when an item filter is set is a bar chart built. Its labels are the distinct suppliers, in no defined order, and it has one series per distinct quoted quantity, sorted ascending. A supplier's value for a quantity is the lowest rounded company-currency line amount (`base_amount`, a line total rather than a unit price) that it quoted for that quantity, or empty when it did not quote it. Each series is named from the company currency symbol and the quantity. Without an item filter no chart data is returned.

**Edge cases**

- The series name is built by joining the currency symbol to text with no fallback, so a company currency without a stored symbol would make the report fail.

**Open questions**

- Whether a currency with no symbol returns a null value (failure) or empty text (no failure) depends on how the record was stored.

**Evidence** [supplier_quotation_comparison.py L195–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L195-L221) `prepare_chart_data`; [supplier_quotation_comparison.py L147–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L147-L151) `prepare_data`; [supplier_quotation_comparison.py L170–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L170-L172) `prepare_data`

**Tests cited** `TestSupplierQuotationComparison.test_chart_keeps_the_cheaper_of_two_quotes_for_the_same_qty`

---

<a id="e-buy-428"></a>

### E-BUY-428 · Quotation comparison: columns

`report` · trigger `report:Supplier Quotation Comparison` · applies to Supplier Quotation · confidence high

The report columns start with Supplier then Item, reversed to Item then Supplier only when `categorize_by` is exactly Categorize by Item. They continue with unit, quantity, stock unit, currency, `price`, `price_per_unit` (quotation currency per stock unit), `base_amount`, `base_rate`, the quotation, order status, validity date, lead time in days and request for quotation. The `base_rate` column is headed as a price per unit in company currency, but it is the company-currency rate per transaction unit, not per stock unit. No column shows the company-currency price per stock unit.

**Edge cases**

- With `categorize_by` empty the rows are grouped by item while the Supplier column still comes first.

**Evidence** [supplier_quotation_comparison.py L224–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L224-L322) `get_columns`; [supplier_quotation_comparison.py L111–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L111-L113) `prepare_data`; [supplier_quotation_comparison.py L135–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L135-L141) `prepare_data`

---

<a id="e-buy-429"></a>

### E-BUY-429 · Setting an item default supplier from the comparison

`integration` · trigger `api:erpnext.buying.report.supplier_quotation_comparison.supplier_quotation_comparison.set_default_supplier` · applies to Item, Supplier · confidence medium

The externally callable method requires write permission on the item, then sets `default_supplier` on the Item Default row of that item for the given company. The report offers it through a dialog limited in the browser to suppliers and items present in the results.

**Refused when**

- The user may not write the item: the permission check refuses the call.

**Edge cases**

- When the item has no default row for that company nothing is updated, and the browser still reports success.
- The supplier and company values are not validated by this method.

**Evidence** [supplier_quotation_comparison.py L338–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L338-L346) `set_default_supplier`; [supplier_quotation_comparison.js L202–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.js#L202-L216) `<module>`

---

<a id="e-buy-430"></a>

### E-BUY-430 · Legend of the validity date colours in the quotation comparison

`report` · trigger `report:Supplier Quotation Comparison` · applies to Supplier Quotation · confidence high

The report returns, with its rows, a message that explains the colours of the `valid_till` column: orange is labelled as expiring in a week or less and red as expiring today or already expired. The colouring itself is rule [E-BUY-220](/kb/rules/e-buy-2/#e-buy-220). Because that rule already turns a date red when it is 1 day after today, a quotation expiring tomorrow is red although the legend says today or earlier.

**Evidence** [supplier_quotation_comparison.js L118–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.js#L118-L127) `<module>`; [supplier_quotation_comparison.py L325–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L325-L335) `get_message`; [supplier_quotation_comparison.py L26–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L26-L28) `execute`

---

<a id="e-buy-431"></a>

### E-BUY-431 · Assigning outstanding request quantities to document rows

`calculation` · trigger `client` · applies to Purchase Order, Supplier Quotation, Request for Quotation, Material Request · confidence high

In the browser, request lines returned by the server (see [E-BUY-020](/kb/rules/e-buy-1/#e-buy-020)) are assigned to document rows of the same item that have no `material_request_item`. Rows are visited in order, including rows appended during the run. For each returned line with a positive remaining quantity, a matching row with a positive unassigned quantity takes the request link `material_request`, the line link `material_request_item`, the smaller of the two quantities as `qty`, and a `stock_qty` of that quantity times `conversion_factor`; the same amount is deducted from the returned line. If part of the row quantity is left over, a copy of the whole row is appended with that quantity, the next row index, a recomputed `stock_qty` and empty request links, so that it can receive further request lines. Each assignment and split is announced, the item grid is refreshed and nothing is saved.

**Conditions**

- The Purchase Order action `Link to Material Request` sends only the item codes of rows without `material_request`; the shared action used on Supplier Quotation and Request for Quotation sends the item code of every row.
- The Purchase Order action stops if the server call raised an error.

**Refused when**

- In the shared action, when no pending Material Request is found for the items, the action stops with a notice. The Purchase Order action silently does nothing in that case.

**Edge cases**

- The request remainder is the request quantity minus its ordered quantity and is compared with the row quantity without converting units of measure, so different units give wrong allocations.
- The handlers do not recompute row amounts or document totals after changing quantities.

**Porting notes**

- The appended row is a field-by-field copy of the source row, including identity fields, before the index, quantities and links are overwritten.

**Formula**

assigned = min(unassigned row qty, remaining request qty); stock_qty = assigned x conversion_factor

**Evidence** [buying.js L547–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L547-L605) `<module>`; [purchase_order.js L588–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L588-L654) `<module>`; [utils.py L176–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L176-L185) `get_linked_material_requests`

---

<a id="e-buy-432"></a>

### E-BUY-432 · Supplier form sections that are hidden or shown only after saving

`data-model` · trigger `client` · applies to Supplier · confidence high

In the Supplier definition the section `primary_address_and_contact_detail_section` is hidden, so the fields placed in it (`supplier_primary_address`, `primary_address`, `supplier_primary_contact`, `mobile_no` and `email_id`) are not shown by the definition itself. The tab `overview_tab` (holding `overview_html`), the tab `items_tab` (holding `frequently_bought_html` and `party_specific_items_html`) and the section `address_contacts` (holding `address_html` and `contact_html`) are shown only when the record has already been saved. The child table `accounts` lies outside these and has no such condition. The section `rfq_and_purchase_order_settings_section`, which holds the warn and prevent flags, is also hidden.

**Evidence** [supplier.json L420–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L420-L466) `<module>`; [supplier.json L607–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L607-L611) `<module>`; [supplier.json L98–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L98-L103) `<module>`; [supplier.json L342–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L342-L349) `<module>`; [supplier.json L473–478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L473-L478) `<module>`; [supplier.py L29–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L29-L92) `Supplier`; [supplier.json L13–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L13-L96) `<module>`

---

<a id="e-buy-433"></a>

### E-BUY-433 · Request for quotation email sections appear only when a supplier is marked for email

`data-model` · trigger `client` · applies to Request for Quotation · confidence high

On the Request for Quotation two sections are shown only when at least one row of `suppliers` has `send_email` on. The first, `supplier_response_section`, holds `email_template`, the `preview` button, `html_llwp`, `send_attached_files` and `send_document_print`. The second, `sec_break_email_2`, holds `subject`, `use_html` (itself hidden), `message_for_supplier` and `mfs_html`. When no supplier row is marked for email these fields are not visible on the form, although their values remain on the document. The header `schedule_date`, `incoterm` and `billing_address` sit outside both sections and are not affected.

**Evidence** [request_for_quotation.json L139–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.json#L139-L157) `<module>`; [request_for_quotation.json L266–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.json#L266-L362) `<module>`; [request_for_quotation.py L33–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L33-L78) `RequestforQuotation`; [request_for_quotation.json L11–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.json#L11-L54) `<module>`

---

<a id="e-buy-434"></a>

### E-BUY-434 · Closed or held Material Requests block the order

`validation` · trigger `validate, on_cancel` · applies to Purchase Order, Material Request · confidence high

When a Purchase Order is validated and when it is cancelled, the statuses of all Material Requests linked on its rows through `material_request` are read once per request. If any of them is Closed or On Hold, the operation is refused with one message line for each such request. Rows without a request link are ignored.

**Refused when**

- One or more linked Material Requests are Closed or On Hold: the save or cancellation is refused, naming each request and its status.

**Evidence** [purchase_order.py L227–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L227-L227) `PurchaseOrder.validate`; [purchase_order.py L622–622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L622-L622) `PurchaseOrder.on_cancel`; [stock_controller.py L2859–2894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2859-L2894) `StockController.check_for_on_hold_or_closed_status`

---

<a id="e-buy-435"></a>

### E-BUY-435 · Who may download a request for quotation PDF

`permission` · trigger `api:erpnext.buying.doctype.request_for_quotation.request_for_quotation.get_pdf` · applies to Request for Quotation · confidence high

The `get_pdf` action ([E-BUY-248](/kb/rules/e-buy-3/#e-buy-248)) loads the request and applies the given supplier's part numbers before any permission check; the check is made inside the framework's `download_pdf`. It lets the download through when the framework flag `ignore_print_permissions` is set, when the user has read or print permission on the document, when website permission is granted, or when a valid print key is supplied. Otherwise the download is refused. No check requires the named supplier to be on the request.

**Refused when**

- A user with none of these grounds is refused print permission.

**Evidence** [request_for_quotation.py L668–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L668-L688) `get_pdf`; [print_format.py L416–417](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/print_format.py#L416-L417) `download_pdf`; [printview.py L612–626](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/www/printview.py#L612-L626) `validate_print_permission`

---

<a id="e-buy-438"></a>

### E-BUY-438 · Payable and advance accounts must share a currency; currency reference used

`validation` · trigger `validate` · applies to Supplier · confidence high

Beyond the checks in [E-BUY-263](/kb/rules/e-buy-3/#e-buy-263) and [E-BUY-264](/kb/rules/e-buy-3/#e-buy-264), saving a supplier is refused when an account row has both a payable account and an advance account and their currencies differ. The billing currency check of [E-BUY-263](/kb/rules/e-buy-3/#e-buy-263) compares `default_currency` with the account currency and with the currency of the user's default Company when one is set, and only otherwise with the currency of the row's company. The check of [E-BUY-264](/kb/rules/e-buy-3/#e-buy-264) always uses the row company's currency, so on a multi-company site the two can use different reference currencies.

**Refused when**

- The payable account and the advance account of one row are in different currencies.
- The billing currency matches neither the account currency nor the reference company currency.

**Evidence** [supplier.py L163–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L163-L173) `Supplier.validate`; [party.py L690–713](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L690-L713) `validate_party_accounts`; [transaction_base.py L410–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L410-L425) `TransactionBase.validate_currency_for_receivable_payable_and_advance_account`

---

<a id="e-buy-439"></a>

### E-BUY-439 · Bulk conversion of supplier quotations into purchase orders

`automation` · trigger `called-by:erpnext.utilities.bulk_transaction.task` · applies to Supplier Quotation, Purchase Order · confidence high

The bulk transaction tool converts each selected supplier quotation into a purchase order with the same mapping as the single action, passing only the quotation name, so all eligible lines are taken. A returned order gets its title set and is inserted as a new record with validation and mandatory-field checks switched off.

**Edge cases**

- The refusals of the mapping itself, such as an expired or unsubmitted quotation, still apply.

**Porting notes**

- Orders created this way are stored without the usual draft validation.

**Evidence** [bulk_transaction.py L199–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L199-L201) `task`; [bulk_transaction.py L218–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L218-L227) `task`; [supplier_quotation.py L272–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L272-L273) `make_purchase_order`

---

<a id="e-buy-440"></a>

### E-BUY-440 · What the deprecated invoice mapping leaves undone

`integration` · trigger `api:erpnext.buying.doctype.supplier_quotation.supplier_quotation.make_purchase_invoice` · applies to Supplier Quotation, Purchase Invoice · confidence high

This completes [E-BUY-326](/kb/rules/e-buy-3/#e-buy-326). The deprecated invoice mapping runs no default filling and no tax or total recalculation after copying, and it does not skip quotation lines already present in a target invoice, so mapping the same quotation twice into one draft repeats its lines. The user needs create permission on the Purchase Invoice and read permission on the quotation. The draft is returned unsaved.

**Refused when**

- The user lacks create permission on the invoice or read permission on the quotation: refused by the framework permission check.

**Evidence** [supplier_quotation.py L341–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L341-L358) `make_purchase_invoice`; [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`; [mapper.py L164–175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L164-L175) `get_mapped_doc`

---

<a id="e-buy-441"></a>

### E-BUY-441 · Linked documents shown on a supplier quotation

`report` · trigger `called-by:dashboard connections` · applies to Supplier Quotation · confidence high

The connections panel of a supplier quotation lists Purchase Order and Quotation records that refer to it through `supplier_quotation`, and Auto Repeat records that refer to it through `reference_document`. Material Request, Request for Quotation and Project are found from the quotation's own item rows.

**Evidence** [supplier_quotation_dashboard.py L4–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation_dashboard.py#L4-L18) `get_data`

---

<a id="e-buy-443"></a>

### E-BUY-443 · The standings list has no row limit

`integration` · trigger `api:erpnext.buying.doctype.supplier_scorecard_standing.supplier_scorecard_standing.get_standings_list` · applies to Supplier Scorecard Standing · confidence high

This completes [E-BUY-206](/kb/rules/e-buy-2/#e-buy-206). The standings list is read with the user's own permissions, returns only names and sets no row limit of its own.

**Evidence** [supplier_scorecard_standing.py L42–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_standing/supplier_scorecard_standing.py#L42-L46) `get_standings_list`; [db_query.py L191–192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L191-L192) `DatabaseQuery.execute`

---

<a id="e-buy-444"></a>

### E-BUY-444 · Purchase analytics report runs the shared analytics engine

`report` · trigger `report:Purchase Analytics, client` · applies to Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

The report refuses a from date later than the to date and then runs the Sales Analytics engine once with the given filters; the engine behaviour is described by [E-SELL-REST-170](/kb/rules/e-sell-rest-2/#e-sell-rest-170) to [E-SELL-REST-194](/kb/rules/e-sell-rest-2/#e-sell-rest-194). The special All mode of the sales report is not applied. The report definition grants it to the roles Purchase Manager and Purchase User and asks for a total row, which the engine suppresses for group trees ([E-SELL-REST-172](/kb/rules/e-sell-rest-2/#e-sell-rest-172)). The supplier overview opens it preset to the Supplier tree for that supplier, based on Purchase Invoice, measured by value, for the overview company and period range.

**Refused when**

- The from date is later than the to date: refused saying the from date must come first.

**Evidence** [purchase_analytics.py L9–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_analytics/purchase_analytics.py#L9-L12) `execute`; [utils.py L42–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L42-L43) `validate_date_range`; [purchase_analytics.json L2–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_analytics/purchase_analytics.json#L2-L28) `<module>`; [supplier_overview.js L264–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/supplier_overview.js#L264-L275) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-446"></a>

### E-BUY-446 · Default supplier is written directly to the item default rows

`integration` · trigger `api:erpnext.buying.report.supplier_quotation_comparison.supplier_quotation_comparison.set_default_supplier` · applies to Item · confidence high

The write described in rule [E-BUY-429](/kb/rules/e-buy-4/#e-buy-429) is a direct database update of every Item Default row whose `parent` is the item and whose `company` is the given company. The Item document is not loaded or saved, so none of its validation or document events run, and the method adds no row when none matches.

**Conditions**

- The caller holds write permission on that item.

**Refused when**

- The caller may not write the item: the permission check raises and nothing is changed.

**Evidence** [supplier_quotation_comparison.py L339–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L339-L346) `set_default_supplier`; [database.py L969–973](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L969-L973) `Database.set_value`

---
