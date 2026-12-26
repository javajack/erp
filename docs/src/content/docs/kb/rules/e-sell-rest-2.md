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

The report resolves the customer's selling price list the way a transaction does, but with no company, document type, POS profile or proposed price list. The user must have read permission on the customer, or select permission when that is the only one held. When user permissions leave exactly one Price List allowed, the first allowed list that is enabled and marked for selling is taken. Otherwise the customer's `default_price_list` is used if enabled, else the enabled `default_price_list` of the customer's group; a result outside the allowed lists is replaced by the first enabled selling list among the allowed ones. A disabled result becomes no price list. The company attached to the details is the user's default company, falling back to Global Defaults `default_company`.

**Settings**

- Global Defaults `default_company` is used when the user has no default company.

**Refused when**

- The user lacks read (or select) permission on the selected customer.

**Porting notes**

- The party details are resolved without a company argument, so the company restriction check of the customer is skipped here.
- The attached company is not used by the price lookup of this report.

**Evidence** [customer_wise_item_price.py L102–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_wise_item_price/customer_wise_item_price.py#L102-L108) `get_customer_details`; [party.py L158–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L158-L167) `_get_party_details`; [party.py L453–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L453-L481) `set_price_list`; [party.py L417–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L417-L428) `get_default_price_list`; [party.py L441–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L441-L448) `get_usable_price_list`; [__init__.py L20–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L20-L26) `get_default_company`; [party.py L190–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L190-L190) `_get_party_details`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-122"></a>

### E-SELL-REST-122 · Items listed by customer-wise item price

`report` · trigger `called-by:get_data` · applies to Item · confidence high

The item query selects items that are sales items (`is_sales_item`) and not `disabled`, limited to the chosen item code when one is given, ordered by item name. It does not check the user's permissions on Item. It applies one restriction: when the user has Company user permissions applicable to Item and at least one Item has company restriction rows, only items that are not restricted to companies (`restrict_to_companies` = 0) or that list one of the user's companies in `allowed_companies` are returned.

**Edge cases**

- Template items and variants are both listed; no filter excludes either.

**Evidence** [customer_wise_item_price.py L111–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_wise_item_price/customer_wise_item_price.py#L111-L124) `get_selling_items`; [company_restriction.py L84–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L84-L97) `get_allowed_masters_condition`; [company_restriction.py L111–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L111-L123) `get_restriction_criterion`

**Tests cited** `TestCustomerWiseItemPrice.test_item_filter_scopes_to_single_item`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-123"></a>

### E-SELL-REST-123 · Customers without any sales transactions

`report` · trigger `report:Customers Without Any Sales Transactions` · applies to Customer, Sales Invoice, Sales Order, Delivery Note, POS Invoice · confidence high

The report lists customers for whom no submitted Sales Invoice, Sales Order, Delivery Note or POS Invoice exists. When a company filter is given, the server checks the user's permission on that Company document and only that company's documents count; without it documents of all companies count and no company check is made. The customer query does not apply the user's permissions on Customer; only the company restriction on customers applies (customers with `restrict_to_companies` = 0 or listing one of the user's companies in `allowed_companies`, when the user has applicable Company user permissions and restrictions exist). Disabled customers are included and no sort order is set. Columns are customer, customer name, territory and customer group.

**Refused when**

- The user has no permission on the selected company.

**Edge cases**

- Draft and cancelled documents do not count; return documents do.
- A Quotation alone does not remove a customer from the list.

**Evidence** [customers_without_any_sales_transactions.py L44–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customers_without_any_sales_transactions/customers_without_any_sales_transactions.py#L44-L63) `get_data`; [customers_without_any_sales_transactions.py L13–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customers_without_any_sales_transactions/customers_without_any_sales_transactions.py#L13-L14) `execute`; [customers_without_any_sales_transactions.py L17–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customers_without_any_sales_transactions/customers_without_any_sales_transactions.py#L17-L41) `get_columns`; [customers_without_any_sales_transactions.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customers_without_any_sales_transactions/customers_without_any_sales_transactions.py#L10-L10) `<module>`; [company_restriction.py L84–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L84-L97) `get_allowed_masters_condition`; [company_restriction.py L111–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L111-L123) `get_restriction_criterion`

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

The Inactive Customers report checks its inputs in this order: the document type filter (`doctype`) must be Sales Order or Sales Invoice; the user must have access to that type ([E-SELL-REST-126](/kb/rules/e-sell-rest-2/#e-sell-rest-126)); and `days_since_last_order`, coerced to a whole number, must be greater than 0. A missing or non-numeric days value coerces to 0 and is refused, and a fraction is truncated.

**Refused when**

- The document type filter is neither Sales Order nor Sales Invoice (the message names the value).
- The days value is zero, negative, missing or not a number.

**Edge cases**

- The server supplies no default for either filter; the form defaults are given in [E-SELL-REST-040](/kb/rules/e-sell-rest-1/#e-sell-rest-040).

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

From the per-customer totals ([E-SELL-REST-128](/kb/rules/e-sell-rest-2/#e-sell-rest-128)) the report keeps the customers whose days since the last order, taken as a whole number with a missing value counting as 0, are greater than or equal to the threshold. Only for those customers is the last document amount fetched ([E-SELL-REST-132](/kb/rules/e-sell-rest-2/#e-sell-rest-132)), and a customer with none gets 0 as `last_order_amount`. Rows keep the order of the totals query, which sorts by days since the last order, longest first. There is no row limit.

**Edge cases**

- A customer whose last document is dated in the future has negative days and is never listed.
- When no customer passes the threshold, the last-amount query is not run.

**Evidence** [inactive_customers.py L30–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/inactive_customers/inactive_customers.py#L30-L39) `get_data`; [inactive_customers.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/inactive_customers/inactive_customers.py#L86-L86) `get_sales_details`

**Tests cited** `TestInactiveCustomers.test_inactive_customer_is_listed_with_expected_values`, `TestInactiveCustomers.test_recent_customer_is_excluded`

---

<a id="e-sell-rest-128"></a>

### E-SELL-REST-128 · Sales totals and recency per customer

`calculation` · trigger `called-by:get_data` · applies to Sales Order, Sales Invoice, Customer · confidence high

Per customer, over all submitted (`docstatus` 1) documents of the chosen type in every company, the report computes the number of documents, the sum of company-currency net totals (`base_net_total`), a considered value, the last date and the days from that date to the database's current date. For Sales Order, an order with status Closed adds `base_net_total` times `per_delivered` divided by 100 to the considered value and every other order adds its full net total; the date is `transaction_date`. For Sales Invoice the considered value equals the plain sum, so return invoices reduce both, while returns (`is_return`) are left out of the count and of the last date, which is the `posting_date`. No rounding is applied, and apart from Closed no order status changes the figures.

**Edge cases**

- A customer with only return invoices has no last date; the caller counts it as 0 days, so it is never listed.
- Customers without any submitted document of the type do not appear.
- The total value of a Closed order is still included in full in the total column; only the considered column is pro-rated.
- Net totals of companies with different company currencies are added without conversion.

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

Two restrictions are added to the per-customer totals query: the customers the user may list ([E-SELL-REST-130](/kb/rules/e-sell-rest-2/#e-sell-rest-130)) and the customers that appear on documents of the chosen type that the user may list ([E-SELL-REST-131](/kb/rules/e-sell-rest-2/#e-sell-rest-131)). If either allow list is empty the report returns no rows; a list that does not apply adds no restriction. Both restrict only which customers appear: the counts, totals and last date of an allowed customer are still computed over all submitted documents of the type, including ones the user could not list.

**Porting notes**

- The totals query itself is built directly and applies no user permissions, so a re-implementation must reproduce this customer-level (not document-level) scoping or deliberately tighten it.

**Evidence** [inactive_customers.py L89–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/inactive_customers/inactive_customers.py#L89-L102) `get_sales_details`

**Tests cited** `TestInactiveCustomers.test_territory_user_permission_restricts_customers`, `TestInactiveCustomers.test_sales_order_scoped_user_permission_restricts_customers`

---

<a id="e-sell-rest-130"></a>

### E-SELL-REST-130 · Permitted customers by user permission

`permission` · trigger `called-by:get_sales_details` · applies to Customer · confidence high

The customer allow list applies only when the user has user permissions on Customer or on any document type that a link field of Customer points to, such as territory or customer group. It is then the full permission-checked list of customers, without page limit. Otherwise, and always for users with no user permissions (which includes Administrator and Guest), there is no restriction from this check.

**Evidence** [inactive_customers.py L138–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/inactive_customers/inactive_customers.py#L138-L149) `get_permitted_customers`; [user_permission.py L100–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L100-L101) `get_user_permissions`

---

<a id="e-sell-rest-131"></a>

### E-SELL-REST-131 · Customers reachable through sales document permissions

`permission` · trigger `called-by:get_sales_details` · applies to Sales Order, Sales Invoice · confidence high

When the user has any user permission at all, whatever document type it is on, a second allow list is built: the distinct customers of the documents of the chosen type that the permission-checked list returns to the user, with no page limit. This also applies permissions scoped to the sales document type. No status filter is given, so customers of draft or cancelled documents are part of the list. A user with no user permissions gets no restriction from this check.

**Edge cases**

- A user with user permissions who can list no document of the type gets an empty report.

**Evidence** [inactive_customers.py L152–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/inactive_customers/inactive_customers.py#L152-L158) `get_sales_permitted_customers`

---

<a id="e-sell-rest-132"></a>

### E-SELL-REST-132 · Last sales document amount per customer

`calculation` · trigger `called-by:get_data` · applies to Sales Order, Sales Invoice · confidence high

For each listed customer the last amount is the company-currency net total (`base_net_total`) of the customer's latest submitted document of the chosen type, ranked by date descending and then by name descending; the date is `transaction_date` for Sales Order and `posting_date` for Sales Invoice, where return invoices are excluded. All companies are considered and the user's document permissions are not applied. A Closed order counts at its full net total here, unlike in the considered value.

**Porting notes**

- The ranking relies on a row-number window function partitioned by customer.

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

The Item-wise Sales History report refuses to run when both `from_date` and `to_date` are given and the from date is later than the to date; equal dates are allowed and a missing date skips the check. It returns the columns item code, item name, item group, description, quantity, unit, rate, amount, sales order, transaction date, customer, customer name, customer group, territory, project, delivered quantity, billed amount, company and a hidden currency, then the data rows and a bar chart. Rate, amount and billed amount are formatted in the currency of each row.

**Refused when**

- Both dates are given and the from date is after the to date.

**Edge cases**

- The form additionally requires company and both dates ([E-SELL-REST-041](/kb/rules/e-sell-rest-1/#e-sell-rest-041)); the server does not.

**Evidence** [item_wise_sales_history.py L14–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L14-L23) `execute`; [item_wise_sales_history.py L26–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L26-L130) `get_columns`; [utils.py L39–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L39-L43) `validate_date_range`

---

<a id="e-sell-rest-135"></a>

### E-SELL-REST-135 · Item-wise sales history rows

`report` · trigger `report:Item-wise Sales History` · applies to Sales Order, Company · confidence high

The company is the filter value, else the user's default company, else Global Defaults `default_company`; with none, the report has no rows. The company is searched together with its descendant companies that the permission-checked list returns to the user. One row is produced per Sales Order line, with the line's description, quantity and unit, company-currency rate and amount (`base_rate`, `base_amount`), delivered quantity and billed amount (missing values as 0), and the row company's default currency. Item name and item group come from the Item master, customer name from the Customer master, and customer group, territory and project from the order. The rows are not explicitly sorted.

**Settings**

- Global Defaults `default_company` is the last fallback for the company.

**Edge cases**

- Quantity and delivered quantity are in the unit of the order line; they are not converted to the stock unit.
- A company with no children contributes only itself.

**Evidence** [item_wise_sales_history.py L133–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L133-L173) `get_data`; [__init__.py L20–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L20-L26) `get_default_company`; [nestedset.py L457–470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L457-L470) `get_descendants_of`

**Tests cited** `TestItemWiseSalesHistory.test_report_uses_default_company_when_filter_is_missing`, `TestItemWiseSalesHistory.test_report_returns_no_data_when_no_default_exists`, `TestItemWiseSalesHistory.test_customer_group_taken_from_the_order`

---

<a id="e-sell-rest-136"></a>

### E-SELL-REST-136 · Customer names for sales history

`report` · trigger `called-by:get_data; also called-by the Item-wise Sales Register report` · applies to Customer · confidence high

A lookup of all customers, read without permission filtering and keyed by customer, supplies the customer name and customer group. The Item-wise Sales History report takes only the name from it (its customer group column comes from the order). The accounts report Item-wise Sales Register uses the same lookup and, for a customer it does not find, falls back to the name and group carried on the invoice line.

**Evidence** [item_wise_sales_history.py L176–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L176-L183) `get_customer_details`; [item_wise_sales_register.py L50–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L50-L55) `_execute`; [item_wise_sales_history.py L162–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L162-L163) `get_data`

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

Lines are read only from the orders selected for the user ([E-SELL-REST-139](/kb/rules/e-sell-rest-2/#e-sell-rest-139)); with none there are no rows and no line query runs. The billed amount of each line is converted to company currency by multiplying `billed_amt` by the order's `conversion_rate`, without rounding. An `item_group` filter includes that group and those of its sub-groups that the permission-checked list returns, and tests the group stored on the order line, whereas the item group shown in the row is the Item master's. An `item_code` filter is an exact match.

**Edge cases**

- An item whose group was changed after ordering can be selected under the old group and displayed under the new one.

**Formula**

billed amount in company currency = billed_amt * conversion_rate

**Evidence** [item_wise_sales_history.py L194–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L194-L234) `get_sales_order_details`; [nestedset.py L457–470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L457-L470) `get_descendants_of`; [item_wise_sales_history.py L151–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L151-L153) `get_data`

**Tests cited** `TestItemWiseSalesHistory.test_amounts_reported_in_company_currency`, `TestItemWiseSalesHistory.test_item_group_filter_includes_child_groups`, `TestItemWiseSalesHistory.test_item_code_filter`

---

<a id="e-sell-rest-139"></a>

### E-SELL-REST-139 · Orders selected for sales history

`permission` · trigger `called-by:get_sales_order_details` · applies to Sales Order · confidence high

The orders are the submitted (`docstatus` 1) Sales Orders of the company list that the user is permitted to read, with no page limit. When both dates are given, `transaction_date` is filtered to between them; with only one date, to on or after the from date or on or before the to date; with neither, no date filter applies. A customer filter is an exact match. Order status is not filtered, so Closed, On Hold and Completed orders are included.

**Evidence** [item_wise_sales_history.py L237–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L237-L255) `get_permitted_sales_orders`

**Tests cited** `TestItemWiseSalesHistory.test_draft_sales_order_excluded`, `TestItemWiseSalesHistory.test_user_permission_restricts_rows_and_chart`, `TestItemWiseSalesHistory.test_date_range_filters_on_transaction_date`

---

<a id="e-sell-rest-140"></a>

### E-SELL-REST-140 · Sales history chart

`report` · trigger `report:Item-wise Sales History` · applies to Item · confidence high

The chart adds up the company-currency amount of the report rows per item code, treating a missing amount as 0, sorts the items by that sum from largest to smallest and shows at most the first 30 as a bar series. No rounding is applied, and items with equal sums keep the order in which they were first met.

**Edge cases**

- Amounts of companies with different company currencies are added without conversion.
- With no rows the chart has empty labels and values.

**Evidence** [item_wise_sales_history.py L258–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.py#L258-L285) `get_chart_data`

**Tests cited** `TestItemWiseSalesHistory.test_chart_aggregates_amount_per_item`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-141"></a>

### E-SELL-REST-141 · Lost quotations report execution

`report` · trigger `report:Lost Quotations` · applies to Quotation · confidence medium

The Lost Quotations report lower-cases the `timespan` text and turns it into a from and to date relative to today, takes the currency from the selected company's `default_currency`, and returns rows grouped by the chosen dimension plus a summary of the lost totals. The first column is Lost Reason when `group_by` is Lost Reason and otherwise Competitor, followed by the lost quotation count, its percentage, the lost value, its percentage and a hidden currency. No chart or message is returned.

**Refused when**

- A missing time span fails when the text is lower-cased.

**Edge cases**

- An empty company is not handled explicitly: it is passed unchanged to the quotation query and the currency lookup.

**Open questions**

- The boundaries of each time span are computed by a framework helper outside the repository.

**Evidence** [lost_quotations.py L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/lost_quotations/lost_quotations.py#L13-L20) `execute`; [lost_quotations.py L23–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/lost_quotations/lost_quotations.py#L23-L64) `get_columns`

**Audit** round 3 (after the re-read): faithful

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
- Only a missing (null) reason or competitor is labelled Not Specified; a stored empty string would form its own group.
- An unsupported grouping value is refused even when there are no lost quotations.
- The summed value share itself is not rounded.

**Porting notes**

- The child rows are joined on the parent name only, without a parent type condition.
- Both percentages use the database rounding function; the count percentage multiplies by 100.0 before dividing to avoid integer division.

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

The Payment Terms Status report refuses a period start later than the period end (`period_start_date`, `period_end_date`), and a `from_due_date` later than the `to_due_date`; each check runs on the filters as passed and only when both dates of the pair are present. It then reads the schedule terms of the qualifying orders, applies invoice amounts to them, filters by the calculated status and then by the immediate upcoming term, and returns the rows with a chart. Columns are sales order, customer, order date (labelled posting date), payment term, description, due date, invoice portion, company-currency payment amount, paid amount, invoices, status and a hidden currency.

**Refused when**

- Start date is after end date.
- From due date is after to due date.

**Evidence** [payment_terms_status_for_sales_order.py L313–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L313-L331) `execute`; [payment_terms_status_for_sales_order.py L13–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L13-L77) `get_columns`; [utils.py L39–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L39-L43) `validate_date_range`

---

<a id="e-sell-rest-146"></a>

### E-SELL-REST-146 · Group and descendants for report filters

`calculation` · trigger `called-by:get_customers_or_items; called-by:build_filter_criterions` · applies to Customer Group, Item Group · confidence high

In this report a customer group or item group filter stands for the named group itself and every group under it, found with the `lft` and `rgt` bounds of the group tree and without any permission filtering.

**Edge cases**

- A group name that does not exist raises an index error.

**Evidence** [payment_terms_status_for_sales_order.py L80–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L80-L94) `get_descendants_of`

---

<a id="e-sell-rest-147"></a>

### E-SELL-REST-147 · Customer and item lookup for the payment terms filters

`report` · trigger `api:erpnext.selling.report.payment_terms_status_for_sales_order.payment_terms_status_for_sales_order.get_customers_or_items` · applies to Customer, Item · confidence medium

The lookup keeps filters given for the searched document type. A non-empty Customer Group filter becomes a condition that the customer group is one of the descendants of the chosen group, and a non-empty Item Group filter does the same for the item group; the chosen group itself is not included. A contains match on the search field is added when text is typed. It runs the standard permission-checked list, returning name and customer group for customers or name and item group for items, with the given start and page length.

**Edge cases**

- Filters are only processed when passed as a list.
- Choosing a leaf group yields an empty descendant list, so the lookup is expected to offer no records (or only those with no group), although records belong to that group.

**Open questions**

- When no group is selected the script may send a null value rather than a blank; the server only skips blank strings.

**Evidence** [payment_terms_status_for_sales_order.py L97–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L97-L126) `get_customers_or_items`; [nestedset.py L455–470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L455-L470) `get_descendants_of`

---

<a id="e-sell-rest-148"></a>

### E-SELL-REST-148 · Payment terms report company and period defaults

`defaulting` · trigger `called-by:get_so_with_invoices` · applies to Sales Order · confidence high

For the order query, a missing company defaults to the user's `company` default (there is no system-wide fallback), a missing `period_end_date` to today, and a missing `period_start_date` to one month before that end date.

**Edge cases**

- The defaulted company is used only to select orders; the currency of the rows is looked up from the company filter as passed ([E-SELL-REST-152](/kb/rules/e-sell-rest-2/#e-sell-rest-152)).

**Evidence** [payment_terms_status_for_sales_order.py L129–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L129-L140) `get_conditions`

---

<a id="e-sell-rest-149"></a>

### E-SELL-REST-149 · Payment terms report optional filters

`report` · trigger `called-by:get_so_with_invoices` · applies to Sales Order, Payment Schedule · confidence high

Optional conditions are combined with AND: the order's customer group within the chosen group and its sub-groups, exact customer, order line item group within the chosen group and its sub-groups, exact item code, and due date on or after the from due date and on or before the to due date.

**Edge cases**

- Item and item group filters only decide which terms are listed (an order qualifies when at least one line matches); the term amounts and the invoice totals remain those of the whole order.

**Evidence** [payment_terms_status_for_sales_order.py L143–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L143-L173) `build_filter_criterions`; [payment_terms_status_for_sales_order.py L192–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L192-L199) `get_so_with_invoices`

**Tests cited** `TestPaymentTermsStatusForSalesOrder.test_03_group_filters`, `TestPaymentTermsStatusForSalesOrder.test_04_due_date_filter`

---

<a id="e-sell-rest-150"></a>

### E-SELL-REST-150 · Orders and schedule terms selected, with initial status

`report` · trigger `called-by:execute` · applies to Sales Order, Payment Schedule · confidence high

Rows are the payment schedule terms of submitted (`docstatus` 1) Sales Orders of the company whose status is To Deliver and Bill, To Bill or To Pay and whose `transaction_date` lies between the period start and end, both inclusive, subject to the optional filters and the user's permission conditions on Sales Order. Each term starts as Overdue when its due date is before today and Unpaid otherwise. The join with order lines is de-duplicated on the selected columns, and rows are ordered by order name, transaction date and due date.

**Edge cases**

- Two schedule terms identical in every selected column collapse into one row.
- Orders in status To Deliver, On Hold, Completed or Closed are not selected.
- A term due today, or with no due date, starts as Unpaid.

**Porting notes**

- The initial status is computed in the database with date-difference and conditional functions in MariaDB style (`DATEDIFF`, `IF`).

**Evidence** [payment_terms_status_for_sales_order.py L176–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L176-L226) `get_so_with_invoices`; [payment_terms_status_for_sales_order.py L189–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L189-L190) `get_so_with_invoices`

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

Every row is given the default currency of the company named in the filter and an empty invoice list. For each term, in row order, the matched invoices of its order whose remaining amount is above 0 are applied while the term's outstanding (`base_payment_amount` minus `paid_amount`) is above 0. If an invoice's remainder is greater than or equal to the outstanding, the outstanding is added to the paid amount and deducted from the invoice, the status becomes Completed and the term is done; otherwise the whole remainder is added, the invoice is emptied and the status becomes Partly Paid. Each used invoice name is appended to the term's comma-separated list, and what is left of an invoice carries over to later terms of the same order.

**Edge cases**

- The starting paid amount is the schedule's stored `paid_amount`, which the schedule defines in the transaction currency, while `base_payment_amount` is in company currency; in a foreign-currency order the subtraction mixes the two.
- Invoices with a zero or negative total (credit notes) are ignored.
- A term whose stored paid amount already covers it keeps the status Overdue or Unpaid.
- The invoice list starts with a separator, so its first element is empty.
- No rounding is applied, so a tiny remainder can leave a term Partly Paid.
- When the company filter is empty the currency lookup is made with no company, even though the orders were selected with the defaulted one.

**Formula**

outstanding = base_payment_amount - paid_amount; applied = min(invoice remainder, outstanding)

**Evidence** [payment_terms_status_for_sales_order.py L248–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L248-L271) `set_payment_terms_statuses`; [payment_schedule.json L87–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_schedule/payment_schedule.json#L87-L91) `<module>`; [payment_schedule.json L161–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_schedule/payment_schedule.json#L161-L164) `<module>`

**Tests cited** `TestPaymentTermsStatusForSalesOrder.test_01_payment_terms_status`, `TestPaymentTermsStatusForSalesOrder.test_02_alternate_currency`

---

<a id="e-sell-rest-153"></a>

### E-SELL-REST-153 · Payment terms chart for a single order

`report` · trigger `called-by:execute` · applies to Sales Order · confidence high

A bar chart of payment amount and paid amount per payment term is produced only when all shown rows belong to one order; otherwise there is no chart.

**Evidence** [payment_terms_status_for_sales_order.py L274–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L274-L292) `prepare_chart`

**Audit** round 3 (after the re-read): faithful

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

With the option `only_immediate_upcoming_term`, each order keeps only the first of its remaining rows, in due date order, whose due date is strictly after today; all other rows, including terms due today or earlier, are dropped, and orders without a future term disappear. It runs after the status filter, and it does not skip a future term that is already Completed.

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

Orders are considered only when submitted (`docstatus` 1), not in status Closed, Completed or Cancelled, and readable by the user under permissions. Each filter is optional: company, customer and a single sales order are exact matches, and `transaction_date` is limited to between both dates, or on or after `from_date`, or on or before `to_date`. Without a company filter orders of all companies are considered. When no order qualifies the report has no rows and no further query runs.

**Evidence** [pending_so_items_for_purchase_request.py L183–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/pending_so_items_for_purchase_request/pending_so_items_for_purchase_request.py#L183-L209) `get_permitted_sales_orders`; [pending_so_items_for_purchase_request.py L63–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/pending_so_items_for_purchase_request/pending_so_items_for_purchase_request.py#L63-L65) `get_data`

**Tests cited** `TestPendingSOItemsForPurchaseRequest.test_user_permission_restricts_rows`

---

<a id="e-sell-rest-158"></a>

### E-SELL-REST-158 · Lines of pending items, including bundle components

`calculation` · trigger `called-by:execute` · applies to Sales Order, Packed Item · confidence high

Order lines of the considered orders are read in order of order name and line position. A line that has stored packed rows ([E-SELL-REST-161](/kb/rules/e-sell-rest-2/#e-sell-rest-161)) is replaced by its components: each component takes its item code, name and description from the packed row, its ordered quantity is the packed quantity, and its delivered quantity is the line's delivered quantity times packed quantity divided by line quantity (0 when the line quantity is 0 or empty). A line without packed rows uses its own item and quantities. The resulting lines are grouped by order and item code. A component counts requests linked to its packed row; an ordinary line counts requests linked to the order line.

**Edge cases**

- The bundle parent line itself is not listed, and requests linked only to that parent line are not counted.
- The derived delivered quantity is not rounded.
- Whether a line is a bundle is decided by the stored packed rows, not by the Product Bundle master, so disabling the bundle does not change it.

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

All Material Request lines that name one of the considered orders and are submitted (`docstatus` 1) are read without permission filtering. Each line's quantity is added, with its request name listed once, to one bucket: by `packed_item` when set, else by `sales_order_item` when set, else by order and item code. A bucket that matches no listed line is ignored.

**Edge cases**

- The request line quantity is used as entered, without unit conversion.
- The request type and the request status are not examined.

**Evidence** [pending_so_items_for_purchase_request.py L212–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/pending_so_items_for_purchase_request/pending_so_items_for_purchase_request.py#L212-L233) `get_requested_qty`

**Tests cited** `TestPendingSOItemsForPurchaseRequest.test_result_for_partial_material_request`, `TestPendingSOItemsForPurchaseRequest.test_linkless_request_counted`, `TestPendingSOItemsForPurchaseRequest.test_duplicated_bundle_request_counted`

---

<a id="e-sell-rest-161"></a>

### E-SELL-REST-161 · Packed rows of the orders

`calculation` · trigger `called-by:get_data` · applies to Packed Item · confidence high

All Packed Item rows whose parent is one of the considered orders are read in one query, without permission filtering, and collected into lists keyed by order and by the order line that produced them (`parent_detail_docname`). Each row carries its name, item code, item name, description and quantity (`qty`), which the pending report uses in place of the order line's own item ([E-SELL-REST-158](/kb/rules/e-sell-rest-2/#e-sell-rest-158)).

**Edge cases**

- No sort order is requested for the packed rows of a line.

**Evidence** [pending_so_items_for_purchase_request.py L236–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/pending_so_items_for_purchase_request/pending_so_items_for_purchase_request.py#L236-L245) `get_packed_items`

---

<a id="e-sell-rest-162"></a>

### E-SELL-REST-162 · Allocating unlinked request quantity across lines

`calculation` · trigger `called-by:get_data` · applies to Sales Order, Material Request · confidence high

For each group of lines with the same order and item code, the quantity of requests linked only by order and item is shared out once, bundle component lines first and then direct lines. A line whose ordered quantity minus delivered minus directly requested quantity is 0 or less is skipped and not reported. Otherwise the smaller of that remainder and the still unallocated quantity, if above 0, is added to the line's requested quantity, and the names of all those unlinked requests not already listed are attached to the line. Lines with a remainder still above 0 are reported.

**Edge cases**

- Directly linked requests in excess of one line's need are not carried over to other lines of the group.
- Unlinked quantity left after the last line is ignored.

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

The Quotation Trends report builds its columns and rows with the shared trend engine for Quotation, adds a chart ([E-SELL-REST-166](/kb/rules/e-sell-rest-2/#e-sell-rest-166)) and returns no message. The engine fills a missing fiscal year with the one containing today and a missing company with the user's default, requires fiscal year, based on, period and company, checks that the fiscal year exists, refuses equal based on and group by, and appends a total row. Submitted quotations of the company dated inside the fiscal year are aggregated from their item lines; no quotation status is excluded here. The user's record permission condition on Quotation and an optional item code filter are applied, and with based on Project, rows whose project is empty are left out. The engine's details are stated by [E-CTL-MISC-114](/kb/rules/e-ctl-misc-1/#e-ctl-misc-114) to [E-CTL-MISC-147](/kb/rules/e-ctl-misc-2/#e-ctl-misc-147).

**Refused when**

- A mandatory filter is missing.
- The fiscal year does not exist.
- Based on and group by are the same.

**Evidence** [quotation_trends.py L9–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/quotation_trends/quotation_trends.py#L9-L18) `execute`; [trends.py L62–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L62-L75) `validate_filters`; [trends.py L228–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L228-L243) `get_data`; [trends.py L105–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L105-L124) `get_conditions`; [trends.py L131–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L131-L137) `get_base_query`

**Tests cited** `TestQuotationTrends.test_yearly_item_amount_and_total`, `TestQuotationTrends.test_monthly_lands_in_june_bucket`

---

<a id="e-sell-rest-165"></a>

### E-SELL-REST-165 · Sales Order Trends report data

`report` · trigger `report:Sales Order Trends` · applies to Sales Order · confidence high

The Sales Order Trends report builds its columns and rows with the shared trend engine for Sales Order, adds a chart ([E-SELL-REST-167](/kb/rules/e-sell-rest-2/#e-sell-rest-167)) and returns no message. Item lines of submitted (`docstatus` 1) orders of the selected company whose `transaction_date` lies in the fiscal year are aggregated. Orders in status Closed are left out unless `include_closed_orders` is set, and no other status is excluded. With based on Project, orders whose project is empty are left out. The user's record permission condition on Sales Order and an optional item code filter are applied. Filter defaults, checks, grouping and totals are as for [E-SELL-REST-164](/kb/rules/e-sell-rest-2/#e-sell-rest-164) (engine rules [E-CTL-MISC-114](/kb/rules/e-ctl-misc-1/#e-ctl-misc-114) to [E-CTL-MISC-147](/kb/rules/e-ctl-misc-2/#e-ctl-misc-147)).

**Evidence** [sales_order_trends.py L10–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_trends/sales_order_trends.py#L10-L18) `execute`; [trends.py L107–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L107-L113) `get_conditions`; [trends.py L131–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L131-L137) `get_base_query`; [trends.py L115–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L115-L124) `get_conditions`; [trends.py L96–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L96-L102) `get_trans_date`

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

The Sales Analytics report refuses a from date later than the to date when both are given. When the source (`doc_type`) is All, the tree type is forced to Customer, the measure (`value_quantity`) to Value and the curve mode (`curves`) to total, and the analysis is run once each for Quotation, Sales Order, Delivery Note, Sales Invoice, Sales Invoice (due) and Payment Entry, in that order, the outputs being appended ([E-SELL-REST-169](/kb/rules/e-sell-rest-2/#e-sell-rest-169)). Otherwise it runs once for the chosen source.

**Refused when**

- From date is after to date.

**Evidence** [sales_analytics.py L14–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L14-L36) `execute`; [utils.py L39–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L39-L43) `validate_date_range`

---

<a id="e-sell-rest-169"></a>

### E-SELL-REST-169 · Appending the sections of the All analysis

`report` · trigger `called-by:sales_analytics.execute` · applies to Sales Order, Sales Invoice · confidence high

In All mode each run's rows are preceded by a heading row naming the source and followed by an empty row, and its first chart series is renamed to the source, an empty series being created when there is none. Rows and series of later runs are appended to the first run's result, whose columns, chart labels and total-row flag are kept. The flag is 0 for the Customer tree and the report enables an automatic total row, so the framework adds one total over all six sections together.

**Edge cases**

- The automatic total adds the figures of all the source sections into one number, although they overlap.

**Evidence** [sales_analytics.py L39–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L39-L52) `append_report`; [sales_analytics.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.json#L2-L2) `<module>`; [query_report.py L181–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L181-L184) `generate_report_result`; [sales_analytics.py L112–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L112-L123) `Analytics.run`; [sales_analytics.py L24–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L24-L34) `execute`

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

The company filter is always turned into a list that starts with the selected company. When `show_aggregate_value_from_subsidiary_companies` is on and the selected company is a group (`is_group`), the companies strictly inside its `lft` and `rgt` bounds that the user is permitted to list are added. Queries then take documents of any company in the list; fiscal-year period labels use the first one.

**Settings**

- Report filter `show_aggregate_value_from_subsidiary_companies`.

**Edge cases**

- Without a selected company the list holds only an empty value.

**Evidence** [sales_analytics.py L86–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L86-L102) `Analytics.update_company_list_for_parent_company`; [sales_analytics.py L481–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L481-L481) `Analytics.get_period`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-172"></a>

### E-SELL-REST-172 · Analytics run order and total row

`report` · trigger `called-by:sales_analytics.execute` · applies to Sales Order, Sales Invoice · confidence high

A run computes the company list, the columns, the data, the entity filter and the chart, in that order, and returns a flag that suppresses the automatic total row for the tree types Supplier Group, Item Group, Customer Group, Territory and Order Type. For the other trees (Customer, Supplier, Item, Project) the report definition has the automatic total row enabled, so the framework adds one when there are rows.

**Evidence** [sales_analytics.py L104–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L104-L123) `Analytics.run`; [sales_analytics.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.json#L2-L2) `<module>`; [query_report.py L181–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L181-L184) `generate_report_result`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-173"></a>

### E-SELL-REST-173 · Sales Analytics columns

`report` · trigger `called-by:Analytics.run` · applies to Customer, Supplier, Item · confidence high

The first column is the entity, labelled with the tree type: a link to records of that type, or plain text for Order Type. Customer, Supplier and Item trees add an entity name column, and Item also a stock unit column. One column follows per period end date, keyed by the scrubbed period label, then Total. All period and total columns are typed Float, also when the measure is Value.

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
- Sales Invoice (due) is converted to Sales Invoice first, so opening invoices are excluded there too.
- No status condition is applied, so closed orders and lost quotations that stay submitted are counted.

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

Item and item group analyses first take the names of the source documents that the user is permitted to read and that satisfy the document filters (submitted, company in the list, bucketing date between the entered from and to dates, plus the opening exclusion of [E-SELL-REST-175](/kb/rules/e-sell-rest-2/#e-sell-rest-175)). The item lines are then read only for those names.

**Evidence** [sales_analytics.py L224–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L224-L230) `Analytics._get_permitted_parent_names`; [sales_analytics.py L206–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L206-L215) `Analytics.document_filters`; [sales_analytics.py L307–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L307-L327) `Analytics.get_sales_transactions_based_on_items`

---

<a id="e-sell-rest-178"></a>

### E-SELL-REST-178 · Entries for the Order Type tree

`calculation` · trigger `called-by:Analytics.get_data` · applies to Quotation, Sales Order · confidence high

For the Order Type tree, permission-filtered documents matching the document filters and having an `order_type` are read with their order type, measure and bucketing date, ordered by order type, and the order type tree ([E-SELL-REST-192](/kb/rules/e-sell-rest-2/#e-sell-rest-192)) is then built. Documents without an order type are not counted.

**Evidence** [sales_analytics.py L232–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L232-L241) `Analytics.get_sales_transactions_based_on_order_type`

**Tests cited** `TestSalesAnalytics.test_order_type_synthetic_tree`, `TestSalesAnalytics.test_order_type_leaf_rows_in_sorted_order`

---

<a id="e-sell-rest-179"></a>

### E-SELL-REST-179 · Entries by customer or supplier

`calculation` · trigger `called-by:Analytics.get_data` · applies to Customer, Supplier, Quotation, Sales Order, Sales Invoice, Delivery Note · confidence high

For Payment Entry the payment reader is used. Otherwise permission-filtered documents give the party, party name and measure: the customer (for a Quotation the party it is addressed to, `party_name`, whatever its type) or the supplier. The first name seen for a party is shown.

**Evidence** [sales_analytics.py L243–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L243-L269) `Analytics.get_sales_transactions_based_on_customers_or_suppliers`

**Tests cited** `TestSalesAnalytics.test_customer_entity_filter`

**Audit** round 3 (after the re-read): faithful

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

One row is made per entity that has at least one entry, in the order in which the entities were first met (no sorting by name or amount). It holds the amount for each period column, 0 when there is none, and Total as the sum over the period columns; Item rows also carry the stock unit. The entity name comes from the names collected with the entries and is empty where none were collected, as for the Project tree. Amounts are not rounded.

**Edge cases**

- An amount whose period label matches no column is left out of the columns and of Total.
- When two period columns carry the same label ([E-SELL-REST-189](/kb/rules/e-sell-rest-2/#e-sell-rest-189)), the same amount appears under one key but is added to Total once per column.

**Evidence** [sales_analytics.py L413–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L413-L434) `Analytics.get_rows`; [sales_analytics.py L460–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L460-L465) `Analytics.get_periodic_data`

---

<a id="e-sell-rest-187"></a>

### E-SELL-REST-187 · Rolling amounts up the group tree

`calculation` · trigger `called-by:Analytics.get_data` · applies to Customer Group, Territory, Item Group, Supplier Group · confidence high

Every node of the tree gets a row in tree order, with zeros when it has no data. Nodes are processed from last to first, so children come before parents, and each node's amount per period is added into its parent, giving a group its own and all descendants' amounts. For Order Type only amounts of direct children of the root Order Types are passed up. Total is the sum of the period columns. An entry whose entity is blank, or is not a node of the tree, appears in no row and in no total.

**Edge cases**

- Documents with an empty customer group or territory, or whose supplier has no supplier group, are silently left out.

**Evidence** [sales_analytics.py L436–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L436-L455) `Analytics.get_rows_by_group`; [sales_analytics.py L460–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L460-L465) `Analytics.get_periodic_data`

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

A date's period label is: for Weekly, its ISO week number with the calendar year of the date; for Monthly, the month abbreviation and year; for Quarterly, the quarter number and year; for any other range, the fiscal year containing the date for the first listed company. Column labels come from the period end dates, while entries are labelled from their own dates, so an entry is counted only when both produce the same label.

**Edge cases**

- Around new year the ISO week and calendar year can disagree: an entry late in December or early in January can get a label that no column has and be dropped, or two columns can share a label.
- A shared label makes the row total count that amount twice.
- A date that lies in no fiscal year of the company cannot be labelled for a fiscal-year range.

**Porting notes**

- A port should use the ISO year with the ISO week.

**Evidence** [sales_analytics.py L470–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L470-L483) `Analytics.get_period`; [sales_analytics.py L423–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L423-L427) `Analytics.get_rows`; [sales_analytics.py L156–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L156-L160) `Analytics.get_columns`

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

The line chart is labelled by the period columns, taken as the columns after the first two (Customer and Supplier), the first three (Item) or the first one (other trees), without the final Total column. With curve mode select no series are drawn. Otherwise each row gives a series named by its `entity_name` when the row has that key, else by its entity. Mode non-zeros drops series whose values add up to 0; mode total keeps only the rows with `indent` 0 in tree analyses and otherwise adds all rows into one series named Total. The chart is formatted as currency for Value and as a number (Float) for Quantity.

**Edge cases**

- Flat rows always carry the name key, so where no names were collected, as in the Project tree, the series names are empty.
- In non-zeros mode a series whose positive and negative values cancel is also dropped.
- In total mode a tree with several depth 0 nodes, or selected entities whose depth was reset, gives several curves.

**Evidence** [sales_analytics.py L566–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L566-L606) `Analytics.get_chart_data`; [sales_analytics.py L420–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L420-L420) `Analytics.get_rows`; [sales_analytics.py L407–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L407-L408) `Analytics.filter_data_by_entities`

---

<a id="e-sell-rest-195"></a>

### E-SELL-REST-195 · Sales Order Analysis execution

`report` · trigger `report:Sales Order Analysis` · applies to Sales Order · confidence high

The Sales Order Analysis report returns nothing when called with no filters. A missing company is replaced by the user's default company, else Global Defaults `default_company`. After filter validation the columns are built and the rows read; delivery times are computed unless grouping by item. With no rows, both the columns and the data are returned empty and there is no chart; otherwise the rows are completed, charted and optionally grouped.

**Settings**

- Global Defaults `default_company` is the fallback company.

**Evidence** [sales_order_analysis.py L18–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L18-L36) `execute`; [__init__.py L20–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L20-L26) `get_default_company`

**Tests cited** `TestSalesOrderAnalysis.test_12_company_falls_back_to_the_default`

---

<a id="e-sell-rest-196"></a>

### E-SELL-REST-196 · Sales Order Analysis filter validation

`validation` · trigger `called-by:sales_order_analysis.execute` · applies to Sales Order · confidence high

A company is required. The from and to dates are then compared with a missing date read as today, and the report is refused when the resulting from date is later than the resulting to date. A to date without a from date is also refused, and grouping by Sales Order and by item cannot both be chosen. A from date without a to date is accepted when it is not in the future.

**Refused when**

- No company is available.
- The from date, or today when it is missing, is later than the to date, or today when that is missing.
- A to date is given without a from date.
- Both grouping options are set.

**Edge cases**

- A past to date without a from date is refused by the date order check before the missing-date check is reached.
- With only a from date no date filter is applied to the orders ([E-SELL-REST-197](/kb/rules/e-sell-rest-2/#e-sell-rest-197)).

**Evidence** [sales_order_analysis.py L39–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L39-L50) `validate_filters`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`; [utils.py L39–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L39-L43) `validate_date_range`; [sales_order_analysis.py L132–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L132-L135) `get_permitted_sales_orders`

**Tests cited** `TestSalesOrderAnalysis.test_10_group_by_filters_cannot_be_combined`, `TestSalesOrderAnalysis.test_13_company_is_mandatory_without_a_default`

---

<a id="e-sell-rest-197"></a>

### E-SELL-REST-197 · Orders included in the analysis

`permission` · trigger `called-by:sales_order_analysis.get_data` · applies to Sales Order · confidence high

The orders analysed are the submitted (`docstatus` 1) Sales Orders of the company that the user is permitted to read, excluding the statuses Stopped and On Hold. They are limited by `transaction_date` only when both dates are given, to the chosen orders (`sales_order`, a list) and to the chosen statuses. Closed and Completed orders are included.

**Edge cases**

- When no order qualifies, no further query is run.

**Evidence** [sales_order_analysis.py L125–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L125-L146) `get_permitted_sales_orders`; [sales_order_analysis.py L54–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L54-L56) `get_data`

**Tests cited** `TestSalesOrderAnalysis.test_14_user_permission_restricts_rows_and_chart`

---

<a id="e-sell-rest-198"></a>

### E-SELL-REST-198 · Order line quantities, delay and amounts

`calculation` · trigger `called-by:sales_order_analysis.execute` · applies to Sales Order, Delivery Note, Sales Invoice · confidence high

There is one row per order line, ordered by order date and item code. A warehouse filter keeps the warehouse and those of its child warehouses that the user can list. `delay_days` and `delay` are today, as given by the application, minus the delivery date in days, with `delay` set to 0 for orders Completed, To Bill or Closed. Pending quantity is quantity minus delivered quantity and pending amount is `base_amount` minus billed amount, both 0 when the order is Closed. Billed quantity adds submitted invoice line quantities times their conversion factor, divided by the order line's conversion factor, and skips return invoices unless `update_billed_amount_in_sales_order` is set. Delivered amount is delivered quantity times `base_rate`. Billed amount is `billed_amt` times the order's `conversion_rate`, taken as 1 when empty.

**Edge cases**

- Return invoices that do update the order carry negative quantities and so reduce the billed quantity.
- Pending quantity and pending amount can be negative after over-delivery or over-billing.

**Porting notes**

- Uses the application date for today so the database time zone does not matter.
- No rounding is applied to these figures.

**Formula**

billed_qty = sum(sii.qty * sii.conversion_factor) / soi.conversion_factor; pending_amount = base_amount - billed_amt * conversion_rate

**Evidence** [sales_order_analysis.py L53–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L53-L122) `get_data`; [nestedset.py L457–470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L457-L470) `get_descendants_of`

**Tests cited** `TestSalesOrderAnalysis.test_06_so_pending_delivery_with_multiple_delivery_notes`, `TestSalesOrderAnalysis.test_15_closed_order_reports_nothing_pending`, `TestSalesOrderAnalysis.test_16_credit_note_keeps_billed_qty_consistent_with_amount`, `TestSalesOrderAnalysis.test_17_warehouse_filter_includes_child_warehouses`

---

<a id="e-sell-rest-199"></a>

### E-SELL-REST-199 · Time taken to deliver

`calculation` · trigger `called-by:sales_order_analysis.execute` · applies to Sales Order, Delivery Note · confidence high

For the orders in the result, the delivery time of a line is the number of seconds from the order's `transaction_date` to the latest posting date among the submitted Delivery Notes that have a line pointing to that order line. The values are keyed by order and item code. No delivery note is excluded for being a return, so a later return note extends the time.

**Edge cases**

- When an order has the same item on several lines, the value of the last line in line-name order replaces the others.
- A line without a submitted delivery note has no value.

**Porting notes**

- The expression differs between PostgreSQL and MariaDB.

**Evidence** [sales_order_analysis.py L149–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L149-L197) `get_so_elapsed_time`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-200"></a>

### E-SELL-REST-200 · Completing rows and chart totals

`calculation` · trigger `called-by:sales_order_analysis.execute` · applies to Sales Order · confidence high

Before grouping, the billed and pending amounts of all lines are totalled for the chart. Quantity to bill is quantity minus billed quantity (both coerced to numbers), 0 for Closed orders, and may be negative. A negative delay becomes 0 and an empty delay stays empty. `time_taken_to_deliver` is taken from the delivery times only for orders with status To Bill or Completed (empty when there is no delivery note) and is 0 for other statuses. Grouping by Sales Order or by item is applied last, and no figure is rounded.

**Formula**

qty_to_bill = qty - billed_qty

**Evidence** [sales_order_analysis.py L213–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L213-L235) `prepare_data`

**Tests cited** `TestSalesOrderAnalysis.test_04_so_completed`, `TestSalesOrderAnalysis.test_billed_qty_after_credit_note_in_another_uom`

---

<a id="e-sell-rest-201"></a>

### E-SELL-REST-201 · Grouping the analysis by sales order

`calculation` · trigger `called-by:sales_order_analysis.prepare_data` · applies to Sales Order · confidence high

Lines of one order are merged into a copy of its first line. The quantities and amounts listed in [E-SELL-REST-029](/kb/rules/e-sell-rest-1/#e-sell-rest-029) are summed, and the delay becomes the smallest non-zero line delay, that is that of the least overdue line, or 0 when no line has one. All other values, including the time taken to deliver and the delivery date, come from the first line. Orders keep the sequence of the underlying rows.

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

A donut chart compares two values summed over all order lines before any grouping: the pending amount, labelled Amount to Bill, and the billed amount. Neither is rounded or floored at zero.

**Edge cases**

- Over-billed lines carry a negative pending amount and lower the amount to bill.

**Evidence** [sales_order_analysis.py L284–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L284-L291) `prepare_chart_data`; [sales_order_analysis.py L216–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L216-L218) `prepare_data`

---

<a id="e-sell-rest-204"></a>

### E-SELL-REST-204 · Columns of the analysis by grouping

`report` · trigger `called-by:sales_order_analysis.execute` · applies to Sales Order · confidence high

Grouping by item shows item code, unit, the quantity columns, the amount columns and company. Otherwise the columns are date, order, status and customer, then item and description (not when grouped by order), quantities, amounts, delivery date, delay and time taken, warehouse (not when grouped by order) and company. Quantity columns are ordered, delivered, to deliver, billed and to bill; amount columns are amount, billed, pending and delivered, all in the company's default currency. The report definition enables the framework's automatic total row.

**Evidence** [sales_order_analysis.py L294–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L294-L310) `get_columns`; [sales_order_analysis.py L313–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L313-L318) `get_grouped_by_item_columns`; [sales_order_analysis.py L370–405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L370-L405) `get_quantity_columns`; [sales_order_analysis.py L410–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L410-L442) `get_amount_columns`; [sales_order_analysis.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.json#L2-L2) `<module>`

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

The sales partner reports first refuse a from date later than the to date, then require a source document type (`doctype`) that is Sales Order, Sales Invoice, Delivery Note or POS Invoice, and a company. The date used for filtering and display is `transaction_date`, labelled Order Date, for Sales Order, and `posting_date`, labelled Posting Date, for the others.

**Refused when**

- No document type is given.
- The document type is not one of the allowed four.
- No company is given.
- From date is after to date.

**Evidence** [sales_partner_commission_summary.py L47–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L47-L65) `SalesPartnerSummaryReport.validate_filters`; [sales_partner_commission_summary.py L67–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L67-L71) `SalesPartnerSummaryReport._set_date_field_and_label`; [utils.py L39–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L39-L43) `validate_date_range`; [sales_partner_commission_summary.py L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L13-L13) `<module>`

**Tests cited** `TestSalesPartnerCommissionSummary.test_doctype_filters`, `TestSalesPartnerCommissionSummary.test_posting_date_column_label`

---

<a id="e-sell-rest-207"></a>

### E-SELL-REST-207 · Sales partner report base rows

`report` · trigger `called-by:SalesPartnerSummaryReport.run` · applies to Sales Order, Sales Invoice, Delivery Note, POS Invoice · confidence high

Rows come from submitted (`docstatus` 1) documents of the chosen type that have a non-empty sales partner. Each row has the document name, customer, territory, date, sales partner, header `commission_rate` and the `default_currency` of the company filter, ordered by document name descending and then sales partner. No status or return flag is filtered, so return documents are listed with their own signed figures.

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

When the user has Company user permissions that apply to the source document type, the rows are limited to the allowed companies. The report query is built directly and applies no other user permission or record permission to the source documents.

**Evidence** [sales_partner_commission_summary.py L138–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L138-L147) `SalesPartnerSummaryReport._get_allowed_companies_condition`; [sales_partner_commission_summary.py L95–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L95-L111) `SalesPartnerSummaryReport._build_report_base_query`

**Tests cited** `TestSalesPartnerCommissionSummary.test_company_restriction_not_leaked`

---

<a id="e-sell-rest-210"></a>

### E-SELL-REST-210 · Sales partner commission summary columns

`report` · trigger `report:Sales Partner Commission Summary` · applies to Sales Order, Sales Invoice, Delivery Note, POS Invoice · confidence high

The commission summary shows one row per document: document, customer, territory, date, the company-currency net total (`base_net_total`) as Amount, sales partner, the header commission rate and the stored `total_commission`. The currency column is hidden. The report definition enables the framework's automatic total row.

**Edge cases**

- The report computes no commission of its own.

**Evidence** [sales_partner_commission_summary.py L171–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L171-L188) `SalesPartnerCommissionSummaryReport.prepare_columns`; [sales_partner_commission_summary.py L190–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L190-L194) `SalesPartnerCommissionSummaryReport.extend_report_query`; [sales_partner_commission_summary.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.json#L2-L2) `<module>`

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

The periods start at the start of the chosen fiscal year and advance by 12, 6, 3 or 1 months for Yearly, Half-Yearly, Quarterly or Monthly, each ending a day before the next would begin, the last one cut at the year end. Each period start and end must fall in a fiscal year of the company. A period's key is the month and year of its end date, with the day appended when that key is already used.

**Refused when**

- The fiscal year gives no start or end date.
- The end of the fiscal year range is before its start.

**Evidence** [financial_statements.py L228–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L228-L277) `get_period_list`; [item_group_wise_sales_target_variance.py L15–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L15-L25) `get_data_column`; [financial_statements.py L322–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L322-L326) `validate_fiscal_year`; [financial_statements.py L305–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L305-L318) `get_fiscal_year_data`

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

The target variance columns are the master (a link named after Territory, Sales Person or Sales Partner), the item group, then for every period Target, Achieved and Variance, then total target, total achieved and total variance. The figure columns are Float when `target_on` is Quantity and otherwise Currency, with no currency value supplied on the rows. The report has no automatic total row.

**Edge cases**

- Any basis value other than Quantity is treated as an amount.
- Without a company filter, amounts of companies with different currencies are added.

**Evidence** [item_group_wise_sales_target_variance.py L89–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L89-L168) `get_columns`; [sales_partner_target_variance_based_on_item_group.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/sales_partner_target_variance_based_on_item_group.json#L2-L2) `<module>`

---

<a id="e-sell-rest-216"></a>

### E-SELL-REST-216 · Target per period from monthly distribution

`calculation` · trigger `called-by:item_group_wise_sales_target_variance.get_data` · applies to Target Detail, Monthly Distribution · confidence high

Each target row adds to the report row keyed by its master and item group, a blank item group meaning all groups. For every period the target quantity (`target_qty`) or, for any other basis, the target amount (`target_amount`) is multiplied by the distribution percentage of that period and divided by 100, and added to the period target and to the total target. Several target rows with the same key are summed, each with its own distribution. Nothing is rounded.

**Conditions**

- Each target row names a Monthly Distribution (`distribution_id`).

**Edge cases**

- The distribution named by a target row is loaded for every row, so a row whose distribution cannot be loaded makes the report fail.

**Formula**

target for a period = target figure * distribution percentage of the period / 100

**Evidence** [item_group_wise_sales_target_variance.py L171–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L171-L196) `prepare_data`; [monthly_distribution.py L60–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.py#L60-L70) `get_periodwise_distribution_data`

**Tests cited** `TestSalesPersonTargetVarianceBasedOnItemGroup.test_achieved_target_and_variance`, `TestSalesPersonTargetVarianceBasedOnItemGroup.test_duplicate_target_inputs_count_actuals_once`

---

<a id="e-sell-rest-217"></a>

### E-SELL-REST-217 · Distribution percentage of a period

`calculation` · trigger `called-by:get_periodwise_distribution_data` · applies to Monthly Distribution · confidence high

The percentage of a period is the sum of the Monthly Distribution's percentage allocations for the month names starting at the month of the period's start date and running for 1, 3, 6 or 12 months for Monthly, Quarterly, Half-Yearly or Yearly. Months are matched by name, without year.

**Edge cases**

- The full number of months is used even when the period was cut short at the fiscal year end.
- A month missing from the distribution contributes 0, and a month listed twice is added twice.

**Evidence** [monthly_distribution.py L73–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.py#L73-L84) `get_percentage`; [monthly_distribution.py L63–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.py#L63-L63) `get_periodwise_distribution_data`; [item_group_wise_sales_target_variance.py L190–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L190-L194) `prepare_data`

---

<a id="e-sell-rest-218"></a>

### E-SELL-REST-218 · Achieved, variance and totals of target rows

`calculation` · trigger `called-by:item_group_wise_sales_target_variance.get_data` · applies to Sales Partner, Sales Person, Territory, Item Group · confidence high

For each keyed row and period, achieved is the sum of quantity (`stock_qty`, when `target_on` is Quantity) or company-currency net amount (`base_net_amount`) of the actual lines whose master is one that counts for the row ([E-SELL-REST-214](/kb/rules/e-sell-rest-2/#e-sell-rest-214)), whose date lies within the period, both ends included, and, when the row names an item group, whose item group is that group or one listed under it ([E-SELL-REST-219](/kb/rules/e-sell-rest-2/#e-sell-rest-219)). Variance is achieved minus target. Total achieved is the sum over periods and total variance is total achieved minus total target. Actuals are computed once per row key, so duplicate target rows do not count sales twice.

**Conditions**

- A holder missing from the master map is matched by its own name only.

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

Lines of submitted documents of the chosen type dated within the fiscal year, of the chosen company if any, and permitted to the user, are read only where their sales person, territory or sales partner is one of the achieving masters in the list passed in (the union of the masters that count for any target holder, [E-SELL-REST-214](/kb/rules/e-sell-rest-2/#e-sell-rest-214)), with their item group, date, stock quantity and company-currency net amount. For Sales Person the lines are joined to the sales team of the document and both figures are multiplied by the allocated percentage over 100; for Territory and Sales Partner the header field is used unscaled.

**Edge cases**

- Returns are included as negative figures; document status such as Closed is not considered.
- The fiscal year dates are read without a company argument.
- A document without sales team rows contributes nothing to the Sales Person report.

**Formula**

for Sales Person: quantity = stock_qty * allocated_percentage / 100; amount = base_net_amount * allocated_percentage / 100

**Evidence** [item_group_wise_sales_target_variance.py L238–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L238-L283) `get_actual_data`; [item_group_wise_sales_target_variance.py L58–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L58-L62) `get_data`; [item_group_wise_sales_target_variance.py L76–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L76-L86) `get_sales_user_map`

**Tests cited** `TestSalesPersonTargetVarianceBasedOnItemGroup.test_sales_team_scoped_to_report_doctype`, `TestSalesPersonTargetVarianceBasedOnItemGroup.test_company_filter_excludes_other_company_sales`, `TestTerritoryTargetVarianceBasedOnItemGroup.test_achieved_respects_user_permissions`

**Audit** round 3 (after the re-read): incomplete, then corrected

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

The Sales Partner Transaction Summary reuses the sales partner base query, validation and common filters and shows one row per item line: document, customer, a hidden currency, territory, date, item code, item group, brand, quantity, rate, amount, sales partner, commission rate and commission. Item group and brand are those stored on the line. The report definition enables the framework's automatic total row.

**Evidence** [sales_partner_transaction_summary.py L14–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_transaction_summary/sales_partner_transaction_summary.py#L14-L18) `execute`; [sales_partner_transaction_summary.py L22–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_transaction_summary/sales_partner_transaction_summary.py#L22-L49) `SalesPartnerTransactionSummaryReport.prepare_columns`; [sales_partner_transaction_summary.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_transaction_summary/sales_partner_transaction_summary.json#L2-L2) `<module>`; [sales_partner_transaction_summary.py L68–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_transaction_summary/sales_partner_transaction_summary.py#L68-L70) `SalesPartnerTransactionSummaryReport.extend_report_query`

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

Unless return entries are accounted for (`account_for_return_entries`, the older key `show_return_entries` being used only when the new key is absent), only lines with a quantity greater than 0 are listed. A brand filter matches the line's brand exactly. An item group filter matches that group and all its sub-groups, read without permission filtering, on the line's item group.

**Edge cases**

- A key that is present but unchecked hides return lines even if the older key is set.
- Zero-quantity lines are hidden together with returns.

**Evidence** [sales_partner_transaction_summary.py L74–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_transaction_summary/sales_partner_transaction_summary.py#L74-L87) `SalesPartnerTransactionSummaryReport.apply_filters`

---

<a id="e-sell-rest-225"></a>

### E-SELL-REST-225 · Sales person commission rows

`report` · trigger `report:Sales Person Commission Summary` · applies to Sales Order, Delivery Note, Sales Invoice, Sales Team · confidence high

The Sales Person Commission Summary refuses a from date later than the to date and returns one row per document and sales team row: document, customer, territory, date, amount, sales person, allocated percentage (`allocated_percentage`), commission rate, allocated amount (`allocated_amount`) and `incentives`. The document amount (company-currency net total) appears only on the first row of each document so that the total row, which the report definition enables, does not repeat it.

**Refused when**

- From date is after to date.

**Edge cases**

- Commission and incentive values are those stored on the sales team rows; nothing is recomputed or rounded.

**Evidence** [sales_person_commission_summary.py L12–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_commission_summary/sales_person_commission_summary.py#L12-L41) `execute`; [sales_person_commission_summary.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_commission_summary/sales_person_commission_summary.json#L2-L2) `<module>`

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

Documents of the chosen type are inner-joined to the sales team rows that belong to that document type and ordered by document name and then sales person, both ascending. The date is `transaction_date` for Sales Order and `posting_date` otherwise, and the amount is `base_net_total`. The query is built directly on the tables without applying user permissions, record permissions or company restrictions.

**Edge cases**

- Documents without a sales team are not listed.

**Porting notes**

- Restrict rows by the user's permissions in a port if required; this code does not.

**Evidence** [sales_person_commission_summary.py L103–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_commission_summary/sales_person_commission_summary.py#L103-L130) `get_entries`

---

<a id="e-sell-rest-228"></a>

### E-SELL-REST-228 · Sales person commission filters

`report` · trigger `called-by:sales_person_commission_summary.get_entries` · applies to Sales Person, Company, Customer, Territory · confidence high

Only submitted documents are listed, filtered by date (between, on or after, or on or before), company, customer and territory, and by sales person including all persons under it in the tree.

**Edge cases**

- Every filter, company included, is optional on the server.
- A sales person that does not exist makes the report fail when its tree bounds are unpacked.

**Evidence** [sales_person_commission_summary.py L133–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_commission_summary/sales_person_commission_summary.py#L133-L157) `get_conditions`

**Tests cited** `TestSalesPersonCommissionSummary.test_group_sales_person_filter_includes_members`, `TestSalesPersonCommissionSummary.test_sales_person_filter_scopes_rows`

---

<a id="e-sell-rest-229"></a>

### E-SELL-REST-229 · Sales person transaction summary rows

`calculation` · trigger `report:Sales Person-wise Transaction Summary` · applies to Sales Order, Delivery Note, Sales Invoice, Sales Team · confidence high

The Sales Person-wise Transaction Summary refuses a from date later than the to date. A line is listed when its stock quantity is above 0 or return entries are requested (`show_return_entries`). Its stock quantity and net amount appear only on the first listed row of that item line, so that the report's automatic total row counts them once. Every row shows the sales person, percentage, contribution quantity (stock quantity times percentage over 100) and contribution amount, with item group and brand from the item master and the currency of the filtered company.

**Refused when**

- From date is after to date.

**Edge cases**

- A Closed sales order line with nothing delivered has quantity 0 and is hidden unless return entries are requested.
- Nothing is rounded.

**Formula**

contribution quantity = stock_qty * allocated_percentage / 100

**Evidence** [sales_person_wise_transaction_summary.py L13–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_wise_transaction_summary/sales_person_wise_transaction_summary.py#L13-L55) `execute`; [sales_person_wise_transaction_summary.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_wise_transaction_summary/sales_person_wise_transaction_summary.json#L2-L2) `<module>`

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

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-237"></a>

### E-SELL-REST-237 · Territory totals along the opportunity to invoice chain

`calculation` · trigger `report:Territory-wise Sales` · applies to Opportunity, Quotation, Sales Order, Sales Invoice, Territory · confidence high

Opportunities are read, then the quotations of the surviving opportunities, the orders of the surviving quotations and the invoices of the surviving orders, each stage being restricted before the next. Every territory is listed. Its opportunities are those carrying that territory; quotations, orders and invoices are attributed through the chain regardless of their own territory. Opportunity amounts use the converted value and the others the grand total in company currency.

**Edge cases**

- Sales not originating from an opportunity are not reported.
- An order or invoice linked to chains in two territories is counted in full in both.
- Each territory shows only its own opportunities; a parent territory does not include its child territories.
- A territory with nothing is still listed with 0 in every column.

**Evidence** [territory_wise_sales.py L66–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/territory_wise_sales/territory_wise_sales.py#L66-L125) `get_data`

**Tests cited** `TestTerritoryWiseSales.test_opportunity_amount_grouped_by_territory`, `TestTerritoryWiseSales.test_quotation_amount_flows_from_opportunity`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-238"></a>

### E-SELL-REST-238 · Company and customer restriction of chain rows

`permission` · trigger `called-by:territory_wise_sales.get_data` · applies to Opportunity, Quotation, Sales Order, Sales Invoice · confidence high

At each stage a row is dropped when a company filter is set and differs, when the user's Company user permissions for that stage's document type exclude it, or when Customer user permissions for that document type exist and the party is not permitted. For opportunities and quotations the customer test applies only when the party is a Customer. A dropped row also removes everything further down its chain. No other user permission, such as one on Territory, and no role permission on the four document types is applied by these queries.

**Porting notes**

- Permissions are applied by hand because the queries bypass the framework's checks.

**Evidence** [territory_wise_sales.py L128–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/territory_wise_sales/territory_wise_sales.py#L128-L148) `restrict`; [territory_wise_sales.py L74–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/territory_wise_sales/territory_wise_sales.py#L74-L87) `get_data`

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

**Edge cases**

- Every submitted quotation of a reported opportunity counts, whatever its status.

**Evidence** [territory_wise_sales.py L183–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/territory_wise_sales/territory_wise_sales.py#L183-L193) `get_quotations`

---
