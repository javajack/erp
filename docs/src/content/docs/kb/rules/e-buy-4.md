---
title: "E-BUY: rules 361 to 431"
description: "Rule catalogue for Buying, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Buying](/kb/trade/e-buy/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-buy-361"></a>

### E-BUY-361 · Variable: total item days

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Total item days is the sum, over lines of submitted purchase orders of the supplier that are scheduled within the period and not yet fully received, of the days from the schedule date to the period end times the full ordered `qty`. It is zero when there are none.

**Edge cases**

- Receipt state is the current one, not the state at the period end.
- No company filter applies.

**Formula**

sum((end_date - schedule_date) * qty) over lines with received_qty &lt; qty

**Evidence** [supplier_scorecard_variable.py L63–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L63-L78) `get_item_workdays`

---

<a id="e-buy-362"></a>

### E-BUY-362 · Variable: total cost of shipments

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Total cost of shipments is the sum of `base_amount` of submitted purchase order lines of the supplier whose schedule date is within the period, both ends included; zero when none.

**Edge cases**

- No company filter applies.

**Evidence** [supplier_scorecard_variable.py L81–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L81-L105) `get_total_cost_of_shipments`

---

<a id="e-buy-363"></a>

### E-BUY-363 · Variable: cost of delayed shipments

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Cost of delayed shipments is the total cost of shipments of the period minus the cost of on-time shipments, so anything not received on time, including not received at all, counts as delayed.

**Formula**

delayed cost = total cost - on-time cost

**Evidence** [supplier_scorecard_variable.py L108–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L108-L110) `get_cost_of_delayed_shipments`

---

<a id="e-buy-364"></a>

### E-BUY-364 · Variable: cost of on-time shipments

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Cost of on-time shipments is the sum of `base_amount` of submitted purchase receipt lines linked to purchase order lines of the supplier that are scheduled within the period, where the receipt `posting_date` is on or before the schedule date; zero when none.

**Edge cases**

- The amount is the receipt value, so it can differ from the ordered value used for the total cost.
- Submitted return receipts dated on or before the schedule date reduce the sum.
- Stock-updating purchase invoices are not considered.

**Evidence** [supplier_scorecard_variable.py L113–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L113-L143) `get_cost_of_on_time_shipments`

---

<a id="e-buy-365"></a>

### E-BUY-365 · Variable: total item days late

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Item days late has two parts. For submitted receipt lines dated after the schedule date of a period order line, the days between schedule date and receipt date are multiplied by the received line `qty`. For lines of submitted orders still not fully received, the days from the schedule date to the period end are multiplied by the outstanding quantity. The two sums are added, each being zero when empty.

**Edge cases**

- The outstanding part uses the current received quantity.

**Formula**

sum((posting_date - schedule_date) * receipt qty) + sum((end_date - schedule_date) * (qty - received_qty))

**Evidence** [supplier_scorecard_variable.py L146–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L146-L181) `get_total_days_late`

**Tests cited** `TestSupplierScorecardVariable.test_draft_and_cancelled_orders_are_not_late`

---

<a id="e-buy-366"></a>

### E-BUY-366 · Variable: number of on-time shipments

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Counted in purchase order lines: for each line of the supplier scheduled within the period that has submitted receipt lines dated on or before its schedule date, the received quantity in stock units (receipt `received_qty` times `conversion_factor`, rejected quantity included) is compared with the ordered stock quantity. The line counts when the percentage, rounded to 6 decimals, is at least 99.999999, or when the line has no ordered quantity and received at least one such receipt line.

**Edge cases**

- Split deliveries of one line are summed and count once.
- A line with no on-time receipt is never counted.

**Formula**

on time when not ordered, or round(received_on_time / ordered * 100, 6) &gt;= 99.999999

**Evidence** [supplier_scorecard_variable.py L184–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L184-L220) `get_on_time_shipments`; [status_updater.py L11–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L11-L12) `<module>`

**Tests cited** `TestSupplierScorecardVariable.test_split_on_time_receipts_count_as_one_shipment`, `TestSupplierScorecardVariable.test_on_time_receipt_with_rejected_qty_counts_as_on_time`, `TestSupplierScorecardVariable.test_on_time_receipt_is_compared_in_stock_qty`, `TestSupplierScorecardVariable.test_receipts_short_only_by_conversion_rounding_count_as_on_time`, `TestSupplierScorecardVariable.test_short_receipt_rounding_to_ordered_stock_qty_is_late`, `TestSupplierScorecardVariable.test_on_time_receipt_against_unit_price_line_counts_as_on_time`

