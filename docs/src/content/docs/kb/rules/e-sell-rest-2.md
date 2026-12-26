---
title: "E-SELL-REST: rules 121 to 240"
description: "Rule catalogue for Remaining selling documents and reports, part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Remaining selling documents and reports](/kb/trade/e-sell-rest/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-sell-rest-121"></a>

### E-SELL-REST-121 · Customer price list resolution for the report

`defaulting` · trigger `called-by:get_data` · applies to Customer, Price List · confidence high

The customer's party details are resolved as for a transaction, which includes a permission check on the customer, and the selling price list from them is used; the company recorded is the user's default company.

**Porting notes**

- The party details are resolved without a company argument.

**Evidence** [customer_wise_item_price.py L102–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_wise_item_price/customer_wise_item_price.py#L102-L108) `get_customer_details`; [party.py L158–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L158-L167) `_get_party_details`

---

<a id="e-sell-rest-122"></a>

### E-SELL-REST-122 · Items listed by customer-wise item price

`report` · trigger `called-by:get_data` · applies to Item · confidence high

Items are sales items that are not disabled, limited to the chosen item when one is given and to the user's company restriction, ordered by item name, without other permission filtering.

**Evidence** [customer_wise_item_price.py L111–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_wise_item_price/customer_wise_item_price.py#L111-L124) `get_selling_items`

**Tests cited** `TestCustomerWiseItemPrice.test_item_filter_scopes_to_single_item`

---

<a id="e-sell-rest-123"></a>

### E-SELL-REST-123 · Customers without any sales transactions

`report` · trigger `report:Customers Without Any Sales Transactions` · applies to Customer, Sales Invoice, Sales Order, Delivery Note, POS Invoice · confidence high

The report lists customers for whom no submitted Sales Invoice, Sales Order, Delivery Note or POS Invoice exists. With a company filter, read permission on that company is checked and only that company's documents count. The company restriction on customers is applied. Columns are customer, customer name, territory and customer group.

**Refused when**

- The user has no permission on the selected company.

**Edge cases**

- Draft and cancelled documents do not count; return documents do.

**Evidence** [customers_without_any_sales_transactions.py L44–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customers_without_any_sales_transactions/customers_without_any_sales_transactions.py#L44-L63) `get_data`; [customers_without_any_sales_transactions.py L13–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customers_without_any_sales_transactions/customers_without_any_sales_transactions.py#L13-L14) `execute`; [customers_without_any_sales_transactions.py L17–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customers_without_any_sales_transactions/customers_without_any_sales_transactions.py#L17-L41) `get_columns`; [customers_without_any_sales_transactions.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customers_without_any_sales_transactions/customers_without_any_sales_transactions.py#L10-L10) `<module>`

**Tests cited** `TestCustomersWithoutAnySalesTransactions.test_customer_with_no_transactions_is_listed`, `TestCustomersWithoutAnySalesTransactions.test_delivery_only_customer_is_excluded`, `TestCustomersWithoutAnySalesTransactions.test_company_filter_is_denied_without_company_permission`

---

<a id="e-sell-rest-124"></a>

### E-SELL-REST-124 · What counts as a submitted sale for a customer

`calculation` · trigger `called-by:get_data` · applies to Sales Invoice, Sales Order, Delivery Note, POS Invoice · confidence high

For each document type a sale is a submitted (`docstatus` 1) document whose customer is the customer in question, restricted to the company when one is given.

**Evidence** [customers_without_any_sales_transactions.py L66–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customers_without_any_sales_transactions/customers_without_any_sales_transactions.py#L66-L75) `get_submitted_sales`

**Tests cited** `TestCustomersWithoutAnySalesTransactions.test_company_filter_scopes_transactions`

---

<a id="e-sell-rest-125"></a>

### E-SELL-REST-125 · Inactive customers report inputs

`validation` · trigger `report:Inactive Customers` · applies to Sales Order, Sales Invoice · confidence high

The document type must be Sales Order or Sales Invoice, the user must have access to it, and the number of days since the last order, converted to a whole number, must be greater than zero.

**Refused when**

- The document type filter is neither Sales Order nor Sales Invoice.
- The days value is zero, negative or not a number.

**Evidence** [inactive_customers.py L14–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/inactive_customers/inactive_customers.py#L14-L27) `execute`

**Tests cited** `TestInactiveCustomers.test_invalid_doctype_is_rejected`, `TestInactiveCustomers.test_zero_days_is_rejected`

---

<a id="e-sell-rest-126"></a>

### E-SELL-REST-126 · Document type access for inactive customers

`permission` · trigger `called-by:execute` · applies to Sales Order, Sales Invoice · confidence high

The user needs select or read permission on the chosen document type, so a role limited to orders cannot switch the report to invoices.

**Refused when**

- No select or read permission on the document type.

**Evidence** [inactive_customers.py L129–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/inactive_customers/inactive_customers.py#L129-L135) `check_doctype_access`

**Tests cited** `TestInactiveCustomers.test_sales_invoice_mode_denied_without_invoice_read`

---

<a id="e-sell-rest-127"></a>

### E-SELL-REST-127 · Selecting inactive customers and their last amount

`report` · trigger `report:Inactive Customers` · applies to Customer · confidence high

A customer is listed when the days since the last order are greater than or equal to the threshold. For the listed customers the last order amount is attached, 0 when none is found. Rows keep the order of the underlying query, longest inactive first.

**Evidence** [inactive_customers.py L30–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/inactive_customers/inactive_customers.py#L30-L39) `get_data`

**Tests cited** `TestInactiveCustomers.test_inactive_customer_is_listed_with_expected_values`, `TestInactiveCustomers.test_recent_customer_is_excluded`

---

<a id="e-sell-rest-128"></a>

### E-SELL-REST-128 · Sales totals and recency per customer

`calculation` · trigger `called-by:get_data` · applies to Sales Order, Sales Invoice, Customer · confidence high

Per customer, over all submitted documents of the chosen type in every company: the count, the total company-currency net value, a considered value, the last date, and the days from that date to the current database date. For Sales Order, a Closed order contributes its net total times its delivered percentage divided by 100 to the considered value and others their full net total; the date is the transaction date. For Sales Invoice the considered value equals the total (returns reduce both), while returns are left out of the count and of the last date, which is the posting date.

**Edge cases**

- A customer with only returns has no last date, gives 0 days and is never listed.
- Customers without any submitted document are not listed.

**Porting notes**

- Uses the database functions for date difference and current date, so the server time zone of the database decides today.

**Formula**

considered = sum(base_net_total * per_delivered / 100 for Closed orders, base_net_total otherwise)

**Evidence** [inactive_customers.py L42–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/inactive_customers/inactive_customers.py#L42-L87) `get_sales_details`

**Tests cited** `TestInactiveCustomers.test_closed_order_considered_pro_rata`, `TestInactiveCustomers.test_credit_note_does_not_reset_recency`

---

<a id="e-sell-rest-129"></a>

### E-SELL-REST-129 · Permission scope of inactive customer rows

`permission` · trigger `called-by:get_sales_details` · applies to Customer, Sales Order, Sales Invoice · confidence high

Two restrictions are applied on top of the query: the customers the user may list, and the customers that appear on documents of the chosen type the user may list. An empty result for either returns no rows.

**Evidence** [inactive_customers.py L89–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/inactive_customers/inactive_customers.py#L89-L102) `get_sales_details`

**Tests cited** `TestInactiveCustomers.test_territory_user_permission_restricts_customers`, `TestInactiveCustomers.test_sales_order_scoped_user_permission_restricts_customers`

---

<a id="e-sell-rest-130"></a>

### E-SELL-REST-130 · Permitted customers by user permission

`permission` · trigger `called-by:get_sales_details` · applies to Customer · confidence high

Restriction applies only when the user has user permissions on Customer or on any document type that Customer links to, such as territory or customer group; then the permission-filtered customer list is used.

**Evidence** [inactive_customers.py L138–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/inactive_customers/inactive_customers.py#L138-L149) `get_permitted_customers`

---

<a id="e-sell-rest-131"></a>

### E-SELL-REST-131 · Customers reachable through sales document permissions

`permission` · trigger `called-by:get_sales_details` · applies to Sales Order, Sales Invoice · confidence high

When the user has any user permission, the distinct customers of the permission-filtered documents of the chosen type form an additional allow list; otherwise there is no restriction.

**Evidence** [inactive_customers.py L152–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/inactive_customers/inactive_customers.py#L152-L158) `get_sales_permitted_customers`

---

<a id="e-sell-rest-132"></a>

### E-SELL-REST-132 · Last sales document amount per customer

`calculation` · trigger `called-by:get_data` · applies to Sales Order, Sales Invoice · confidence high

The last amount is the net company-currency total of the customer's latest submitted document by date and then name, descending; return invoices are excluded. A closed order counts at its full net total here.

**Evidence** [inactive_customers.py L105–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/inactive_customers/inactive_customers.py#L105-L126) `get_last_order_amounts`

---

<a id="e-sell-rest-133"></a>

### E-SELL-REST-133 · Inactive customers columns

`report` · trigger `report:Inactive Customers` · applies to Customer · confidence high

Columns are customer, name, territory, group, number of orders or invoices, total value, considered value, last amount, last date and days since last, with the noun Order or Invoice following the document type.

**Evidence** [inactive_customers.py L161–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/inactive_customers/inactive_customers.py#L161-L222) `get_columns`

---

<a id="e-sell-rest-134"></a>

### E-SELL-REST-134 · Item-wise sales history execution

`report` · trigger `report:Item-wise Sales History` · applies to Sales Order · confidence high

A from date later than the to date is refused. The report returns a fixed set of columns (item, group, description, quantity, unit, rate, amount, order, date, customer, customer group, territory, project, delivered quantity, billed amount, company and a hidden currency), the data rows and a chart.

**Refused when**

- From date is after to date.

**Evidence** [item_wise_sales_history.py L14–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L14-L23) `execute`; [item_wise_sales_history.py L26–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L26-L130) `get_columns`

---

<a id="e-sell-rest-135"></a>

### E-SELL-REST-135 · Item-wise sales history rows

`report` · trigger `report:Item-wise Sales History` · applies to Sales Order, Company · confidence high

The company is the filter value or the user's default company; with neither, there are no rows. The company and all its descendant companies are included. One row is produced per sales order line, with quantity, unit, company-currency rate and amount, delivered quantity and billed amount (blank as 0), and the company's default currency. Item name and group come from the item master, customer name from the customer master, and customer group, territory and project from the order.

**Evidence** [item_wise_sales_history.py L133–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L133-L173) `get_data`

**Tests cited** `TestItemWiseSalesHistory.test_report_uses_default_company_when_filter_is_missing`, `TestItemWiseSalesHistory.test_report_returns_no_data_when_no_default_exists`, `TestItemWiseSalesHistory.test_customer_group_taken_from_the_order`

---

<a id="e-sell-rest-136"></a>

### E-SELL-REST-136 · Customer names for sales history

`report` · trigger `called-by:get_data` · applies to Customer · confidence high

Customer names are read for all customers without permission filtering and keyed by customer.

**Evidence** [item_wise_sales_history.py L176–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L176-L183) `get_customer_details`

---

<a id="e-sell-rest-137"></a>

### E-SELL-REST-137 · Item names and groups for sales history

`report` · trigger `called-by:get_data` · applies to Item · confidence high

Item names and item groups are read for all items without permission filtering and keyed by item code.

**Evidence** [item_wise_sales_history.py L186–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L186-L191) `get_item_details`

---

<a id="e-sell-rest-138"></a>

### E-SELL-REST-138 · Order lines of sales history and billed amount currency

`calculation` · trigger `called-by:get_data` · applies to Sales Order, Sales Order Item · confidence high

Lines are taken only from orders the user may see; with none, no rows. The billed amount of a line is converted to company currency by multiplying by the order's conversion rate, without rounding. An item group filter includes that group and all its sub-groups and tests the group stored on the order line; an item filter is an exact match.

**Formula**

billed amount in company currency = billed_amt * conversion_rate

**Evidence** [item_wise_sales_history.py L194–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L194-L234) `get_sales_order_details`

**Tests cited** `TestItemWiseSalesHistory.test_amounts_reported_in_company_currency`, `TestItemWiseSalesHistory.test_item_group_filter_includes_child_groups`, `TestItemWiseSalesHistory.test_item_code_filter`

---

<a id="e-sell-rest-139"></a>

### E-SELL-REST-139 · Orders selected for sales history

`permission` · trigger `called-by:get_sales_order_details` · applies to Sales Order · confidence high

Only submitted orders of the company list that the user is permitted to see are selected, filtered by transaction date (between, on or after, or on or before, depending on which dates are given) and optionally by customer.

**Evidence** [item_wise_sales_history.py L237–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L237-L255) `get_permitted_sales_orders`

**Tests cited** `TestItemWiseSalesHistory.test_draft_sales_order_excluded`, `TestItemWiseSalesHistory.test_user_permission_restricts_rows_and_chart`, `TestItemWiseSalesHistory.test_date_range_filters_on_transaction_date`

---

<a id="e-sell-rest-140"></a>

### E-SELL-REST-140 · Sales history chart

`report` · trigger `report:Item-wise Sales History` · applies to Item · confidence high

The chart sums the company-currency amount per item code, sorts items by that sum from largest to smallest and shows the first 30 as bars.

**Edge cases**

- Amounts of companies with different currencies are added without conversion.

**Evidence** [item_wise_sales_history.py L258–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L258-L285) `get_chart_data`

**Tests cited** `TestItemWiseSalesHistory.test_chart_aggregates_amount_per_item`

---

<a id="e-sell-rest-141"></a>

### E-SELL-REST-141 · Lost quotations report execution

`report` · trigger `report:Lost Quotations` · applies to Quotation · confidence medium

The time span text is lower-cased and turned into a from and to date, the currency is the selected company's default currency, and the report returns rows grouped by the chosen dimension with a summary of the lost totals. The first column is Lost Reason or Competitor, followed by count, percent of lost quotations, lost value, percent of lost value and a hidden currency.

**Edge cases**

- The company filter is optional in the form, but the figures are selected for the company value passed, so an empty company is not handled explicitly.

**Open questions**

- The boundaries of each time span are computed by a framework helper outside the repository.

**Evidence** [lost_quotations.py L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/lost_quotations/lost_quotations.py#L13-L20) `execute`; [lost_quotations.py L23–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/lost_quotations/lost_quotations.py#L23-L64) `get_columns`

---

<a id="e-sell-rest-142"></a>

### E-SELL-REST-142 · Quotations counted as lost

`report` · trigger `report:Lost Quotations` · applies to Quotation · confidence high

The population is every submitted quotation with status Lost of the company whose transaction date lies within the range, limited to those the user may see, with no page limit.

**Evidence** [lost_quotations.py L67–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/lost_quotations/lost_quotations.py#L67-L79) `get_lost_quotations`

---

<a id="e-sell-rest-143"></a>

### E-SELL-REST-143 · Lost quotations grouped by reason or competitor

`calculation` · trigger `called-by:lost_quotations.execute` · applies to Quotation, Quotation Lost Reason, Competitor · confidence high

The grouping dimension is the lost reason rows or the competitor rows of the quotations; any other grouping value is refused. With no lost quotation the result is empty. Each quotation is paired once with each distinct value it carries, a quotation without a value being labelled Not Specified, and its company-currency net total is split equally over its distinct values. Per value the report gives the distinct quotation count, that count as a percentage of all lost quotations, the sum of the value shares and that sum as a percentage of the total lost net value, both percentages rounded to 2 decimals.

**Refused when**

- The grouping value is neither Lost Reason nor Competitor.

**Edge cases**

- Count percentages can add up to more than 100 because a quotation with two reasons is counted under both; value shares add up to the total.
- A zero total value gives no value percentage instead of a division error.
- No row order is specified.

**Formula**

share = base_net_total / distinct values of the quotation; percent of count = round(count * 100 / number of lost quotations, 2); percent of value = round(sum of shares / total value * 100, 2)

**Evidence** [lost_quotations.py L82–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/lost_quotations/lost_quotations.py#L82-L145) `get_data`

**Tests cited** `TestLostQuotations.test_lost_quotations_percentage_is_not_integer_divided`, `TestLostQuotations.test_duplicate_reason_counts_value_once`, `TestLostQuotations.test_value_is_split_across_reasons`

---

<a id="e-sell-rest-144"></a>

### E-SELL-REST-144 · Lost quotations summary cards

`report` · trigger `called-by:lost_quotations.execute` · applies to Quotation · confidence high

Two summary figures are shown: the number of lost quotations and the sum of their company-currency net totals (`base_net_total`), 0 when there are none, in the company currency.

**Evidence** [lost_quotations.py L148–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/lost_quotations/lost_quotations.py#L148-L171) `get_report_summary`

---

<a id="e-sell-rest-145"></a>

### E-SELL-REST-145 · Payment terms status report flow and date checks

`report` · trigger `report:Payment Terms Status for Sales Order` · applies to Sales Order, Sales Invoice · confidence high

A period start later than the period end, or a from due date later than the to due date, is refused. The report then reads the schedule terms of qualifying orders, applies invoice amounts to them, filters by the calculated status, then by the immediate upcoming term, and returns the rows with a chart. Columns include order, customer, order date, payment term, description, due date, invoice portion, company-currency payment amount, paid amount, invoices and status.

**Refused when**

- Start date is after end date.
- From due date is after to due date.

**Evidence** [payment_terms_status_for_sales_order.py L313–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L313-L331) `execute`; [payment_terms_status_for_sales_order.py L13–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L13-L77) `get_columns`

---

<a id="e-sell-rest-146"></a>

### E-SELL-REST-146 · Group and descendants for report filters

`calculation` · trigger `called-by:get_customers_or_items; called-by:build_filter_criterions` · applies to Customer Group, Item Group · confidence high

A group filter stands for the group and all groups under it, found by nested set bounds.

**Edge cases**

- A group name that does not exist raises an index error.

**Evidence** [payment_terms_status_for_sales_order.py L80–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L80-L94) `get_descendants_of`

---

<a id="e-sell-rest-147"></a>

### E-SELL-REST-147 · Customer and item lookup for the payment terms filters

`report` · trigger `api:erpnext.selling.report.payment_terms_status_for_sales_order.payment_terms_status_for_sales_order.get_customers_or_items` · applies to Customer, Item · confidence medium

The lookup keeps filters given for the searched document type, turns a non-empty Customer Group filter into a customer group list including sub-groups and a non-empty Item Group filter into an item group list likewise, and adds a contains match on the search field when text is typed. It runs the standard permission-checked list, returning name and customer group for customers or name and item group for items, with the given start and page length.

**Edge cases**

- Filters are only processed when passed as a list.

**Evidence** [payment_terms_status_for_sales_order.py L97–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L97-L126) `get_customers_or_items`

---

<a id="e-sell-rest-148"></a>

### E-SELL-REST-148 · Payment terms report company and period defaults

`defaulting` · trigger `called-by:get_so_with_invoices` · applies to Sales Order · confidence high

A missing company defaults to the user's default company, a missing end date to today and a missing start date to one month before the end date.

**Evidence** [payment_terms_status_for_sales_order.py L129–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L129-L140) `get_conditions`

---

<a id="e-sell-rest-149"></a>

### E-SELL-REST-149 · Payment terms report optional filters

`report` · trigger `called-by:get_so_with_invoices` · applies to Sales Order, Payment Schedule · confidence high

Optional conditions are combined with AND: the order's customer group within the chosen group and its sub-groups, exact customer, order line item group within the chosen group and its sub-groups, exact item code, and due date on or after the from due date and on or before the to due date.

**Evidence** [payment_terms_status_for_sales_order.py L143–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L143-L173) `build_filter_criterions`

**Tests cited** `TestPaymentTermsStatusForSalesOrder.test_03_group_filters`, `TestPaymentTermsStatusForSalesOrder.test_04_due_date_filter`

---

<a id="e-sell-rest-150"></a>

### E-SELL-REST-150 · Orders and schedule terms selected, with initial status

`report` · trigger `called-by:execute` · applies to Sales Order, Payment Schedule · confidence high

Rows are the payment schedule terms of submitted orders of the company with status To Deliver and Bill, To Bill or To Pay and transaction date within the period, subject to the user's permission conditions on Sales Order. Each term starts as Overdue when its due date is before today and Unpaid otherwise. Rows are de-duplicated after joining order lines and ordered by order name, transaction date and due date.

**Edge cases**

- Two schedule terms identical in every selected column would collapse into one row.
- Completed and Closed orders are not selected.

**Porting notes**

- Uses database functions `DATEDIFF` and `IF` for the status.

**Evidence** [payment_terms_status_for_sales_order.py L176–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L176-L226) `get_so_with_invoices`

**Tests cited** `TestPaymentTermsStatusForSalesOrder.test_01_payment_terms_status`, `TestPaymentTermsStatusForSalesOrder.test_user_permission_on_company`

---

<a id="e-sell-rest-151"></a>

### E-SELL-REST-151 · Invoices matched to orders for payment terms

`calculation` · trigger `called-by:get_so_with_invoices` · applies to Sales Invoice, Sales Order · confidence high

For the selected orders, submitted sales invoices whose lines reference an order line are read, one row per invoice, with the invoice grand total in company currency. No query is run when no terms were selected.

**Edge cases**

- An invoice billing several orders is returned once, so its whole total is applied to only one of them.
- Lines not created from an order do not count; no invoice order is specified.
- The full invoice total is used even if only part of the invoice relates to the order.

**Evidence** [payment_terms_status_for_sales_order.py L228–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L228-L245) `get_so_with_invoices`

---

<a id="e-sell-rest-152"></a>

### E-SELL-REST-152 · Applying invoice amounts to payment terms first in first out

`calculation` · trigger `called-by:execute` · applies to Sales Order, Sales Invoice, Payment Schedule · confidence medium

Every row gets the default currency of the filtered company and an empty invoice list. Invoices of its order with a remaining amount above zero are then applied while the term has an outstanding (payment amount minus paid amount) above zero: if the invoice remainder covers the outstanding, the outstanding is added to the paid amount, deducted from the invoice, the status becomes Completed and processing of the term stops; otherwise the whole remainder is added, the invoice is emptied and the status becomes Partly Paid. Each used invoice name is appended to the term's comma-separated list. Invoice remainders carry over to later terms of the same order.

**Edge cases**

- The starting paid amount is the schedule's stored paid amount, which is compared with a company-currency payment amount; in a foreign-currency order the two may be in different currencies.
- Negative invoices (credit notes) are ignored.
- A term whose stored paid amount already covers it stays Overdue or Unpaid.
- The invoice list starts with a separator, so its first element is empty.
- No rounding is applied, so tiny remainders can leave a term Partly Paid.

**Formula**

outstanding = base_payment_amount - paid_amount; applied = min(invoice remainder, outstanding)

**Evidence** [payment_terms_status_for_sales_order.py L248–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L248-L271) `set_payment_terms_statuses`

**Tests cited** `TestPaymentTermsStatusForSalesOrder.test_01_payment_terms_status`, `TestPaymentTermsStatusForSalesOrder.test_02_alternate_currency`

---

<a id="e-sell-rest-153"></a>

### E-SELL-REST-153 · Payment terms chart for a single order

`report` · trigger `called-by:execute` · applies to Sales Order · confidence high

A bar chart of payment amount and paid amount per payment term is produced only when all shown rows belong to one order; otherwise there is no chart.

**Evidence** [payment_terms_status_for_sales_order.py L274–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L274-L292) `prepare_chart`

---

<a id="e-sell-rest-154"></a>

### E-SELL-REST-154 · Filtering payment terms by calculated status

`report` · trigger `called-by:execute` · applies to Sales Order · confidence high

When statuses are selected, only rows whose calculated status is among them are kept.

**Evidence** [payment_terms_status_for_sales_order.py L295–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L295-L298) `filter_on_calculated_status`

---

<a id="e-sell-rest-155"></a>

### E-SELL-REST-155 · Showing only the immediate upcoming payment term

`report` · trigger `called-by:execute` · applies to Sales Order · confidence high

With the option `only_immediate_upcoming_term`, each order keeps only its first remaining term, in due date order, whose due date is strictly after today; orders without such a term disappear. It is applied after the status filter.

**Evidence** [payment_terms_status_for_sales_order.py L301–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L301-L310) `filter_for_immediate_upcoming_term`

---

<a id="e-sell-rest-156"></a>

### E-SELL-REST-156 · Pending sales order items for purchase request: execution

`report` · trigger `report:Pending SO Items For Purchase Request` · applies to Sales Order, Material Request · confidence high

A from date later than the to date is refused. The report lists item code, name, description, order, date, material request, customer, territory, ordered, requested, delivered and pending quantity and company.

**Refused when**

- From date is after to date.

**Evidence** [pending_so_items_for_purchase_request.py L12–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/pending_so_items_for_purchase_request/pending_so_items_for_purchase_request.py#L12-L18) `execute`; [pending_so_items_for_purchase_request.py L21–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/pending_so_items_for_purchase_request/pending_so_items_for_purchase_request.py#L21-L59) `get_columns`

---

<a id="e-sell-rest-157"></a>

### E-SELL-REST-157 · Orders considered for pending items

`permission` · trigger `called-by:get_data` · applies to Sales Order · confidence high

Only submitted orders that are not Closed, Completed or Cancelled and that the user may see are considered, filtered by company, customer, order and transaction date (between, on or after, or on or before).

**Evidence** [pending_so_items_for_purchase_request.py L183–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/pending_so_items_for_purchase_request/pending_so_items_for_purchase_request.py#L183-L209) `get_permitted_sales_orders`

**Tests cited** `TestPendingSOItemsForPurchaseRequest.test_user_permission_restricts_rows`

---

<a id="e-sell-rest-158"></a>

### E-SELL-REST-158 · Lines of pending items, including bundle components

`calculation` · trigger `called-by:execute` · applies to Sales Order, Packed Item · confidence high

Order lines are read ordered by order and line position. A line that has stored packed rows is replaced by its components: the component's ordered quantity is the packed quantity and its delivered quantity is the line's delivered quantity times packed quantity divided by line quantity (0 when the line quantity is 0). A line without packed rows uses its own quantity and delivered quantity. Lines are grouped by order and item code.

**Edge cases**

- The bundle parent line itself is not listed.

**Formula**

delivered for a component = line delivered_qty * packed.qty / line qty

**Evidence** [pending_so_items_for_purchase_request.py L62–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/pending_so_items_for_purchase_request/pending_so_items_for_purchase_request.py#L62-L108) `get_data`

**Tests cited** `TestPendingSOItemsForPurchaseRequest.test_delivered_qty_excluded_from_pending`, `TestPendingSOItemsForPurchaseRequest.test_disabled_bundle_still_shows_components`, `TestPendingSOItemsForPurchaseRequest.test_result_for_so_item`

---

<a id="e-sell-rest-159"></a>

### E-SELL-REST-159 · Line quantities carried for allocation

`data-model` · trigger `called-by:get_data` · applies to Sales Order · confidence high

Each candidate line carries the order line, the item row, ordered and delivered quantity, the quantity already requested through a direct link (0 when none), the names of those material requests and whether it is a bundle component.

**Evidence** [pending_so_items_for_purchase_request.py L119–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/pending_so_items_for_purchase_request/pending_so_items_for_purchase_request.py#L119-L128) `build_line`

---

<a id="e-sell-rest-160"></a>

### E-SELL-REST-160 · Material requests counted against order lines

`calculation` · trigger `called-by:get_data` · applies to Material Request, Sales Order · confidence high

Submitted material request lines referencing the orders are summed with their request names: by the packed item link if present, else by the order line link, else by order and item code.

**Edge cases**

- The request line quantity is used as entered, without unit conversion.
- The request type and the request status are not examined.

**Evidence** [pending_so_items_for_purchase_request.py L212–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/pending_so_items_for_purchase_request/pending_so_items_for_purchase_request.py#L212-L233) `get_requested_qty`

**Tests cited** `TestPendingSOItemsForPurchaseRequest.test_result_for_partial_material_request`, `TestPendingSOItemsForPurchaseRequest.test_linkless_request_counted`, `TestPendingSOItemsForPurchaseRequest.test_duplicated_bundle_request_counted`

---

<a id="e-sell-rest-161"></a>

### E-SELL-REST-161 · Packed rows of the orders

`calculation` · trigger `called-by:get_data` · applies to Packed Item · confidence high

Packed item rows whose parent is one of the orders are read and grouped by order and order line.

**Evidence** [pending_so_items_for_purchase_request.py L236–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/pending_so_items_for_purchase_request/pending_so_items_for_purchase_request.py#L236-L245) `get_packed_items`

---

<a id="e-sell-rest-162"></a>

### E-SELL-REST-162 · Allocating unlinked request quantity across lines

`calculation` · trigger `called-by:get_data` · applies to Sales Order, Material Request · confidence high

For each order and item group, the quantity of requests linked only by order and item is shared out once: bundle component lines first, then direct lines. For each line with a remainder of ordered minus delivered minus already requested above zero, the smaller of that remainder and the unallocated quantity is added to its requested quantity and the request names are attached. Lines still pending afterwards are reported.

**Formula**

allocated = min(ordered - delivered - requested, unallocated)

**Evidence** [pending_so_items_for_purchase_request.py L131–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/pending_so_items_for_purchase_request/pending_so_items_for_purchase_request.py#L131-L155) `allocate_requests`; [pending_so_items_for_purchase_request.py L110–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/pending_so_items_for_purchase_request/pending_so_items_for_purchase_request.py#L110-L116) `get_data`

**Tests cited** `TestPendingSOItemsForPurchaseRequest.test_repeated_item_lines_count_linkless_request_once`, `TestPendingSOItemsForPurchaseRequest.test_bundle_request_does_not_clear_direct_line`

---

<a id="e-sell-rest-163"></a>

### E-SELL-REST-163 · Pending quantity row

`calculation` · trigger `called-by:allocate_requests` · applies to Sales Order · confidence high

Pending quantity is ordered minus requested minus delivered; rows with zero or less are dropped. The row lists the material requests separated by commas with the order date, customer, territory and company.

**Edge cases**

- No rounding is applied.

**Formula**

pending = ordered - requested - delivered

**Evidence** [pending_so_items_for_purchase_request.py L158–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/pending_so_items_for_purchase_request/pending_so_items_for_purchase_request.py#L158-L180) `add_pending_row`

**Tests cited** `TestPendingSOItemsForPurchaseRequest.test_untouched_line_stays_pending`

---

<a id="e-sell-rest-164"></a>

### E-SELL-REST-164 · Quotation Trends report data

`report` · trigger `report:Quotation Trends` · applies to Quotation · confidence high

The report builds columns and rows with the shared trend engine for Quotation and adds a chart. The engine defaults the fiscal year to the current one and the company to the user's default, requires fiscal year, based on, period and company, refuses equal based on and group by, and appends a total row.

**Refused when**

- A mandatory filter is missing or the fiscal year does not exist.
- Based on and group by are the same.

**Evidence** [quotation_trends.py L9–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/quotation_trends/quotation_trends.py#L9-L18) `execute`; [trends.py L62–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L62-L75) `validate_filters`; [trends.py L228–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L228-L243) `get_data`

**Tests cited** `TestQuotationTrends.test_yearly_item_amount_and_total`, `TestQuotationTrends.test_monthly_lands_in_june_bucket`

---

<a id="e-sell-rest-165"></a>

### E-SELL-REST-165 · Sales Order Trends report data

`report` · trigger `report:Sales Order Trends` · applies to Sales Order · confidence high

The report builds columns and rows with the shared trend engine for Sales Order and adds a chart. Submitted orders of the company within the fiscal year are aggregated; Closed orders are left out unless `include_closed_orders` is set.

**Evidence** [sales_order_trends.py L10–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_trends/sales_order_trends.py#L10-L18) `execute`; [trends.py L107–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L107-L113) `get_conditions`; [trends.py L131–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L131-L137) `get_base_query`

**Tests cited** `TestSalesOrderTrends.test_report_executes_with_group_by`

---

<a id="e-sell-rest-166"></a>

### E-SELL-REST-166 · Quotation Trends chart

`calculation` · trigger `report:Quotation Trends` · applies to Quotation · confidence high

The line chart shows the amount per period summed over the report rows; with no data there is no chart. The leading descriptive columns are skipped according to the basis (3 for Customer, 2 for Item, otherwise 1, plus 1 when grouping), the two total columns are excluded, and only the amount column of each quantity and amount pair is taken. The total row is skipped and, when grouping, so are the rows whose group cell is empty (the per-basis subtotal rows), so that values are not counted twice. Empty values count as 0. The series is labelled with the period and Quoted Amount, in the company currency.

**Evidence** [quotation_trends.py L21–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/quotation_trends/quotation_trends.py#L21-L69) `get_chart_data`

**Tests cited** `TestQuotationTrends.test_group_by_chart_matches_table_total_with_mixed_group_sizes`, `TestQuotationTrends.test_group_by_single_group_value_not_zeroed`

---

<a id="e-sell-rest-167"></a>

### E-SELL-REST-167 · Sales Order Trends chart

`calculation` · trigger `report:Sales Order Trends` · applies to Sales Order · confidence high

The line chart shows the amount per period summed over the report rows; with no data there is no chart. The leading descriptive columns are skipped according to the basis (3 for Customer, 2 for Item, otherwise 1, plus 1 when grouping), the two total columns are excluded, and only the amount column of each quantity and amount pair is taken. The total row is skipped and, when grouping, so are the rows whose group cell is empty (the per-basis subtotal rows), so that values are not counted twice. Empty values count as 0. The series is labelled with the period and Sales Value, in the company currency.

**Evidence** [sales_order_trends.py L21–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_trends/sales_order_trends.py#L21-L69) `get_chart_data`

**Tests cited** `TestSalesOrderTrends.test_total_row_not_double_counted_in_chart`, `TestSalesOrderTrends.test_chart_currency_matches_company_currency`, `TestSalesOrderTrends.test_group_by_chart_matches_table_total_with_mixed_group_sizes`

---

<a id="e-sell-rest-168"></a>

### E-SELL-REST-168 · Sales Analytics execution and All mode

`report` · trigger `report:Sales Analytics` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Payment Entry · confidence high

A from date later than the to date is refused. When the source is All, the tree type is forced to Customer, the measure to Value and the curve mode to total, and the analysis is run once each for Quotation, Sales Order, Delivery Note, Sales Invoice, Sales Invoice (due) and Payment Entry, with the outputs appended; otherwise it is run once.

**Refused when**

- From date is after to date.

**Evidence** [sales_analytics.py L14–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L14-L36) `execute`

---

<a id="e-sell-rest-169"></a>

### E-SELL-REST-169 · Appending the sections of the All analysis

`report` · trigger `called-by:sales_analytics.execute` · applies to Sales Order, Sales Invoice · confidence high

Each run's rows are preceded by a heading row naming the document type and followed by an empty row, and its first chart series is renamed to the document type (an empty series is created if there is none). Rows and series of later runs are appended to the first run's output, whose columns are kept.

**Evidence** [sales_analytics.py L39–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L39-L52) `append_report`

---

<a id="e-sell-rest-170"></a>

### E-SELL-REST-170 · Source document dates and the payment quantity refusal

`validation` · trigger `called-by:Analytics (also used by the purchase analytics report)` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Payment Entry, Purchase Order · confidence high

Quantity cannot be analysed for Payment Entry. The bucketing date is the transaction date for Quotation, Sales Order and Purchase Order, the due date for Sales Invoice (due), and the posting date otherwise; a document type beginning Sales Invoice is then read as Sales Invoice. The selected entities and the period column ranges are prepared.

**Refused when**

- Source Payment Entry with measure Quantity.

**Evidence** [sales_analytics.py L56–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L56-L84) `Analytics.__init__`

---

<a id="e-sell-rest-171"></a>

### E-SELL-REST-171 · Including subsidiary companies

`calculation` · trigger `called-by:Analytics.run` · applies to Company · confidence high

The company filter becomes a list. When the option to add subsidiaries is on and the company is a group, the descendant companies the user can list are added, found by nested set bounds.

**Evidence** [sales_analytics.py L86–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L86-L102) `Analytics.update_company_list_for_parent_company`

---

<a id="e-sell-rest-172"></a>

### E-SELL-REST-172 · Analytics run order and total row

`report` · trigger `called-by:sales_analytics.execute` · applies to Sales Order, Sales Invoice · confidence high

The company list, columns, data, entity filtering and chart are computed in that order. The automatic total row is suppressed for the tree types Supplier Group, Item Group, Customer Group, Territory and Order Type.

**Evidence** [sales_analytics.py L104–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L104-L123) `Analytics.run`

---

<a id="e-sell-rest-173"></a>

### E-SELL-REST-173 · Sales Analytics columns

`report` · trigger `called-by:Analytics.run` · applies to Customer, Supplier, Item · confidence high

The first column is the entity (plain text for Order Type); Customer, Supplier and Item add a name column, and Item also a stock unit column. One numeric column follows per period, then Total.

**Evidence** [sales_analytics.py L125–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L125-L162) `Analytics.get_columns`

---

<a id="e-sell-rest-174"></a>

### E-SELL-REST-174 · Which analyses exist per tree type and source

`report` · trigger `called-by:Analytics.run` · applies to Payment Entry, Quotation, Project · confidence high

Customer and Supplier trees list parties flat. Item, the customer group, supplier group and territory trees and the item group tree return no rows for Payment Entry. Order Type returns rows only for Quotation and Sales Order. Project returns no rows for Quotation. Group trees are rolled up; the other trees are flat.

**Evidence** [sales_analytics.py L164–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L164-L202) `Analytics.get_data`

---

<a id="e-sell-rest-175"></a>

### E-SELL-REST-175 · Documents included in Sales Analytics

`calculation` · trigger `called-by:Analytics queries` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Payment Entry · confidence high

Submitted documents of the listed companies whose bucketing date lies between the from and to dates are included; Sales Invoice, Purchase Invoice and Payment Entry additionally exclude opening entries.

**Edge cases**

- Returns are included and reduce the figures.

**Evidence** [sales_analytics.py L204–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L204-L215) `Analytics.document_filters`

---

<a id="e-sell-rest-176"></a>

### E-SELL-REST-176 · Value or quantity measure

`calculation` · trigger `called-by:Analytics queries` · applies to Sales Order, Sales Invoice · confidence high

For header based analyses the value measure is the company-currency net total (`base_net_total`) and the quantity measure is the stock quantity of the item lines.

**Evidence** [sales_analytics.py L217–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L217-L222) `Analytics.value_field`

---

<a id="e-sell-rest-177"></a>

### E-SELL-REST-177 · Permitted parent documents for item based analyses

`permission` · trigger `called-by:Analytics item and item group queries` · applies to Sales Order, Sales Invoice · confidence high

Item based analyses first take the names of the source documents the user may see that satisfy the document filters.

**Evidence** [sales_analytics.py L224–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L224-L230) `Analytics._get_permitted_parent_names`

---

<a id="e-sell-rest-178"></a>

### E-SELL-REST-178 · Entries for the Order Type tree

`calculation` · trigger `called-by:Analytics.get_data` · applies to Quotation, Sales Order · confidence high

Permission-filtered documents that have an order type are read with their order type, measure and date, then the order type tree is built.

**Evidence** [sales_analytics.py L232–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L232-L241) `Analytics.get_sales_transactions_based_on_order_type`

**Tests cited** `TestSalesAnalytics.test_order_type_synthetic_tree`, `TestSalesAnalytics.test_order_type_leaf_rows_in_sorted_order`

---

<a id="e-sell-rest-179"></a>

### E-SELL-REST-179 · Entries by customer or supplier

`calculation` · trigger `called-by:Analytics.get_data` · applies to Customer, Supplier, Quotation, Sales Order, Sales Invoice, Delivery Note · confidence high

For Payment Entry the payment reader is used. Otherwise permission-filtered documents give the party, party name and measure: the customer (for a Quotation the party it is addressed to, `party_name`, whatever its type) or the supplier. The first name seen for a party is shown.

**Evidence** [sales_analytics.py L243–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L243-L269) `Analytics.get_sales_transactions_based_on_customers_or_suppliers`

**Tests cited** `TestSalesAnalytics.test_customer_entity_filter`

---

<a id="e-sell-rest-180"></a>

### E-SELL-REST-180 · Payment entry amounts and signs

`calculation` · trigger `called-by:Analytics.get_sales_transactions_based_on_customers_or_suppliers` · applies to Payment Entry, Customer, Supplier · confidence high

Submitted, non-opening, permission-filtered payment entries of the party type with payment type Receive or Pay are taken. The amount is the company-currency received amount for Receive and paid amount for Pay. It is positive for the normal direction (Receive for customers, Pay for suppliers) and negative for the reverse, so refunds reduce the total.

**Formula**

signed = amount if payment_type is the inflow type else -amount

**Evidence** [sales_analytics.py L271–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L271-L299) `Analytics.get_payment_entries`

**Tests cited** `TestSalesAnalytics.test_payment_entry_scopes_party_type_and_signs_refunds`

---

<a id="e-sell-rest-181"></a>

### E-SELL-REST-181 · Entries by item

`calculation` · trigger `called-by:Analytics.get_data` · applies to Item · confidence high

Submitted item lines of the permitted documents give item code, name, stock unit and either the company-currency net amount or the stock quantity, dated by the parent. With no permitted document there are no entries.

**Evidence** [sales_analytics.py L301–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L301-L332) `Analytics.get_sales_transactions_based_on_items`

---

<a id="e-sell-rest-182"></a>

### E-SELL-REST-182 · Entries by customer group or territory

`calculation` · trigger `called-by:Analytics.get_data` · applies to Customer Group, Territory, Supplier Group · confidence high

Permission-filtered documents are read by their stored customer group or territory (by supplier for the Supplier Group tree, which is then mapped to the supplier group), and the tree is loaded.

**Evidence** [sales_analytics.py L334–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L334-L349) `Analytics.get_sales_transactions_based_on_customer_or_territory_group`

**Tests cited** `TestSalesAnalytics.test_customer_group_tree_rolls_up_to_root`, `TestSalesAnalytics.test_territory_tree_rolls_up_to_root`, `TestSalesAnalytics.test_supplier_group_tree_maps_supplier_to_group`

---

<a id="e-sell-rest-183"></a>

### E-SELL-REST-183 · Entries by item group

`calculation` · trigger `called-by:Analytics.get_data` · applies to Item Group · confidence high

Submitted item lines of permitted documents are read by the item group stored on the line with net amount or stock quantity; with no permitted document the tree is still listed with zeros.

**Evidence** [sales_analytics.py L351–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L351-L378) `Analytics.get_sales_transactions_based_on_item_group`

---

<a id="e-sell-rest-184"></a>

### E-SELL-REST-184 · Entries by project

`calculation` · trigger `called-by:Analytics.get_data` · applies to Project, Sales Order, Sales Invoice, Payment Entry · confidence medium

Permission-filtered documents with a non-empty project are read by project. For Payment Entry the received amount is used, without the party type or payment direction treatment of the customer view.

**Evidence** [sales_analytics.py L380–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L380-L394) `Analytics.get_sales_transactions_based_on_project`

---

<a id="e-sell-rest-185"></a>

### E-SELL-REST-185 · Restricting rows to selected entities

`report` · trigger `called-by:Analytics.run` · applies to Customer, Item, Customer Group, Territory · confidence high

When entities are selected, only their rows are kept and their indent is reset to 0. Group totals already include descendants at this point.

**Evidence** [sales_analytics.py L396–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L396-L411) `Analytics.filter_data_by_entities`

**Tests cited** `TestSalesAnalytics.test_parent_customer_group_filter_preserves_rollup`, `TestSalesAnalytics.test_customer_group_entity_filter`

---

<a id="e-sell-rest-186"></a>

### E-SELL-REST-186 · Flat rows per entity

`calculation` · trigger `called-by:Analytics.get_data` · applies to Customer, Item, Project · confidence high

One row per entity with data holds the amount of each listed period (0 when none) and their sum as Total; Item rows also carry the stock unit. Amounts in periods outside the listed columns are not included.

**Evidence** [sales_analytics.py L413–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L413-L434) `Analytics.get_rows`

---

<a id="e-sell-rest-187"></a>

### E-SELL-REST-187 · Rolling amounts up the group tree

`calculation` · trigger `called-by:Analytics.get_data` · applies to Customer Group, Territory, Item Group, Supplier Group · confidence high

Every node of the tree gets a row, children processed before parents, and each node's amount per period is added into its parent, so a group shows its own and all descendants' amounts. For Order Type only the synthetic root receives the children.

**Evidence** [sales_analytics.py L436–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L436-L455) `Analytics.get_rows_by_group`

**Tests cited** `TestSalesAnalytics.test_customer_group_by_quantity`

---

<a id="e-sell-rest-188"></a>

### E-SELL-REST-188 · Summing entries into periods

`calculation` · trigger `called-by:Analytics.get_rows` · applies to Sales Order, Sales Invoice · confidence high

Each entry is assigned to the period of its bucketing date and its value added per entity; for Supplier Group the supplier is first replaced by its group, and for Item the stock unit is remembered.

**Edge cases**

- When an item has several stock units in the data, the last one read is shown.

**Evidence** [sales_analytics.py L457–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L457-L468) `Analytics.get_periodic_data`

---

<a id="e-sell-rest-189"></a>

### E-SELL-REST-189 · Period labels

`naming` · trigger `called-by:Analytics columns and rows` · applies to Sales Order, Sales Invoice · confidence high

Weekly periods are labelled with the ISO week number and the calendar year of the date, monthly ones with month abbreviation and year, quarterly ones with quarter number and year, and all other ranges with the fiscal year containing the date (for the first listed company).

**Edge cases**

- Around new year the ISO week and calendar year can disagree, so a week can be split or two weeks can share a label.

**Porting notes**

- A port should use the ISO year with the ISO week.

**Evidence** [sales_analytics.py L470–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L470-L483) `Analytics.get_period`

---

<a id="e-sell-rest-190"></a>

### E-SELL-REST-190 · Building the period end dates

`calculation` · trigger `called-by:Analytics.__init__` · applies to Sales Order, Sales Invoice · confidence high

The start is moved to the first of the month for Monthly and Quarterly, to the fiscal year start for Yearly, and otherwise to the Monday on or before the from date. Each period ends 6 days later for Weekly or after 1, 3, 6 or 12 months minus one day, clipped to the to date, and the next starts the following day. The loop counts from 1 to 53 exclusive, which caps the number of periods.

**Conditions**

- Only the column ranges are widened; data is still filtered by the entered dates.

**Edge cases**

- Data falling after the last generated period is left out of the columns and totals.

**Evidence** [sales_analytics.py L485–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L485-L513) `Analytics.get_period_date_ranges`

---

<a id="e-sell-rest-191"></a>

### E-SELL-REST-191 · Loading the group tree

`calculation` · trigger `called-by:Analytics queries` · applies to Territory, Customer Group, Item Group, Supplier Group · confidence high

All nodes of the tree are read in tree order with their parent and given a depth (roots 0). Any other tree type is refused.

**Refused when**

- The tree type is not a territory, customer group, item group or supplier group.

**Porting notes**

- The whole tree is read without permission filtering.

**Evidence** [sales_analytics.py L515–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L515-L539) `Analytics.get_groups`

---

<a id="e-sell-rest-192"></a>

### E-SELL-REST-192 · Synthetic order type tree

`calculation` · trigger `called-by:Analytics.get_sales_transactions_based_on_order_type` · applies to Quotation, Sales Order · confidence high

A root called Order Types is created with one child for every distinct non-empty order type stored in the source table, ordered by name; the root has depth 0 and the children depth 1. A source that is not a document type is refused.

**Refused when**

- The source is not an existing document type.

**Edge cases**

- The list of order types includes those on drafts and cancelled documents of any company.

**Evidence** [sales_analytics.py L541–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L541-L559) `Analytics.get_teams`

---

<a id="e-sell-rest-193"></a>

### E-SELL-REST-193 · Supplier to supplier group map

`calculation` · trigger `called-by:Analytics.get_sales_transactions_based_on_customer_or_territory_group` · applies to Supplier · confidence high

A mapping from each supplier name to its supplier group is loaded for all suppliers, without any permission filter; the Supplier Group tree uses it to replace each document's supplier with that group.

**Evidence** [sales_analytics.py L561–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L561-L564) `Analytics.get_supplier_parent_child_map`

---

<a id="e-sell-rest-194"></a>

### E-SELL-REST-194 · Sales Analytics chart curves

`report` · trigger `called-by:Analytics.run` · applies to Sales Order, Sales Invoice · confidence high

The line chart is labelled by the period columns. With curve mode select no series are drawn. Otherwise each row becomes a series named by the entity name or entity. Mode non-zeros drops series whose values sum to 0; mode total keeps only depth 0 rows for trees and otherwise adds all rows into one series named Total. The chart is formatted as currency for Value and as a number for Quantity.

**Evidence** [sales_analytics.py L566–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L566-L606) `Analytics.get_chart_data`

---

<a id="e-sell-rest-195"></a>

### E-SELL-REST-195 · Sales Order Analysis execution

`report` · trigger `report:Sales Order Analysis` · applies to Sales Order · confidence high

Without filters nothing is returned. A missing company is replaced by the default company. After validation the rows are read; delivery times are computed unless grouping by item; with no rows the output is empty; otherwise rows are completed, charted and optionally grouped.

**Evidence** [sales_order_analysis.py L18–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L18-L36) `execute`

**Tests cited** `TestSalesOrderAnalysis.test_12_company_falls_back_to_the_default`

---

<a id="e-sell-rest-196"></a>

### E-SELL-REST-196 · Sales Order Analysis filter validation

`validation` · trigger `called-by:sales_order_analysis.execute` · applies to Sales Order · confidence high

Company is mandatory, the from date may not be later than the to date, a to date without a from date is refused, and grouping by Sales Order and by item cannot both be chosen.

**Refused when**

- No company is available.
- A to date is given without a from date.
- Both grouping options are set.

**Edge cases**

- A from date greater than the to date is refused by the date range check.

**Evidence** [sales_order_analysis.py L39–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L39-L50) `validate_filters`

**Tests cited** `TestSalesOrderAnalysis.test_10_group_by_filters_cannot_be_combined`, `TestSalesOrderAnalysis.test_13_company_is_mandatory_without_a_default`

---

<a id="e-sell-rest-197"></a>

### E-SELL-REST-197 · Orders included in the analysis

`permission` · trigger `called-by:sales_order_analysis.get_data` · applies to Sales Order · confidence high

Permitted submitted orders of the company are taken, excluding statuses Stopped and On Hold, filtered by transaction date only when both dates are given, and by the chosen orders and statuses.

**Evidence** [sales_order_analysis.py L125–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L125-L146) `get_permitted_sales_orders`

**Tests cited** `TestSalesOrderAnalysis.test_14_user_permission_restricts_rows_and_chart`

---

<a id="e-sell-rest-198"></a>

### E-SELL-REST-198 · Order line quantities, delay and amounts

`calculation` · trigger `called-by:sales_order_analysis.execute` · applies to Sales Order, Delivery Note, Sales Invoice · confidence high

One row per order line, ordered by order date and item code, optionally limited to a warehouse and its children. Delay is today minus delivery date in days, 0 for orders Completed, To Bill or Closed. Pending quantity is quantity minus delivered quantity and pending amount is line amount minus billed amount, both 0 when Closed. Billed quantity sums submitted invoice line quantities times their conversion factor, excluding returns unless they update the order's billed amount, divided by the order line conversion factor. Delivered amount is delivered quantity times company-currency rate; billed amount is billed amount times the order conversion rate (1 if empty).

**Porting notes**

- Uses the application date for today so the database time zone does not matter.
- No rounding is applied to these figures.

**Formula**

billed_qty = sum(sii.qty * sii.conversion_factor) / soi.conversion_factor; pending_amount = base_amount - billed_amt * conversion_rate

**Evidence** [sales_order_analysis.py L53–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L53-L122) `get_data`

**Tests cited** `TestSalesOrderAnalysis.test_06_so_pending_delivery_with_multiple_delivery_notes`, `TestSalesOrderAnalysis.test_15_closed_order_reports_nothing_pending`, `TestSalesOrderAnalysis.test_16_credit_note_keeps_billed_qty_consistent_with_amount`, `TestSalesOrderAnalysis.test_17_warehouse_filter_includes_child_warehouses`

---

<a id="e-sell-rest-199"></a>

### E-SELL-REST-199 · Time taken to deliver

`calculation` · trigger `called-by:sales_order_analysis.execute` · applies to Sales Order, Delivery Note · confidence high

For each order line with a submitted delivery note line, the seconds from the order transaction date to the latest delivery note posting date are computed and keyed by order and item code.

**Edge cases**

- When an order has the same item on several lines, only one line's value survives.

**Porting notes**

- The expression differs between PostgreSQL and MariaDB.

**Evidence** [sales_order_analysis.py L149–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L149-L197) `get_so_elapsed_time`

---

<a id="e-sell-rest-200"></a>

### E-SELL-REST-200 · Completing rows and chart totals

`calculation` · trigger `called-by:sales_order_analysis.execute` · applies to Sales Order · confidence high

Billed and pending amounts of all lines are totalled for the chart. Quantity to bill is quantity minus billed quantity, 0 for Closed orders, and may be negative. A negative delay becomes 0. Time taken is set only for orders with status To Bill or Completed, otherwise 0. Grouping is applied last.

**Formula**

qty_to_bill = qty - billed_qty

**Evidence** [sales_order_analysis.py L213–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L213-L235) `prepare_data`

**Tests cited** `TestSalesOrderAnalysis.test_04_so_completed`, `TestSalesOrderAnalysis.test_billed_qty_after_credit_note_in_another_uom`

---

<a id="e-sell-rest-201"></a>

### E-SELL-REST-201 · Grouping the analysis by sales order

`calculation` · trigger `called-by:sales_order_analysis.prepare_data` · applies to Sales Order · confidence high

Lines of an order are merged into its first line: the listed quantities and amounts are summed and the delay becomes the smallest non-zero delay of the lines, or 0 when none is overdue. Other values come from the first line.

**Edge cases**

- Quantities in different units are added together.

**Evidence** [sales_order_analysis.py L238–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L238-L250) `group_by_sales_order`; [sales_order_analysis.py L253–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L253-L256) `least_delay`; [sales_order_analysis.py L279–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L279-L281) `add_aggregated_fields`

**Tests cited** `TestSalesOrderAnalysis.test_18_group_by_so_delay_ignores_zero_delay_rows`

---

<a id="e-sell-rest-202"></a>

### E-SELL-REST-202 · Grouping the analysis by item

`calculation` · trigger `called-by:sales_order_analysis.prepare_data` · applies to Item, Sales Order · confidence high

Lines are merged per company, item code and unit, the listed quantities and amounts summed, and the result sorted by company, item and unit.

**Evidence** [sales_order_analysis.py L259–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L259-L276) `group_by_item`

**Tests cited** `TestSalesOrderAnalysis.test_08_group_by_item_across_sales_orders`, `TestSalesOrderAnalysis.test_09_group_by_item_keeps_each_uom_apart`, `TestSalesOrderAnalysis.test_11_group_by_item_keeps_each_company_apart`

---

<a id="e-sell-rest-203"></a>

### E-SELL-REST-203 · Analysis amount-to-bill chart

`report` · trigger `called-by:sales_order_analysis.prepare_data` · applies to Sales Order · confidence high

A donut chart compares the amount still to bill with the billed amount, summed over all lines.

**Evidence** [sales_order_analysis.py L284–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L284-L291) `prepare_chart_data`

---

<a id="e-sell-rest-204"></a>

### E-SELL-REST-204 · Columns of the analysis by grouping

`report` · trigger `called-by:sales_order_analysis.execute` · applies to Sales Order · confidence high

Grouping by item shows item, unit, quantities, amounts and company. Otherwise the columns are date, order, status and customer, then item and description (not when grouped by order), quantities, amounts, delivery date, delay and time taken, warehouse (not when grouped by order) and company.

**Evidence** [sales_order_analysis.py L294–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L294-L310) `get_columns`; [sales_order_analysis.py L313–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L313-L318) `get_grouped_by_item_columns`

---

<a id="e-sell-rest-205"></a>

### E-SELL-REST-205 · Sales partner report run order

`report` · trigger `report:Sales Partner Commission Summary; report:Sales Partner Transaction Summary` · applies to Sales Order, Sales Invoice, Delivery Note, POS Invoice · confidence high

The sales partner reports validate the filters, build columns, query and return the rows. The base report does not define columns itself; each concrete report must.

**Refused when**

- The base class is used directly without column definitions (a programming error).

**Evidence** [sales_partner_commission_summary.py L40–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L40-L45) `SalesPartnerSummaryReport.run`; [sales_partner_commission_summary.py L73–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L73-L77) `SalesPartnerSummaryReport.prepare_columns`; [sales_partner_commission_summary.py L16–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L16-L20) `execute`

---

<a id="e-sell-rest-206"></a>

### E-SELL-REST-206 · Sales partner report filter validation

`validation` · trigger `called-by:SalesPartnerSummaryReport.run` · applies to Sales Order, Sales Invoice, Delivery Note, POS Invoice · confidence high

A document type among the four sales transaction types and a company are required, and the from date may not be later than the to date. The date field is the transaction date, labelled Order Date, for Sales Order and the posting date, labelled Posting Date, for the others.

**Refused when**

- No document type is given.
- The document type is not one of the allowed four.
- No company is given.
- From date is after to date.

**Evidence** [sales_partner_commission_summary.py L47–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L47-L65) `SalesPartnerSummaryReport.validate_filters`; [sales_partner_commission_summary.py L67–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L67-L71) `SalesPartnerSummaryReport._set_date_field_and_label`

**Tests cited** `TestSalesPartnerCommissionSummary.test_doctype_filters`, `TestSalesPartnerCommissionSummary.test_posting_date_column_label`

---

<a id="e-sell-rest-207"></a>

### E-SELL-REST-207 · Sales partner report base rows

`report` · trigger `called-by:SalesPartnerSummaryReport.run` · applies to Sales Order, Sales Invoice, Delivery Note, POS Invoice · confidence high

Rows come from submitted documents that have a sales partner, with name, customer, territory, date, partner, header commission rate and the company's default currency, ordered by document name descending then partner.

**Evidence** [sales_partner_commission_summary.py L90–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L90-L111) `SalesPartnerSummaryReport._build_report_base_query`; [sales_partner_commission_summary.py L84–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L84-L88) `SalesPartnerSummaryReport.build_report_query`

---

<a id="e-sell-rest-208"></a>

### E-SELL-REST-208 · Common filters of sales partner reports

`report` · trigger `called-by:SalesPartnerSummaryReport.build_report_query` · applies to Sales Order, Sales Invoice, Delivery Note, POS Invoice · confidence high

Exact filters on company, customer, territory and sales partner and inclusive date bounds on the type's date field are applied, plus the company permission restriction.

**Evidence** [sales_partner_commission_summary.py L119–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L119-L136) `SalesPartnerSummaryReport._apply_common_filters`

---

<a id="e-sell-rest-209"></a>

### E-SELL-REST-209 · Company permission restriction of sales partner reports

`permission` · trigger `called-by:SalesPartnerSummaryReport._apply_common_filters` · applies to Company · confidence high

When the user has Company user permissions applicable to the document type, rows are limited to those companies. No other user permissions are applied by the query.

**Evidence** [sales_partner_commission_summary.py L138–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L138-L147) `SalesPartnerSummaryReport._get_allowed_companies_condition`

**Tests cited** `TestSalesPartnerCommissionSummary.test_company_restriction_not_leaked`

---

<a id="e-sell-rest-210"></a>

### E-SELL-REST-210 · Sales partner commission summary columns

`report` · trigger `report:Sales Partner Commission Summary` · applies to Sales Order, Sales Invoice, Delivery Note, POS Invoice · confidence high

One row per document shows customer, territory, date, the company-currency net total as amount, sales partner, the header commission rate and the stored total commission (`total_commission`).

**Edge cases**

- The report computes no commission of its own.

**Evidence** [sales_partner_commission_summary.py L171–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L171-L188) `SalesPartnerCommissionSummaryReport.prepare_columns`; [sales_partner_commission_summary.py L190–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L190-L194) `SalesPartnerCommissionSummaryReport.extend_report_query`

**Tests cited** `TestSalesPartnerCommissionSummary.test_sales_order_sp_commission_summary`, `TestSalesPartnerCommissionSummary.test_pos_invoice_sp_commission_summary`

---

<a id="e-sell-rest-211"></a>

### E-SELL-REST-211 · Target variance report entry points and periods

`report` · trigger `report:Sales Partner Target Variance based on Item Group; report:Sales Person Target Variance Based On Item Group; report:Territory Target Variance Based On Item Group` · applies to Sales Partner, Sales Person, Territory, Target Detail · confidence high

The three reports share one implementation for their master type. Periods are built over the chosen fiscal year with the chosen periodicity; each output row is labelled with the master and the item group, and with no targets only the columns are returned.

**Evidence** [item_group_wise_sales_target_variance.py L15–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L15-L38) `get_data_column`; [sales_partner_target_variance_based_on_item_group.py L10–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/sales_partner_target_variance_based_on_item_group.py#L10-L11) `execute`; [sales_person_target_variance_based_on_item_group.py L10–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_target_variance_based_on_item_group/sales_person_target_variance_based_on_item_group.py#L10-L11) `execute`; [territory_target_variance_based_on_item_group.py L10–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/territory_target_variance_based_on_item_group/territory_target_variance_based_on_item_group.py#L10-L11) `execute`

---

<a id="e-sell-rest-212"></a>

### E-SELL-REST-212 · Period buckets of the target reports

`calculation` · trigger `called-by:get_data_column` · applies to Fiscal Year · confidence high

Buckets start at the fiscal year start and last 12, 6, 3 or 1 months minus a day for Yearly, Half-Yearly, Quarterly or Monthly, the last one clipped to the year end. Each has a key made from the month and year of its end date (with the day added on a clash).

**Evidence** [financial_statements.py L228–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L228-L277) `get_period_list`; [item_group_wise_sales_target_variance.py L15–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L15-L25) `get_data_column`

---

<a id="e-sell-rest-213"></a>

### E-SELL-REST-213 · Targets, achieving masters and actuals assembly

`calculation` · trigger `called-by:get_data_column` · applies to Target Detail, Sales Partner, Sales Person, Territory · confidence high

Target rows of the master type are collected, then the item groups per master and the set of masters whose sales count for each target holder; actual sales are read for all those masters and combined with targets. The date field is the transaction date for Sales Order and the posting date otherwise. With no target rows nothing is computed.

**Evidence** [item_group_wise_sales_target_variance.py L41–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L41-L73) `get_data`

---

<a id="e-sell-rest-214"></a>

### E-SELL-REST-214 · Which masters count toward a target

`calculation` · trigger `called-by:item_group_wise_sales_target_variance.get_data` · applies to Sales Person, Territory, Sales Partner · confidence high

For Territory and Sales Person a target holder's actuals include itself and every descendant in the tree (nodes whose left bound lies within its bounds); a holder that no longer exists is left out of the map. For Sales Partner only the partner itself counts.

**Evidence** [item_group_wise_sales_target_variance.py L76–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L76-L86) `get_sales_user_map`

**Tests cited** `TestSalesPersonTargetVarianceBasedOnItemGroup.test_group_target_includes_descendant_sales`

---

<a id="e-sell-rest-215"></a>

### E-SELL-REST-215 · Target variance columns

`report` · trigger `called-by:get_data_column` · applies to Sales Partner, Sales Person, Territory · confidence high

Columns are the master, the item group, then per period Target, Achieved and Variance, then total target, achieved and variance. Figures are numbers when the target basis is Quantity and currency values otherwise.

**Evidence** [item_group_wise_sales_target_variance.py L89–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L89-L168) `get_columns`

---

<a id="e-sell-rest-216"></a>

### E-SELL-REST-216 · Target per period from monthly distribution

`calculation` · trigger `called-by:item_group_wise_sales_target_variance.get_data` · applies to Target Detail, Monthly Distribution · confidence high

Each target row contributes to the row keyed by its master and item group (blank meaning all groups). For every period the target quantity (`target_qty`) or target amount (`target_amount`), by the chosen basis, is multiplied by the distribution percentage for that period and divided by 100, and added to the period target and total target. Several target rows with the same key are summed.

**Conditions**

- Each target row names a Monthly Distribution (`distribution_id`).

**Formula**

target for a period = target figure * distribution percentage of the period / 100

**Evidence** [item_group_wise_sales_target_variance.py L171–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L171-L196) `prepare_data`; [monthly_distribution.py L60–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.py#L60-L70) `get_periodwise_distribution_data`

**Tests cited** `TestSalesPersonTargetVarianceBasedOnItemGroup.test_achieved_target_and_variance`, `TestSalesPersonTargetVarianceBasedOnItemGroup.test_duplicate_target_inputs_count_actuals_once`

---

<a id="e-sell-rest-217"></a>

### E-SELL-REST-217 · Distribution percentage of a period

`calculation` · trigger `called-by:get_periodwise_distribution_data` · applies to Monthly Distribution · confidence high

The percentage of a period is the sum of the distribution's percentage allocations for the calendar months covered by the period, starting at the month of its start date and running for 1, 3, 6 or 12 months according to the periodicity.

**Evidence** [monthly_distribution.py L73–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.py#L73-L84) `get_percentage`; [monthly_distribution.py L63–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.py#L63-L63) `get_periodwise_distribution_data`; [item_group_wise_sales_target_variance.py L190–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L190-L194) `prepare_data`

---

<a id="e-sell-rest-218"></a>

### E-SELL-REST-218 · Achieved, variance and totals of target rows

`calculation` · trigger `called-by:item_group_wise_sales_target_variance.get_data` · applies to Sales Partner, Sales Person, Territory, Item Group · confidence high

For each keyed row and period, achieved is the sum of quantity or net amount of actual lines whose master is one that counts for the row, whose date is within the period inclusive, and, when the row names an item group, whose item group is that group or one listed under it. Variance is achieved minus target; total achieved and total variance are accumulated likewise.

**Edge cases**

- A master with both an overall target and group targets counts the same sales in several rows, so column totals double count.

**Formula**

achieved = sum(matching lines); variance = achieved - target; total_variance = total_achieved - total_target

**Evidence** [item_group_wise_sales_target_variance.py L198–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L198-L216) `prepare_data`; [item_group_wise_sales_target_variance.py L183–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L183-L184) `prepare_data`

**Tests cited** `TestTerritoryTargetVarianceBasedOnItemGroup.test_overall_target_counts_all_item_groups`, `TestTerritoryTargetVarianceBasedOnItemGroup.test_group_target_includes_descendant_sales`

---

<a id="e-sell-rest-219"></a>

### E-SELL-REST-219 · Item groups counted under a group target

`calculation` · trigger `called-by:prepare_data` · applies to Item Group · confidence medium

All item groups are read from the deepest up, and each parent collects the leaf groups below it: a child contributes its own collected leaves, or itself when it has none.

**Edge cases**

- Intermediate groups below a target group are not in the list, so sales lines recorded directly on such a group are not counted.

**Evidence** [item_group_wise_sales_target_variance.py L219–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L219-L235) `get_item_group_parent_child_map`

---

<a id="e-sell-rest-220"></a>

### E-SELL-REST-220 · Actual sales read for target variance

`calculation` · trigger `called-by:item_group_wise_sales_target_variance.get_data` · applies to Sales Order, Delivery Note, Sales Invoice, POS Invoice, Sales Team · confidence high

Lines of submitted documents of the chosen type dated within the fiscal year, of the chosen company if any, and permitted to the user, are read with item group, date, stock quantity and company-currency net amount. For Sales Person the lines are joined to the sales team of the document and both figures are multiplied by the allocated percentage over 100; for Territory and Sales Partner the header field is used unscaled.

**Edge cases**

- Returns are included as negative figures; document status such as Closed is not considered.

**Formula**

for Sales Person: quantity = stock_qty * allocated_percentage / 100; amount = base_net_amount * allocated_percentage / 100

**Evidence** [item_group_wise_sales_target_variance.py L238–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L238-L283) `get_actual_data`

**Tests cited** `TestSalesPersonTargetVarianceBasedOnItemGroup.test_sales_team_scoped_to_report_doctype`, `TestSalesPersonTargetVarianceBasedOnItemGroup.test_company_filter_excludes_other_company_sales`, `TestTerritoryTargetVarianceBasedOnItemGroup.test_achieved_respects_user_permissions`

---

<a id="e-sell-rest-221"></a>

### E-SELL-REST-221 · Target rows read for the variance reports

`report` · trigger `called-by:item_group_wise_sales_target_variance.get_data` · applies to Target Detail · confidence high

Target detail rows belonging to the master type are read, restricted to the fiscal year when given, with the parent, item group, the chosen target figure and the distribution. No permission filter and no company filter apply to targets.

**Evidence** [item_group_wise_sales_target_variance.py L286–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L286-L298) `get_parents_data`

---

<a id="e-sell-rest-222"></a>

### E-SELL-REST-222 · Sales partner transaction summary columns

`report` · trigger `report:Sales Partner Transaction Summary` · applies to Sales Order, Delivery Note, Sales Invoice, POS Invoice · confidence high

The report reuses the sales partner base query and shows one row per item line: document, customer, territory, date, item code, item group, brand, quantity, rate, amount, sales partner, commission rate and commission.

**Evidence** [sales_partner_transaction_summary.py L14–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_transaction_summary/sales_partner_transaction_summary.py#L14-L18) `execute`; [sales_partner_transaction_summary.py L22–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_transaction_summary/sales_partner_transaction_summary.py#L22-L49) `SalesPartnerTransactionSummaryReport.prepare_columns`

**Tests cited** `TestSalesPartnerTransactionSummary.test_sales_order_sp_transaction_summary`, `TestSalesPartnerTransactionSummary.test_posting_date_column_label`

---

<a id="e-sell-rest-223"></a>

### E-SELL-REST-223 · Line commission in the sales partner transaction summary

`calculation` · trigger `called-by:SalesPartnerSummaryReport.build_report_query` · applies to Sales Invoice, Sales Order, Delivery Note, POS Invoice · confidence high

Each item line gives company-currency net rate, quantity and company-currency net amount. Its commission is the line net amount times the header commission rate over 100 when the line grants commission (`grant_commission`), otherwise 0.

**Edge cases**

- No rounding is applied in the report.

**Formula**

commission = base_net_amount * commission_rate / 100 if grant_commission = 1 else 0

**Evidence** [sales_partner_transaction_summary.py L51–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_transaction_summary/sales_partner_transaction_summary.py#L51-L72) `SalesPartnerTransactionSummaryReport.extend_report_query`

**Tests cited** `TestSalesPartnerTransactionSummary.test_sales_invoice_sp_transaction_summary`, `TestSalesPartnerTransactionSummary.test_delivery_note_sp_transaction_summary`

---

<a id="e-sell-rest-224"></a>

### E-SELL-REST-224 · Return, brand and item group filters of the partner transaction summary

`report` · trigger `called-by:SalesPartnerSummaryReport.build_report_query` · applies to Item Group, Brand · confidence high

Unless return entries are accounted for (`account_for_return_entries`, falling back to the older key `show_return_entries` when the new one is absent), only lines with a positive quantity are listed. Brand is matched exactly on the line, and an item group matches that group and all its sub-groups on the line.

**Evidence** [sales_partner_transaction_summary.py L74–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_transaction_summary/sales_partner_transaction_summary.py#L74-L87) `SalesPartnerTransactionSummaryReport.apply_filters`

---

<a id="e-sell-rest-225"></a>

### E-SELL-REST-225 · Sales person commission rows

`report` · trigger `report:Sales Person Commission Summary` · applies to Sales Order, Delivery Note, Sales Invoice, Sales Team · confidence high

A from date later than the to date is refused. One row per document and sales team row gives document, customer, territory, date, amount, sales person, allocated percentage, commission rate, allocated amount and incentives. The document amount (company-currency net total) appears only on the first row of each document so that the total row does not repeat it.

**Refused when**

- From date is after to date.

**Edge cases**

- Commission and incentive values are those stored on the sales team rows; nothing is recomputed.

**Evidence** [sales_person_commission_summary.py L12–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_commission_summary/sales_person_commission_summary.py#L12-L41) `execute`

**Tests cited** `TestSalesPersonCommissionSummary.test_commission_row_matches_sales_team_entry`, `TestSalesPersonCommissionSummary.test_amount_shown_once_per_document`

---

<a id="e-sell-rest-226"></a>

### E-SELL-REST-226 · Sales person commission columns and required document type

`validation` · trigger `called-by:sales_person_commission_summary.execute` · applies to Sales Order, Delivery Note, Sales Invoice · confidence high

A document type is required. Columns are the document, customer, territory, posting date, amount, sales person, contribution percentage, commission rate, contribution amount and incentives.

**Refused when**

- No document type is selected.

**Edge cases**

- The server does not restrict which document type name may be passed.

**Evidence** [sales_person_commission_summary.py L44–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_commission_summary/sales_person_commission_summary.py#L44-L100) `get_columns`

**Tests cited** `TestSalesPersonCommissionSummary.test_doc_type_is_mandatory`

---

<a id="e-sell-rest-227"></a>

### E-SELL-REST-227 · Sales person commission query

`report` · trigger `called-by:sales_person_commission_summary.execute` · applies to Sales Team · confidence medium

Documents of the chosen type are joined to their sales team rows and ordered by document name and sales person. The date is the transaction date for Sales Order and the posting date otherwise. The query is built directly on the tables without applying user permissions.

**Porting notes**

- Restrict rows by the user's permissions in a port if required; this code does not.

**Evidence** [sales_person_commission_summary.py L103–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_commission_summary/sales_person_commission_summary.py#L103-L130) `get_entries`

---

<a id="e-sell-rest-228"></a>

### E-SELL-REST-228 · Sales person commission filters

`report` · trigger `called-by:sales_person_commission_summary.get_entries` · applies to Sales Person, Company, Customer, Territory · confidence high

Only submitted documents are listed, filtered by date (between, on or after, or on or before), company, customer and territory, and by sales person including all persons under it in the tree.

**Evidence** [sales_person_commission_summary.py L133–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_commission_summary/sales_person_commission_summary.py#L133-L157) `get_conditions`

**Tests cited** `TestSalesPersonCommissionSummary.test_group_sales_person_filter_includes_members`, `TestSalesPersonCommissionSummary.test_sales_person_filter_scopes_rows`

---

<a id="e-sell-rest-229"></a>

### E-SELL-REST-229 · Sales person transaction summary rows

`calculation` · trigger `report:Sales Person-wise Transaction Summary` · applies to Sales Order, Delivery Note, Sales Invoice, Sales Team · confidence high

A from date later than the to date is refused. A line is listed when its stock quantity is above zero or return entries are requested (`show_return_entries`). Its stock quantity and net amount appear only on the first listed row of that item line; every row shows the sales person, percentage, contribution quantity (stock quantity times percentage over 100) and contribution amount, with item group and brand from the item master and the filtered company's currency.

**Refused when**

- From date is after to date.

**Formula**

contribution quantity = stock_qty * allocated_percentage / 100

**Evidence** [sales_person_wise_transaction_summary.py L13–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_wise_transaction_summary/sales_person_wise_transaction_summary.py#L13-L55) `execute`

**Tests cited** `TestSalesPersonWiseTransactionSummary.test_item_line_contribution`, `TestSalesPersonWiseTransactionSummary.test_qty_and_amount_shown_once_per_item_line`, `TestSalesPersonWiseTransactionSummary.test_no_blank_row_appended`

---

<a id="e-sell-rest-230"></a>

### E-SELL-REST-230 · Sales person transaction summary document type check

`validation` · trigger `called-by:sales_person_wise_transaction_summary.execute` · applies to Sales Order, Delivery Note, Sales Invoice · confidence high

The document type is required and must be Sales Order, Sales Invoice or Delivery Note.

**Refused when**

- No document type is selected.
- The document type is not one of the three allowed.

**Evidence** [sales_person_wise_transaction_summary.py L58–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_wise_transaction_summary/sales_person_wise_transaction_summary.py#L58-L65) `validate_filters`

**Tests cited** `TestSalesPersonWiseTransactionSummary.test_doc_type_is_mandatory`, `TestSalesPersonWiseTransactionSummary.test_invalid_doc_type_throws`

---

<a id="e-sell-rest-231"></a>

### E-SELL-REST-231 · Sales person transaction summary columns

`report` · trigger `called-by:sales_person_wise_transaction_summary.execute` · applies to Sales Order, Delivery Note, Sales Invoice · confidence medium

Columns are document, customer, territory, warehouse, posting date, item code, item group, brand, quantity, amount, sales person, contribution percentage, contribution quantity, contribution amount and a hidden currency.

**Edge cases**

- The quantity column keeps a sales order wording for every document type.

**Evidence** [sales_person_wise_transaction_summary.py L68–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_wise_transaction_summary/sales_person_wise_transaction_summary.py#L68-L158) `get_columns`

---

<a id="e-sell-rest-232"></a>

### E-SELL-REST-232 · Quantity and amount of closed documents in the sales person summary

`calculation` · trigger `called-by:sales_person_wise_transaction_summary.execute` · applies to Sales Order, Delivery Note, Sales Invoice · confidence high

For a document with status Closed, only the fulfilled part counts: the fulfilled quantity (delivered quantity for Sales Order, line quantity otherwise) gives stock quantity as quantity times conversion factor and net amount as company-currency net rate times quantity. Other documents use the line stock quantity and net amount. Contribution amount is the chosen net amount times allocated percentage over 100.

**Formula**

closed: stock_qty = q * conversion_factor; amount = base_net_rate * q; else stock_qty and base_net_amount of the line

**Evidence** [sales_person_wise_transaction_summary.py L161–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_wise_transaction_summary/sales_person_wise_transaction_summary.py#L161-L189) `get_entries`

**Tests cited** `TestSalesPersonWiseTransactionSummary.test_closed_document_amount_not_scaled_by_conversion_factor`

---

<a id="e-sell-rest-233"></a>

### E-SELL-REST-233 · Sales person transaction summary query and filters

`report` · trigger `called-by:sales_person_wise_transaction_summary.execute` · applies to Sales Order, Delivery Note, Sales Invoice, Sales Person, Item · confidence high

Submitted documents the user may see, filtered by company, customer, territory and date, are joined to item lines and sales team rows of that document type. A sales person filter includes all persons under it. With an item group or brand filter, lines are limited to matching items, and no matching item gives no rows. Rows are ordered by sales person, then document name descending.

**Evidence** [sales_person_wise_transaction_summary.py L191–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_wise_transaction_summary/sales_person_wise_transaction_summary.py#L191-L246) `get_entries`

---

<a id="e-sell-rest-234"></a>

### E-SELL-REST-234 · Items matched by item group and brand

`calculation` · trigger `called-by:sales_person_wise_transaction_summary.get_entries` · applies to Item, Item Group, Brand · confidence high

Items whose item group is the chosen group or a descendant of it, and whose brand equals the chosen brand, are selected; each condition applies only when given.

**Edge cases**

- An item group that does not exist raises an index error.

**Evidence** [sales_person_wise_transaction_summary.py L249–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_wise_transaction_summary/sales_person_wise_transaction_summary.py#L249-L269) `get_items`

---

<a id="e-sell-rest-235"></a>

### E-SELL-REST-235 · Item group and brand lookup for the summary

`report` · trigger `called-by:sales_person_wise_transaction_summary.execute` · applies to Item · confidence high

Item group and brand are read for every item without permission filtering.

**Evidence** [sales_person_wise_transaction_summary.py L272–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_wise_transaction_summary/sales_person_wise_transaction_summary.py#L272-L277) `get_item_details`

---

<a id="e-sell-rest-236"></a>

### E-SELL-REST-236 · Territory-wise Sales columns and currency

`report` · trigger `report:Territory-wise Sales` · applies to Territory, Company · confidence high

The report shows territory, opportunity, quotation, order and billing amounts. The currency shown is the default currency, replaced by the selected company's default currency when a company is chosen.

**Edge cases**

- Without a company filter, amounts of several company currencies are added and labelled with the default one.

**Evidence** [territory_wise_sales.py L13–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/territory_wise_sales/territory_wise_sales.py#L13-L17) `execute`; [territory_wise_sales.py L20–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/territory_wise_sales/territory_wise_sales.py#L20-L63) `get_columns`

---

<a id="e-sell-rest-237"></a>

### E-SELL-REST-237 · Territory totals along the opportunity to invoice chain

`calculation` · trigger `report:Territory-wise Sales` · applies to Opportunity, Quotation, Sales Order, Sales Invoice, Territory · confidence high

Opportunities are read, then the quotations of the surviving opportunities, the orders of the surviving quotations and the invoices of the surviving orders, each stage being restricted before the next. Every territory is listed. Its opportunities are those carrying that territory; quotations, orders and invoices are attributed through the chain regardless of their own territory. Opportunity amounts use the converted value and the others the grand total in company currency.

**Edge cases**

- Sales not originating from an opportunity are not reported.
- An order or invoice linked to chains in two territories is counted in full in both.

**Evidence** [territory_wise_sales.py L66–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/territory_wise_sales/territory_wise_sales.py#L66-L125) `get_data`

**Tests cited** `TestTerritoryWiseSales.test_opportunity_amount_grouped_by_territory`, `TestTerritoryWiseSales.test_quotation_amount_flows_from_opportunity`

---

<a id="e-sell-rest-238"></a>

### E-SELL-REST-238 · Company and customer restriction of chain rows

`permission` · trigger `called-by:territory_wise_sales.get_data` · applies to Opportunity, Quotation, Sales Order, Sales Invoice · confidence high

At each stage a row is dropped when a company filter is set and differs, when the user's company permissions for that document type exclude it, or when customer permissions exist and the party is not permitted. For opportunities and quotations the customer test applies only when the party is a Customer.

**Porting notes**

- Permissions are applied by hand because the queries bypass the framework's checks.

**Evidence** [territory_wise_sales.py L128–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/territory_wise_sales/territory_wise_sales.py#L128-L148) `restrict`

---

<a id="e-sell-rest-239"></a>

### E-SELL-REST-239 · Opportunities of the territory report

`calculation` · trigger `called-by:territory_wise_sales.get_data` · applies to Opportunity · confidence high

All opportunities whose transaction date lies in the selected range (all when no range) are read regardless of status. Their company-currency value is the opportunity amount times the conversion rate, with a missing or zero rate treated as 1.

**Formula**

base_opportunity_amount = opportunity_amount * (conversion_rate or 1)

**Evidence** [territory_wise_sales.py L151–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/territory_wise_sales/territory_wise_sales.py#L151-L180) `get_opportunities`

**Tests cited** `TestTerritoryWiseSales.test_opportunity_amount_uses_company_currency`

---

<a id="e-sell-rest-240"></a>

### E-SELL-REST-240 · Quotations of the reported opportunities

`report` · trigger `called-by:territory_wise_sales.get_data` · applies to Quotation · confidence high

Submitted quotations whose opportunity is one of the reported opportunities are read; the date range does not apply to them.

**Evidence** [territory_wise_sales.py L183–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/territory_wise_sales/territory_wise_sales.py#L183-L193) `get_quotations`

---