---

<a id="e-buy-367"></a>

### E-BUY-367 · Variable: number of late shipments

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Late shipments are the total shipments of the period minus the on-time shipments. It is not one of the default variables but can be used by defining a variable for it.

**Formula**

late = total_shipments - on_time_shipments

**Evidence** [supplier_scorecard_variable.py L223–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L223-L225) `get_late_shipments`

**Tests cited** `TestSupplierScorecardVariable.test_on_time_and_late_shipments`

---

<a id="e-buy-368"></a>

### E-BUY-368 · Variable: total shipments

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Total shipments is the count of submitted purchase order lines of the supplier with a schedule date within the period; only lines with a non-empty `base_amount` are counted, and the result is zero when none.

**Evidence** [supplier_scorecard_variable.py L410–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L410-L433) `get_total_shipments`

---

<a id="e-buy-369"></a>

### E-BUY-369 · Variable: number of receipt lines

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

This count is the number of submitted purchase receipt lines of the supplier, having a `base_amount`, on receipts posted within the period; zero when none. It is available to custom variables only.

**Evidence** [supplier_scorecard_variable.py L228–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L228-L251) `get_total_received`

---

<a id="e-buy-370"></a>

### E-BUY-370 · Variable: received amount

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Received amount is the sum of `received_qty` times `base_rate` (company currency) over submitted purchase receipt lines of the supplier posted within the period; zero when none. It includes rejected quantity.

**Edge cases**

- Submitted return receipts in the period carry negative quantities and reduce the figure.
- No company filter applies.

**Evidence** [supplier_scorecard_variable.py L254–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L254-L277) `get_total_received_amount`

---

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

Running the report first checks the date range, then returns the columns, one row per submitted purchase order line matching the filters, no message, and a bar chart of purchase amount by item. Row selection, row figures and the chart are described by the rules for the report's data and chart functions.

**Refused when**

- The from date is later than the to date: refused saying the from date must come first (the shared range check).
- The second comparison of the two dates in the report itself also refuses a from date greater than the to date.

**Edge cases**

- The second check is effectively unreachable when the first one has already compared the same values.

**Evidence** [item_wise_purchase_history.py L14–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/item_wise_purchase_history/item_wise_purchase_history.py#L14-L25) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-buy-384"></a>

### E-BUY-384 · Purchase history: company scope and row figures

`report` · trigger `report:Item-wise Purchase History` · applies to Purchase Order, Item, Supplier · confidence high

Rows cover the chosen company and all its descendant companies. Each submitted purchase order line returned by the line query becomes one row with item code, description, quantity and unit, `base_rate` and `base_amount` (company currency), order number, date, supplier, project, received quantity, billed amount and company. Item name and item group come from the Item master and supplier name and group from the Supplier master. Missing received quantity and billed amount show as 0, and the currency is the `default_currency` of the row's company.

**Edge cases**

- Rows of companies with different currencies appear side by side without conversion.
- A line whose item or supplier has no master record would make the report fail.

**Evidence** [item_wise_purchase_history.py L155–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/item_wise_purchase_history/item_wise_purchase_history.py#L155-L190) `get_data`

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

The report checks the date range and returns columns and rows. The optional filters are company, cost center and project of the line, and transaction date from and to (inclusive) of the parent document. The same filter set is applied to the order lines and to the not-yet-ordered request lines.

**Refused when**

- The from date is later than the to date: refused saying the from date must come first.

**Evidence** [procurement_tracker.py L14–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L14-L18) `execute`; [procurement_tracker.py L135–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L135-L151) `apply_filters_on_query`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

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

**Evidence** [procurement_tracker.py L238–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L238-L290) `get_mapped_mr_details`

**Tests cited** `TestProcurementTracker.test_unordered_rows_of_a_partly_ordered_request_are_listed`, `TestProcurementTracker.test_transfer_request_is_not_listed`, `TestProcurementTracker.test_filters_do_not_drop_the_estimate_of_a_linked_request`

---

<a id="e-buy-391"></a>

### E-BUY-391 · Procurement tracker: rows per order line

`report` · trigger `report:Procurement Tracker` · applies to Purchase Order, Material Request · confidence high

The result lists the unordered request rows first, then one row per order line. A line row shows the request date and requester from the linked request line (the order owner as requester when there is none), the order's request number, item, quantity, unit, cost center, project, warehouse as requesting site, order status, date, number and supplier, the estimated and actual cost, the line `amount` (transaction currency) and `base_amount` (company currency), the line `schedule_date` as expected delivery and the latest receipt date as actual delivery.

**Evidence** [procurement_tracker.py L154–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L154-L194) `get_data`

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

**Formula**

estimated = request amount * request_qty / ordered quantity for the request line

**Evidence** [procurement_tracker.py L230–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/procurement_tracker/procurement_tracker.py#L230-L235) `get_estimated_cost`

**Tests cited** `TestProcurementTracker.test_request_item_ordered_on_two_lines_is_estimated_once`, `TestProcurementTracker.test_subcontracted_estimate_is_shared_by_finished_good_qty`

---

<a id="e-buy-394"></a>

### E-BUY-394 · Procurement tracker: actual cost

`report` · trigger `report:Procurement Tracker` · applies to Purchase Order, Purchase Invoice · confidence high

When submitted invoice lines exist for the order line, the actual cost is their total, even if it is zero. Without any, it is 0 for a Closed order and the order line's `base_amount` otherwise.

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

`report` · trigger `report:Purchase Order Analysis` · applies to Purchase Order · confidence high

Without filters the report returns empty columns and data. A missing company filter is replaced by the default company. After validation the columns and order lines are built; with no lines the report returns empty results. Otherwise received amounts and billed quantities are attached and the rows are totalled, charted and optionally grouped.

**Evidence** [purchase_order_analysis.py L18–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L18-L38) `execute`

**Tests cited** `TestPurchaseOrderAnalysis.test_company_falls_back_to_the_default`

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

**Evidence** [purchase_order_analysis.py L41–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L41-L54) `validate_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [data.py L345–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L345-L347) `days_diff`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

**Tests cited** `TestPurchaseOrderAnalysis.test_company_is_mandatory_without_a_default`, `TestPurchaseOrderAnalysis.test_group_by_filters_cannot_be_combined`

---

<a id="e-buy-399"></a>

### E-BUY-399 · Order analysis: order lines and money columns

`report` · trigger `report:Purchase Order Analysis` · applies to Purchase Order · confidence high

Lines come from submitted orders of the company whose status is not Stopped or On Hold, ordered by `transaction_date`, filtered optionally by a list of orders, a date range (only when both dates are given), a list of statuses and the line project, and restricted by the user's permission conditions on purchase orders. Pending quantity is `qty` minus `received_qty`. Amount is `base_amount`; billed amount is `billed_amt` times the order `conversion_rate` (1 when empty); pending amount is the difference. The warehouse shown is the order header `set_warehouse`.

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

**Evidence** [purchase_order_analysis.py L261–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L261-L273) `get_columns`; [purchase_order_analysis.py L276–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L276-L281) `get_grouped_by_item_columns`; [purchase_order_analysis.py L284–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L284-L310) `get_purchase_order_columns`

---

<a id="e-buy-406"></a>

### E-BUY-406 · Purchase order trends: run and filter validation

`report` · trigger `report:Purchase Order Trends` · applies to Purchase Order · confidence high

The report uses the shared trend engine for purchase orders: it builds columns and conditions, fetches the data and derives a line chart. A missing fiscal year defaults to the current one and a missing company to the user's default company. The report is refused for incomplete or inconsistent filters.

**Refused when**

- Fiscal year, based on, period or company is still empty: refused as mandatory.
- The fiscal year does not exist: refused.
- Based on and group by are the same: refused.
- A period basis other than bill date or posting date is passed: refused.

**Evidence** [purchase_order_trends.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_trends/purchase_order_trends.py#L10-L17) `execute`; [trends.py L62–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L62-L83) `validate_filters`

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

**Evidence** [purchase_order_trends.py L20–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_trends/purchase_order_trends.py#L20-L70) `get_chart_data`

---

<a id="e-buy-409"></a>

### E-BUY-409 · Requested items report: run sequence

`report` · trigger `report:Requested Items to Order and Receive` · applies to Material Request · confidence high

Without filters the report returns empty results. Otherwise it validates the dates, builds the columns, queries the rows, and prepares the chart and optional grouping.

**Evidence** [requested_items_to_order_and_receive.py L15–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/requested_items_to_order_and_receive/requested_items_to_order_and_receive.py#L15-L27) `execute`

---

<a id="e-buy-410"></a>

### E-BUY-410 · Requested items report: date validation

`validation` · trigger `report:Requested Items to Order and Receive` · applies to Material Request · confidence high

The from and to dates are compared, a missing date being converted to today. A to date without a from date, or a to date before the from date, is refused.

**Refused when**

- The converted from date is later than the converted to date: refused by the shared date range check.
- A to date is given without a from date: refused saying both dates are required.
- The to date is before the from date: refused.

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

**Evidence** [requested_items_to_order_and_receive.py L184–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/requested_items_to_order_and_receive/requested_items_to_order_and_receive.py#L184-L279) `get_columns`

---

<a id="e-buy-415"></a>

### E-BUY-415 · Subcontract summary: run and order selection

`report` · trigger `report:Subcontract Order Summary` · applies to Subcontracting Order, Purchase Order · confidence high

After the date range check, orders of the chosen `order_type` are read with the permission-checked list query: submitted, `transaction_date` between the from and to dates, optionally a given order and company, and for purchase orders only those of the older subcontracting flow (`is_old_subcontracting_flow`). One result is returned per order line with its order, item, quantity, received quantity, status and supplier. With no orders the report is empty.

**Refused when**

- The from date is later than the to date: refused saying the from date must come first.

**Porting notes**

- The order type taken from the filter is used as the document type and table name without a server-side check of allowed values.

**Evidence** [subcontract_order_summary.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontract_order_summary/subcontract_order_summary.py#L11-L18) `execute`; [subcontract_order_summary.py L21–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontract_order_summary/subcontract_order_summary.py#L21-L30) `get_data`; [subcontract_order_summary.py L33–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontract_order_summary/subcontract_order_summary.py#L33-L47) `get_subcontracted_orders`; [subcontract_order_summary.py L50–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontract_order_summary/subcontract_order_summary.py#L50-L68) `get_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestSubcontractOrderSummary.test_restricted_user_sees_only_permitted_suppliers`

---

<a id="e-buy-416"></a>

### E-BUY-416 · Subcontract summary: supplied materials of the orders

`report` · trigger `report:Subcontract Order Summary` · applies to Subcontracting Order, Purchase Order · confidence high

The submitted supplied-material rows of the listed orders are read from the Purchase Order Item Supplied table for purchase orders and from Subcontracting Order Supplied Item otherwise, with required, supplied, returned, total supplied and consumed quantities, and are grouped by order, order line reference and finished item.

**Evidence** [subcontract_order_summary.py L71–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontract_order_summary/subcontract_order_summary.py#L71-L100) `get_supplied_items`

---

<a id="e-buy-417"></a>

### E-BUY-417 · Subcontract summary: joining materials to order lines

`report` · trigger `report:Subcontract Order Summary` · applies to Subcontracting Order, Purchase Order · confidence high

Order lines are keyed by order, line identifier and item code, and each takes the material rows with the matching key. A line with no material rows appears alone. Otherwise the first material row is merged into the line's row and each further material row appears on its own, carrying only the order number besides the material figures.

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

- A second comparison in the report only shows a message and does not stop it; the earlier refusal makes it practically unreachable.

**Evidence** [subcontracted_item_to_be_received.py L11–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontracted_item_to_be_received/subcontracted_item_to_be_received.py#L11-L19) `execute`; [subcontracted_item_to_be_received.py L82–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontracted_item_to_be_received/subcontracted_item_to_be_received.py#L82-L96) `get_subcontract_orders`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestSubcontractedItemToBeReceived.test_closed_order_is_not_listed`, `TestSubcontractedItemToBeReceived.test_one_day_range_is_accepted`

---

<a id="e-buy-419"></a>

### E-BUY-419 · Finished goods pending from subcontractors: pending lines

`report` · trigger `report:Subcontracted Item To Be Received` · applies to Subcontracting Order, Purchase Order · confidence high

For the selected orders all their lines are read, and a line is listed only when its `received_qty` is less than its `qty`. The row shows order, date, supplier, finished item code and name, required quantity, received quantity and the difference as pending quantity.

**Formula**

pending_qty = qty - received_qty

**Evidence** [subcontracted_item_to_be_received.py L62–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontracted_item_to_be_received/subcontracted_item_to_be_received.py#L62-L79) `get_data`; [subcontracted_item_to_be_received.py L99–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontracted_item_to_be_received/subcontracted_item_to_be_received.py#L99-L104) `get_subcontract_order_supplied_item`

**Tests cited** `TestSubcontractedItemToBeReceived.test_pending_and_received_qty`

---

<a id="e-buy-420"></a>

### E-BUY-420 · Materials to transfer: run and order selection

`report` · trigger `report:Subcontracted Raw Materials To Be Transferred` · applies to Subcontracting Order, Purchase Order · confidence high

After the date range check, the report joins supplied-material rows to submitted orders of the chosen `order_type` for the given supplier, dated within the range, not Closed, with `per_received` below 100, and for purchase orders of the older subcontracting flow only. It reads them without permission filtering.

**Refused when**

- The from date is later than the to date: refused by the shared date range check.

**Edge cases**

- A second comparison in the report only shows a message and does not stop it.
- How an order with no supplied-material rows behaves is not guarded by the code.

**Open questions**

- Whether such an order yields a row with empty required quantity, which the pending comparison would not handle, depends on the framework join.

**Evidence** [subcontracted_raw_materials_to_be_transferred.py L11–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontracted_raw_materials_to_be_transferred/subcontracted_raw_materials_to_be_transferred.py#L11-L19) `execute`; [subcontracted_raw_materials_to_be_transferred.py L66–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/subcontracted_raw_materials_to_be_transferred/subcontracted_raw_materials_to_be_transferred.py#L66-L97) `get_order_items_to_supply`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestSubcontractedItemToBeTransferred.test_closed_order_is_not_listed`, `TestSubcontractedItemToBeTransferred.test_one_day_range_is_accepted`

---

<a id="e-buy-421"></a>

### E-BUY-421 · Materials to transfer: pending quantity

`report` · trigger `report:Subcontracted Raw Materials To Be Transferred` · applies to Subcontracting Order, Purchase Order · confidence high

For each material row the net transferred quantity is supplied minus returned quantity, empty values counting as 0. The row is listed only when that net figure is less than the required quantity, with the shortfall as pending quantity, never below 0.

**Edge cases**

- The transferred quantity column still shows the gross supplied quantity.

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

**Evidence** [supplier_quotation_comparison.py L37–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L37-L102) `get_data`

**Tests cited** `TestSupplierQuotationComparison.test_supplier_restricted_user_sees_only_that_suppliers_quotes`, `TestSupplierQuotationComparison.test_order_status_and_filter`

---

<a id="e-buy-424"></a>

### E-BUY-424 · Quotation comparison: row figures and grouping

`report` · trigger `report:Supplier Quotation Comparison` · applies to Supplier Quotation · confidence high

Rows are grouped by supplier only when `categorize_by` is Categorize by Supplier and by item otherwise. Price is the line `amount`, and the company-currency price and rate are `base_amount` and `base_rate`, each rounded to the default float precision (2 when unset). Each row also carries quantity, units, currencies, request, validity date and lead time. The order status shown is Partially Ordered or Ordered when the stored status is one of these, else Not Ordered. Only the first row of a group shows the group value.

**Settings**

- Default `float_precision` controls the rounding.

**Edge cases**

- Groups are collected into a set, so their order in the result is not defined.

**Evidence** [supplier_quotation_comparison.py L105–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L105-L174) `prepare_data`; [supplier_quotation_comparison.py L191–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L191-L192) `get_order_status`

**Tests cited** `TestSupplierQuotationComparison.test_order_status_and_filter`

---

<a id="e-buy-425"></a>

### E-BUY-425 · Quotation comparison: price per stock unit

`calculation` · trigger `report:Supplier Quotation Comparison` · applies to Supplier Quotation · confidence high

The price per stock unit is the line value divided by its `stock_qty`. For a line with no stock quantity, such as a unit price line, it is the unit rate divided by the `conversion_factor`, taken as 1 when empty. It is computed once in the quotation currency from amount and rate, and once in company currency from the base figures.

**Formula**

per unit = amount / stock_qty, else rate / (conversion_factor or 1)

**Evidence** [supplier_quotation_comparison.py L185–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L185-L188) `get_price_per_stock_unit`; [supplier_quotation_comparison.py L140–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L140-L141) `prepare_data`

**Tests cited** `TestSupplierQuotationComparison.test_unit_price_quote_is_compared_by_rate`

---

<a id="e-buy-426"></a>

### E-BUY-426 · Quotation comparison: cheapest quote flag

`report` · trigger `report:Supplier Quotation Comparison` · applies to Supplier Quotation, Item · confidence high

When rows are grouped by item, or an item filter is set, every row whose company-currency price per stock unit equals the minimum for its item is flagged as cheapest; ties are all flagged. The browser shows the flagged price per unit in green.

**Evidence** [supplier_quotation_comparison.py L177–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L177-L182) `flag_cheapest_quotes`; [supplier_quotation_comparison.py L161–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L161-L162) `prepare_data`; [supplier_quotation_comparison.js L129–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.js#L129-L130) `<module>`

**Tests cited** `TestSupplierQuotationComparison.test_cheapest_quote_is_compared_in_company_currency`, `TestSupplierQuotationComparison.test_cheapest_quote_is_flagged_across_suppliers_when_categorized_by_supplier`

---

<a id="e-buy-427"></a>

### E-BUY-427 · Quotation comparison: chart for a single item

`report` · trigger `report:Supplier Quotation Comparison` · applies to Supplier Quotation · confidence high

Only with an item filter is a bar chart built, with suppliers as labels and one series per distinct quoted quantity, sorted ascending. A supplier's value for a quantity is the lowest rounded company-currency amount it quoted for that quantity, or empty when it did not quote it. Series names use the company currency symbol.

**Evidence** [supplier_quotation_comparison.py L195–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L195-L221) `prepare_chart_data`; [supplier_quotation_comparison.py L147–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L147-L151) `prepare_data`; [supplier_quotation_comparison.py L170–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L170-L172) `prepare_data`

**Tests cited** `TestSupplierQuotationComparison.test_chart_keeps_the_cheaper_of_two_quotes_for_the_same_qty`

---

<a id="e-buy-428"></a>

### E-BUY-428 · Quotation comparison: columns

`report` · trigger `report:Supplier Quotation Comparison` · applies to Supplier Quotation · confidence high

Supplier and item columns lead, supplier first, or item first when categorised by item. They are followed by unit, quantity, stock unit, currency, price, price per stock unit, company-currency price and rate, quotation, order status, validity date, lead time and request for quotation.

**Evidence** [supplier_quotation_comparison.py L224–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L224-L322) `get_columns`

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

### E-BUY-430 · Highlighting of quotation validity dates in the comparison

`report` · trigger `client` · applies to Supplier Quotation · confidence high

In the browser a validity date is shown red when it is at most 1 day ahead of today, including past dates, and orange when it is at most 7 days ahead. The legend describes red as expiring today or already expired, although tomorrow is also red.

**Evidence** [supplier_quotation_comparison.js L118–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.js#L118-L127) `<module>`; [supplier_quotation_comparison.py L325–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.py#L325-L335) `get_message`

---

<a id="e-buy-431"></a>

### E-BUY-431 · Assigning outstanding request quantities to document rows

`calculation` · trigger `client` · applies to Purchase Order, Supplier Quotation, Request for Quotation, Material Request · confidence high

In the browser the returned lines are assigned to document rows of the same item that have no `material_request_item`. Each returned line with a positive remainder fills a row up to the smaller of the row quantity still unassigned and the remainder: the row takes the request and line links, that quantity, and a `stock_qty` of quantity times `conversion_factor`. The assigned amount is deducted from the returned line. A row quantity left over is moved to a new copy of the row with empty request links, which can then receive further request lines.

**Conditions**

- The purchase order action sends only the items of rows without `material_request`; the shared action used on quotations and requests for quotation sends every row's item.

**Refused when**

- The shared action stops with a notice when no pending material request exists for the items; the purchase order action does nothing in that case.

**Edge cases**

- Each assignment and split is announced to the user.
- The changes are made only in the unsaved form.

**Formula**

assigned = min(unassigned row qty, remaining request qty)

**Evidence** [buying.js L547–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L547-L605) `<module>`; [purchase_order.js L588–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L588-L654) `<module>`

---
